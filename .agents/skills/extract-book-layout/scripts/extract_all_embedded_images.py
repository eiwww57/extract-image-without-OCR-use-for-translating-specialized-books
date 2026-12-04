"""Extract all embedded raster images from a PDF with quality-first options.

Modes:
- render (default): render page crop by image bbox at higher zoom (prettier output)
- raw: dump original embedded image bytes from xref

Unlike caption-based scripts, this extracts *all* embedded rasters and does not
require Figure/Table labels. Vector-only drawings are still not extracted.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

import pymupdf

from extract_perf import (
    DEFAULT_PNG_COMPRESS_LEVEL,
    evict_doc_context_cache,
    get_page_context,
    get_worker_doc,
    partition_pages,
    render_and_polish_png,
    resolve_workers,
    run_page_tasks,
)

_CAPTION_OR_EXERCISE_RE = re.compile(
    r"(?i)^(?:(?:FIGURE|Figure|TABLE|Table|Bảng)\s+\d+|\d+\.\s+\S)"
)
_SENTENCE_END_RE = re.compile(r"[?!,;:]\s*$|[A-Za-z]{2,}\.\s*$")
_MULTI_WORD_PROSE_RE = re.compile(r"\b[A-Za-z]{2,}\b.*\b[A-Za-z]{2,}\b")


def _normalize_text(raw: str) -> str:
    return re.sub(r"[\x00-\x1f]", "", raw).strip()


def _is_callout_frame(item: dict) -> bool:
    r = item.get("rect")
    if not r:
        return False
    rr = pymupdf.Rect(r)
    if rr.width < 120 or rr.height < 30 or item.get("fill"):
        return False
    col = item.get("color")
    if not col or len(col) < 3:
        return False
    return float(col[0]) > 0.7 and float(col[1]) < 0.45 and float(col[2]) < 0.45


def _rects_near(a: pymupdf.Rect, b: pymupdf.Rect, gap: float) -> bool:
    return (
        a.x0 - gap <= b.x1
        and b.x0 - gap <= a.x1
        and a.y0 - gap <= b.y1
        and b.y0 - gap <= a.y1
    )


def _cluster_image_items(
    items: list[dict],
    merge_gap: float = 4.0,
) -> list[list[dict]]:
    """Group overlapping or touching embedded image items into composite figures."""
    n = len(items)
    if n == 0:
        return []
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i: int, j: int) -> None:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    rects = [pymupdf.Rect(im["bbox"]) for im in items]
    order = sorted(range(n), key=lambda k: rects[k].x0)
    for ii in range(n):
        i = order[ii]
        a = rects[i]
        ax1_lim = a.x1 + merge_gap
        ay0_lim = a.y0 - merge_gap
        ay1_lim = a.y1 + merge_gap
        for jj in range(ii + 1, n):
            j = order[jj]
            b = rects[j]
            if b.x0 > ax1_lim:
                break
            if ay0_lim <= b.y1 and b.y0 <= ay1_lim:
                union(i, j)

    groups: dict[int, list[dict]] = {}
    for i, im in enumerate(items):
        groups.setdefault(find(i), []).append(im)

    # Sort clusters top-to-bottom, left-to-right by their union bbox
    clusters = list(groups.values())
    clusters.sort(
        key=lambda grp: (
            min(im["bbox"][1] for im in grp),
            min(im["bbox"][0] for im in grp),
        )
    )
    return clusters


def _collect_text_lines(
    page: pymupdf.Page,
) -> tuple[list[pymupdf.Rect], list[tuple[pymupdf.Rect, str]]]:
    """Split page text lines into prose/caption obstacles vs short figure labels."""
    obstacles: list[pymupdf.Rect] = []
    candidates: list[tuple[pymupdf.Rect, str]] = []
    for block in get_page_context(page).text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = _normalize_text("".join(s.get("text", "") for s in spans))
            if not raw:
                continue
            r = pymupdf.Rect(line["bbox"])
            if (
                _CAPTION_OR_EXERCISE_RE.match(raw)
                or _SENTENCE_END_RE.search(raw)
                or _MULTI_WORD_PROSE_RE.search(raw)
                or len(raw) > 14
                or r.width > 64.0
            ):
                obstacles.append(r)
            else:
                candidates.append((r, raw))

    # Promote wrapped lowercase prose fragments (e.g. 'di', 'am') aligned with a prose column
    short_labels: list[tuple[pymupdf.Rect, str]] = []
    long_obs = [o for o in obstacles if o.width >= 90.0]
    for r, raw in candidates:
        if re.fullmatch(r"[a-z]{2,}", raw):
            aligned_to_prose = any(
                abs(r.x0 - o.x0) <= 2.5
                and (0.0 <= r.y0 - o.y1 <= 28.0 or 0.0 <= o.y0 - r.y1 <= 28.0)
                for o in long_obs
            )
            if aligned_to_prose:
                obstacles.append(r)
                continue
        short_labels.append((r, raw))
    return obstacles, short_labels


def _obstacle_bounds(
    page: pymupdf.Page,
    rect: pymupdf.Rect,
    obstacles: list[pymupdf.Rect],
    margin: float = 1.5,
) -> tuple[float, float, float, float]:
    """Compute (wall_left, ceil_y, wall_right, floor_y) around rect from text obstacles."""
    wall_left = page.rect.x0
    ceil_y = page.rect.y0
    wall_right = page.rect.x1
    floor_y = page.rect.y1

    top_band_limit = rect.y0 + rect.height * 0.35
    bot_band_limit = rect.y0 + rect.height * 0.65

    for obs in obstacles:
        h_overlap = min(rect.x1, obs.x1) - max(rect.x0, obs.x0) > -6.0
        v_overlap = min(rect.y1, obs.y1) - max(rect.y0, obs.y0) > -6.0
        is_long_prose = obs.width >= 80.0
        in_top_shadow = is_long_prose and h_overlap and obs.y1 <= top_band_limit
        in_bot_shadow = is_long_prose and h_overlap and obs.y0 >= bot_band_limit

        # Ignore obstacles that lie mostly inside the image core (unless overlapping soft shadow edges)
        inter = rect & obs
        if (
            not inter.is_empty
            and (inter.width * inter.height) > 0.5 * (obs.width * obs.height)
            and not in_top_shadow
            and not in_bot_shadow
        ):
            continue

        if h_overlap:
            if obs.y1 <= rect.y0 + 3.0 or in_top_shadow:
                ceil_y = max(ceil_y, obs.y1 + margin)
            elif obs.y0 >= rect.y1 - 3.0 or in_bot_shadow:
                floor_y = min(floor_y, obs.y0 - margin)
        if v_overlap and not (in_top_shadow or in_bot_shadow):
            if obs.x1 <= rect.x0 + 3.0:
                wall_left = max(wall_left, obs.x1 + margin)
            elif obs.x0 >= rect.x1 - 3.0:
                wall_right = min(wall_right, obs.x0 - margin)

    return wall_left, ceil_y, wall_right, floor_y


def _is_tinted_banner_rect(item: dict, page_w: float, page_h: float) -> pymupdf.Rect | None:
    """Detect wide non-white filled heading/section banner boxes (e.g. Educative green bars)."""
    fill = item.get("fill")
    r = item.get("rect")
    if not fill or not r or len(fill) < 3:
        return None
    if min(float(c) for c in fill[:3]) >= 0.97:
        return None
    rr = pymupdf.Rect(r)
    if rr.width < page_w * 0.50 or rr.width >= page_w * 0.98:
        return None
    if rr.height < 16.0 or rr.height > page_h * 0.35:
        return None
    return rr


def _compute_render_clip(
    page: pymupdf.Page,
    base_rect: pymupdf.Rect,
    obstacles: list[pymupdf.Rect],
    short_labels: list[tuple[pymupdf.Rect, str]],
    pad: float = 12.0,
) -> pymupdf.Rect:
    """Expand base_rect for attached vector annotations/short labels, clamped against prose."""
    page_w = float(page.rect.width)
    page_h = float(page.rect.height)
    drawings = get_page_context(page).drawings

    # Clamp against wide non-white filled section banners sitting strictly above/below base_rect
    external_banners: list[pymupdf.Rect] = []
    for item in drawings:
        br = _is_tinted_banner_rect(item, page_w, page_h)
        if br is not None and (br.y1 <= base_rect.y0 + 3.0 or br.y0 >= base_rect.y1 - 3.0):
            external_banners.append(br)
    eff_obstacles = obstacles + external_banners if external_banners else obstacles

    wall_left, ceil_y, wall_right, floor_y = _obstacle_bounds(page, base_rect, eff_obstacles)
    safe_box = pymupdf.Rect(wall_left, ceil_y, wall_right, floor_y)

    u = pymupdf.Rect(base_rect)
    # 1. Include vector drawings (e.g. dimension arrows) attached near base_rect
    for item in drawings:
        r = item.get("rect")
        if not r or _is_callout_frame(item):
            continue
        if _is_tinted_banner_rect(item, page_w, page_h) is not None:
            continue
        rr = pymupdf.Rect(r)
        if rr.height <= 1.5 and rr.width > page.rect.width * 0.55:
            continue
        if not _rects_near(base_rect, rr, 16.0):
            continue
        if (
            rr.x0 < safe_box.x0
            or rr.x1 > safe_box.x1
            or rr.y0 < safe_box.y0
            or rr.y1 > safe_box.y1
        ):
            continue
        u |= rr

    # 2. Include short figure labels (e.g. '18 m', 'l', 'R', 'r') near u inside safe_box
    for lr, _ in short_labels:
        if not _rects_near(u, lr, 14.0):
            continue
        if (
            lr.x0 < safe_box.x0
            or lr.x1 > safe_box.x1
            or lr.y0 < safe_box.y0
            or lr.y1 > safe_box.y1
        ):
            continue
        u |= lr

    # Re-clamp after expansion so pad never touches adjacent prose/captions/banners
    wall_left, ceil_y, wall_right, floor_y = _obstacle_bounds(page, u, eff_obstacles)
    clip = pymupdf.Rect(
        max(page.rect.x0, wall_left, u.x0 - pad),
        max(page.rect.y0, ceil_y, u.y0 - pad),
        min(page.rect.x1, wall_right, u.x1 + pad),
        min(page.rect.y1, floor_y, u.y1 + pad),
    )
    clip &= page.rect
    return clip


def _extract_embedded_page_range_in_doc(
    doc: pymupdf.Document,
    out_dir: str,
    p_start: int,
    p_end: int,
    min_width: int,
    min_height: int,
    mode: str,
    zoom: float,
    pad: float,
    dedupe_xref: bool,
    force: bool,
    merge_gap: float,
    seen_xrefs: set[int],
) -> list[dict]:
    records: list[dict] = []
    for pno in range(p_start, p_end):
        page = doc[pno]
        ctx = get_page_context(page)
        infos = ctx.image_info

        if mode == "raw":
            for idx, im in enumerate(infos, 1):
                xref = int(im.get("xref") or 0)
                if xref <= 0:
                    continue
                if dedupe_xref and xref in seen_xrefs:
                    continue
                try:
                    info = doc.extract_image(xref)
                except Exception:
                    continue

                w = int(info.get("width") or 0)
                h = int(info.get("height") or 0)
                if w < min_width or h < min_height:
                    continue

                seen_xrefs.add(xref)
                ext = (info.get("ext") or "bin").lower()
                bbox = im.get("bbox")
                fname = f"embed_p{pno + 1:04d}_i{idx:03d}_x{xref}.{ext}"
                out_path = os.path.join(out_dir, fname)
                if force or not os.path.exists(out_path):
                    with open(out_path, "wb") as f:
                        f.write(info["image"])

                records.append(
                    {
                        "file": fname,
                        "page": pno + 1,
                        "index_on_page": idx,
                        "xref": xref,
                        "width": w,
                        "height": h,
                        "ext": ext,
                        "mode": mode,
                        "bbox": list(bbox) if bbox else None,
                    }
                )
            continue

        # mode == "render": cluster touching/overlapping rasters (including xref==0 inline/shading)
        valid_items: list[dict] = []
        for im in infos:
            bbox = im.get("bbox")
            if not bbox:
                continue
            r = pymupdf.Rect(bbox) & page.rect
            if r.width < 1.0 or r.height < 1.0:
                continue
            # Skip full-page background scans/watermarks
            if r.width > page.rect.width * 0.92 and r.height > page.rect.height * 0.92:
                continue
            valid_items.append(im)

        if not valid_items:
            continue

        clusters = _cluster_image_items(valid_items, merge_gap=merge_gap)
        obstacles, short_labels = _collect_text_lines(page)

        cluster_idx = 0
        for grp in clusters:
            u = pymupdf.Rect(grp[0]["bbox"])
            for im in grp[1:]:
                u |= pymupdf.Rect(im["bbox"])
            u &= page.rect

            max_px_w = max(int(im.get("width") or 0) for im in grp)
            max_px_h = max(int(im.get("height") or 0) for im in grp)
            if u.width < 24.0 or u.height < 24.0:
                continue
            if not (
                (max_px_w >= min_width and max_px_h >= min_height)
                or (u.width >= min_width and u.height >= min_height)
            ):
                continue

            xrefs = sorted({int(im.get("xref") or 0) for im in grp if int(im.get("xref") or 0) > 0})
            if dedupe_xref and xrefs and all(x in seen_xrefs for x in xrefs):
                continue
            seen_xrefs.update(xrefs)

            cluster_idx += 1
            primary_xref = xrefs[0] if xrefs else 0
            fname = f"embed_p{pno + 1:04d}_i{cluster_idx:03d}_x{primary_xref}.png"
            out_path = os.path.join(out_dir, fname)

            clip = _compute_render_clip(page, u, obstacles, short_labels, pad=pad)
            if force or not os.path.exists(out_path):
                render_and_polish_png(
                    page,
                    clip,
                    out_path,
                    zoom=zoom,
                    margin=16,
                    prefer_bottom_band=False,
                    run_trim_repair=True,
                    compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
                )

            records.append(
                {
                    "file": fname,
                    "page": pno + 1,
                    "index_on_page": cluster_idx,
                    "xref": primary_xref,
                    "xrefs": xrefs,
                    "tile_count": len(grp),
                    "width": max_px_w,
                    "height": max_px_h,
                    "ext": "png",
                    "mode": mode,
                    "bbox": [round(u.x0, 2), round(u.y0, 2), round(u.x1, 2), round(u.y1, 2)],
                    "clip_bbox": [round(clip.x0, 2), round(clip.y0, 2), round(clip.x1, 2), round(clip.y1, 2)],
                }
            )
    return records


def _process_embedded_worker_batch(args: tuple) -> list[dict]:
    (
        pdf_path,
        out_dir,
        p_start,
        p_end,
        min_width,
        min_height,
        mode,
        zoom,
        pad,
        force,
        merge_gap,
    ) = args
    doc = get_worker_doc(pdf_path)
    return _extract_embedded_page_range_in_doc(
        doc,
        out_dir,
        p_start,
        p_end,
        min_width,
        min_height,
        mode,
        zoom,
        pad,
        False,
        force,
        merge_gap,
        set(),
    )


def extract_all_embedded_images(
    pdf_path: str,
    out_dir: str,
    page_start: int = 0,
    page_end: int | None = None,
    min_width: int = 40,
    min_height: int = 40,
    mode: str = "render",
    zoom: float = 3.0,
    pad: float = 0.0,
    dedupe_xref: bool = False,
    force: bool = True,
    merge_gap: float = 4.0,
    workers: int | None = None,
    write_manifest_file: bool = True,
) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    try:
        start = max(0, page_start)
        end = page_end if page_end is not None else len(doc)
        end = min(end, len(doc))
        os.makedirs(out_dir, exist_ok=True)

        eff_workers = 1 if dedupe_xref else resolve_workers(max(0, end - start), workers=workers)
        if eff_workers <= 1 or end - start <= 1:
            records = _extract_embedded_page_range_in_doc(
                doc,
                out_dir,
                start,
                end,
                min_width,
                min_height,
                mode,
                zoom,
                pad,
                dedupe_xref,
                force,
                merge_gap,
                set(),
            )
        else:
            ranges = partition_pages(start, end, eff_workers)
            task_args = [
                (
                    pdf_path,
                    out_dir,
                    s,
                    e,
                    min_width,
                    min_height,
                    mode,
                    zoom,
                    pad,
                    force,
                    merge_gap,
                )
                for s, e in ranges
            ]
            records = []
            for batch in run_page_tasks(task_args, _process_embedded_worker_batch, workers=eff_workers):
                records.extend(batch)
    finally:
        evict_doc_context_cache(doc)
        doc.close()

    if write_manifest_file:
        manifest_path = os.path.join(out_dir, "embedded_images_manifest.json")
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(
                {"pdf": os.path.basename(pdf_path), "count": len(records), "images": records},
                f,
                indent=2,
                ensure_ascii=False,
            )
    return records


def main():
    parser = argparse.ArgumentParser(
        description="Extract all embedded raster images from a PDF (quality-first)"
    )
    parser.add_argument("pdf_path", help="Source PDF")
    parser.add_argument(
        "--out-dir",
        required=True,
        help="Output directory (e.g. output/<book>/images/embedded)",
    )
    parser.add_argument("--page-start", type=int, default=0, help="Inclusive 0-based start page")
    parser.add_argument("--page-end", type=int, help="Exclusive 0-based end page")
    parser.add_argument("--min-width", type=int, default=40, help="Skip images narrower than this")
    parser.add_argument("--min-height", type=int, default=40, help="Skip images shorter than this")
    parser.add_argument(
        "--mode",
        choices=("render", "raw"),
        default="render",
        help="render: page crop by bbox (default); raw: original embedded bytes",
    )
    parser.add_argument("--zoom", type=float, default=3.0, help="Render zoom when --mode render")
    parser.add_argument("--pad", type=float, default=0.0, help="Padding (pt) around bbox when --mode render")
    parser.add_argument(
        "--dedupe-xref",
        action="store_true",
        help="Keep only first occurrence of each image xref",
    )
    parser.add_argument("--no-force", action="store_true", help="Do not overwrite existing files")
    parser.add_argument(
        "--workers",
        type=int,
        help="Parallel worker processes (default: auto, 1 below 12 pages)",
    )
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    records = extract_all_embedded_images(
        args.pdf_path,
        args.out_dir,
        page_start=args.page_start,
        page_end=args.page_end,
        min_width=args.min_width,
        min_height=args.min_height,
        mode=args.mode,
        zoom=args.zoom,
        pad=args.pad,
        dedupe_xref=args.dedupe_xref,
        force=not args.no_force,
        workers=args.workers,
    )
    print(f"OK: Extracted {len(records)} embedded image(s) to '{args.out_dir}/'")
    print("OK: Wrote embedded_images_manifest.json")


if __name__ == "__main__":
    main()
