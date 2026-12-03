"""Extract PDF tables by clipping near TABLE / Table / Bảng captions.

Mirrors `caption_clip_figure_extractor.py`, but looks for table grids *below*
the caption (Stewart-style margin tables) instead of artwork above FIGURE.

Prefer PyMuPDF `find_tables` bbox; fall back to drawing/line union, then a
words-cluster band. After render, apply the same `vector_bbox_crop` polish
(adaptive margins, white canvas shortfall, hidden X/Y vectors sidecar).

Companion to `words_cluster_table_extractor.py` (cell text/JSON). This script
writes PNG crops for Markdown/review use. Wired via
`book_pipeline.py table-images` (and `postprocess --pdf`).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

import pymupdf

from caption_clip_figure_extractor import (
    _cluster_rects,
    _detect_margin_tables,
    _is_callout_frame,
    _normalize_caption_text,
    content_page_limit,
)
from extract_perf import (
    DEFAULT_PNG_COMPRESS_LEVEL,
    LayoutCache,
    attach_doc_layout_cache,
    evict_doc_context_cache,
    get_page_context,
    get_worker_doc,
    render_and_polish_png,
    resolve_workers,
    run_page_tasks,
)


# Real captions: "Table 1", "TABLE 2.3", "Bảng 1" — not mid-sentence "Table 1 gives…"
_CAPTION_START_RE = re.compile(
    r"(?i)^(?:TABLE|Table|Bảng)\s+(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+))?"
    r"(?=\s|$|[.:]|[\u2002\u2003])"
)


def table_id(ch: str, sub: str | None) -> str:
    if sub:
        return f"{ch}_{sub}"
    return ch.replace(".", "_")


def _caption_quality(fonts: str, norm: str, bbox: tuple, page_width: float) -> tuple:
    """Higher is better. Prefer bold/caption-font margin TABLE labels over body text."""
    is_myriad = bool(re.search(r"Myriad", fonts, re.I))
    is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
    # Margin tables are often left; some sit mid/right (e.g. Stewart Table 4).
    leftish = 1 if bbox[0] < page_width * 0.55 else 0
    short = 1 if len(norm) <= 48 else 0
    return (1 if is_myriad else 0, 1 if is_bold else 0, leftish, short, -len(norm))


def find_table_captions_on_page(page: pymupdf.Page) -> dict[str, pymupdf.Rect]:
    """Map table id -> caption rect for real TABLE/Bảng labels (not inline refs)."""
    ctx = get_page_context(page)
    cached = ctx.get_extra("table_captions")
    if cached is not None:
        return cached

    found: dict[str, tuple[tuple, pymupdf.Rect]] = {}
    page_w = page.rect.width
    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            if not spans:
                continue
            raw = "".join(s.get("text", "") for s in spans)
            norm = _normalize_caption_text(raw)
            m = _CAPTION_START_RE.match(norm)
            if not m:
                continue
            # Reject body prose after a Table N hit (e.g. "Table 1 gives estimates…")
            rest = norm[m.end() :].strip(" \t.:–—-\u2002\u2003")
            if len(rest) > 56:
                continue
            fonts = " ".join(s.get("font", "") for s in spans)
            is_myriad = bool(re.search(r"Myriad", fonts, re.I))
            is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
            if not is_myriad:
                if len(norm) > 56:
                    continue
                if not is_bold and len(norm) > 32:
                    continue
            tid = table_id(m.group(1), m.group(2))
            quality = _caption_quality(fonts, norm, line["bbox"], page_w)
            rect = pymupdf.Rect(line["bbox"])
            if tid not in found or quality > found[tid][0]:
                found[tid] = (quality, rect)
    result = {tid: rect for tid, (_, rect) in found.items()}
    ctx.set_extra("table_captions", result)
    return result


def _best_find_table(
    page: pymupdf.Page, caption: pymupdf.Rect
) -> pymupdf.Rect | None:
    """Nearest find_tables bbox whose top sits at/below the caption."""
    tabs = get_page_context(page).find_tables(extract_cells=False)
    if not tabs:
        return None
    best: pymupdf.Rect | None = None
    best_dist = 1e9
    for tab in tabs:
        bb = pymupdf.Rect(tab.bbox)
        # Grid is below (or barely overlapping) the caption title line.
        if bb.y1 < caption.y0 - 4:
            continue
        if bb.y0 < caption.y0 - 24:
            continue
        # Horizontally near the caption (margin or inline tables).
        if bb.x1 < caption.x0 - 40 or bb.x0 > caption.x1 + 80:
            # Still allow caption centered above a wider grid.
            if not (bb.x0 <= caption.x0 + 20 and bb.x1 >= caption.x1 - 20):
                continue
        dist = abs(bb.y0 - caption.y1)
        if dist < best_dist:
            best_dist = dist
            best = bb
    return best


def _union_drawing_bbox_below(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    y_pad_below: float = 320.0,
) -> pymupdf.Rect | None:
    """Union drawing/line rects in the cluster immediately below the caption."""
    y_top = caption.y1 - 2
    y_bot = min(page.rect.y1 - 20, caption.y1 + y_pad_below)

    bands: list[pymupdf.Rect] = []
    for item in get_page_context(page).drawings:
        r = item.get("rect")
        if not r:
            continue
        if _is_callout_frame(item):
            continue
        rr = pymupdf.Rect(r)
        # Keep thin rule lines (h≈0) that form table grids; skip tiny ornaments.
        area = rr.width * max(rr.height, 0.5)
        if area < 8 and rr.width < 20:
            continue
        if rr.y1 < y_top or rr.y0 > y_bot:
            continue
        # Keep drawings near the caption column (left margin or mid-page tables).
        if rr.x1 < caption.x0 - 60 or rr.x0 > caption.x1 + 160:
            continue
        # Ignore full-width footer rules.
        if rr.width > page.rect.width * 0.55 and rr.height < 8:
            continue
        bands.append(rr)

    if not bands:
        return None

    clusters = _cluster_rects(bands, gap=14.0)

    def score(cluster: list[pymupdf.Rect]) -> tuple:
        top = min(r.y0 for r in cluster)
        area = sum(r.width * max(r.height, 0.5) for r in cluster)
        return (abs(top - caption.y1), -area)

    below = [c for c in clusters if min(r.y0 for r in c) >= caption.y0 - 2]
    pool = below or clusters
    best = min(pool, key=score)
    u = best[0]
    for b in best[1:]:
        u |= b

    # Merge contiguous clusters that continue the same narrow table column.
    for cluster in below:
        top = min(r.y0 for r in cluster)
        bot = max(r.y1 for r in cluster)
        if top > u.y1 + 18:
            continue
        if bot < u.y0 - 4:
            continue
        cx = (min(r.x0 for r in cluster) + max(r.x1 for r in cluster)) / 2
        if cx < u.x0 - 30 or cx > u.x1 + 30:
            continue
        for r in cluster:
            u |= r

    if u.width < 28 or u.height < 20:
        return None
    return u


def _words_cluster_bbox(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    max_height: float = 300.0,
    max_width: float = 160.0,
) -> pymupdf.Rect | None:
    """Fallback: bbox of word glyphs clustered below a narrow margin table caption."""
    words = get_page_context(page).text_words
    y0 = caption.y1
    y1 = min(page.rect.y1, y0 + max_height)
    x0 = max(page.rect.x0, caption.x0 - 16)
    x1 = min(page.rect.x1, max(caption.x1, caption.x0 + max_width) + 12)
    region = [
        w
        for w in words
        if w[1] >= y0 - 1 and w[3] <= y1 and w[0] >= x0 - 2 and w[2] <= x1 + 8
        and w[1] > caption.y1 + 1
    ]
    if len(region) < 4:
        return None
    bx0 = min(w[0] for w in region)
    by0 = min(w[1] for w in region)
    bx1 = max(w[2] for w in region)
    by1 = max(w[3] for w in region)
    u = pymupdf.Rect(bx0, by0, bx1, by1)
    if u.width < 24 or u.height < 24:
        return None
    return u


def _stop_before_body_text_below(
    page: pymupdf.Page,
    clip: pymupdf.Rect,
    caption: pymupdf.Rect,
) -> pymupdf.Rect:
    """Cut the right edge before a long body-text column beside the table."""
    limit = clip.x1
    for block in get_page_context(page).text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            r = pymupdf.Rect(line["bbox"])
            if r.width < 110:
                continue
            if r.y1 < clip.y0 + 4 or r.y0 > clip.y1 - 2:
                continue
            raw = _normalize_caption_text(
                "".join(s.get("text", "") for s in line.get("spans") or [])
            )
            if _CAPTION_START_RE.match(raw):
                continue
            if r.x0 > clip.x0 + 36:
                limit = min(limit, r.x0 - 8)
    if limit < clip.x0 + 36:
        return clip
    return pymupdf.Rect(clip.x0, clip.y0, limit, clip.y1)


def _union_table_bbox(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    include_caption: bool = True,
) -> pymupdf.Rect | None:
    """Resolve table grid bbox below caption; optionally union the caption title."""
    grid = _best_find_table(page, caption)
    method = "find_tables" if grid is not None else None
    if grid is None:
        grid = _union_drawing_bbox_below(page, caption)
        method = "drawings" if grid is not None else None
    if grid is None:
        grid = _words_cluster_bbox(page, caption)
        method = "words" if grid is not None else None
    if grid is None:
        return None

    left_pad = 28
    u = pymupdf.Rect(
        grid.x0 - left_pad,
        grid.y0 - 8,
        grid.x1 + 24,
        grid.y1 + 12,
    )
    if include_caption:
        u |= pymupdf.Rect(
            min(u.x0, caption.x0 - 8),
            caption.y0 - 6,
            max(u.x1, caption.x1 + 8),
            u.y1,
        )
    u = _stop_before_body_text_below(page, u, caption)
    u &= page.rect
    if u.width < 36 or u.height < 28:
        return None
    # Stash method on rect via unused attribute is awkward; caller ignores method.
    u._table_method = method  # type: ignore[attr-defined]
    return u


def _render_clip(page: pymupdf.Page, clip: pymupdf.Rect, out_path: str, zoom: float = 2.5) -> None:
    try:
        from vector_bbox_crop import DEFAULT_MARGIN
    except Exception:
        DEFAULT_MARGIN = 24
    render_and_polish_png(
        page,
        clip,
        out_path,
        zoom=zoom,
        margin=DEFAULT_MARGIN,
        prefer_bottom_band=False,
        run_trim_repair=True,
        compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
    )


def _extract_tables_on_single_page(
    page: pymupdf.Page,
    pno: int,
    page_caps: list[tuple[str, pymupdf.Rect]],
    images_dir: str,
    zoom: float,
    force: bool,
    include_caption: bool,
    include_unlabeled: bool,
) -> list[tuple[str, dict]]:
    ctx = get_page_context(page)
    out_items: list[tuple[str, dict]] = []
    claimed_rects: list[pymupdf.Rect] = []

    for tid, caption in sorted(page_caps, key=lambda x: x[1].y0):
        key = tid.replace(".", "-")
        fname_png = f"table_{tid}.png"
        out_png = os.path.join(images_dir, fname_png)

        clip = _union_table_bbox(page, caption, include_caption=include_caption)
        if clip is None:
            clip = pymupdf.Rect(
                max(page.rect.x0 + 8, caption.x0 - 20),
                max(page.rect.y0 + 8, caption.y0 - 4),
                min(page.rect.x1 - 8, caption.x1 + 140),
                min(page.rect.y1 - 16, caption.y1 + 260),
            )
            method = "band"
        else:
            method = getattr(clip, "_table_method", "bbox") or "bbox"

        claimed_rects.append(clip)
        if force or not os.path.exists(out_png):
            _render_clip(page, clip, out_png, zoom=zoom)
        out_items.append(
            (
                key,
                {
                    "file": fname_png,
                    "page": pno + 1,
                    "method": method,
                    "bbox": [round(v, 2) for v in clip],
                },
            )
        )

    if include_unlabeled:
        callouts = [
            pymupdf.Rect(item["rect"])
            for item in ctx.drawings
            if _is_callout_frame(item) and item.get("rect")
        ]
        raw_tabs = list(ctx.find_tables(extract_cells=True))
        raw_tabs.sort(key=lambda t: (t.bbox[1], t.bbox[0]))
        idx = 0
        for tab in raw_tabs:
            tb = pymupdf.Rect(tab.bbox)
            if tb.width < 36.0 or tb.height < 24.0:
                continue
            if any(tb.intersects(cr) for cr in claimed_rects):
                continue
            if any(tb.intersects(co) for co in callouts):
                continue
            raw = tab.extract() or []
            if len(raw) < 2 or max((len(r) for r in raw), default=0) < 2:
                continue
            idx += 1
            claimed_rects.append(tb)
            key = f"tbl_p{pno + 1:04d}_i{idx:03d}"
            fname_png = f"{key}.png"
            out_png = os.path.join(images_dir, fname_png)
            clip = pymupdf.Rect(
                max(page.rect.x0, tb.x0 - 4.0),
                max(page.rect.y0, tb.y0 - 4.0),
                min(page.rect.x1, tb.x1 + 4.0),
                min(page.rect.y1, tb.y1 + 4.0),
            )
            if force or not os.path.exists(out_png):
                _render_clip(page, clip, out_png, zoom=zoom)
            out_items.append(
                (
                    key,
                    {
                        "file": fname_png,
                        "page": pno + 1,
                        "method": "find_tables_unlabeled",
                        "bbox": [round(v, 2) for v in tb],
                    },
                )
            )
    return out_items


def _process_table_img_batch(args: tuple) -> list[tuple[str, dict]]:
    pdf_path, page_jobs, images_dir, zoom, force, include_caption, include_unlabeled, use_cache = args
    doc = get_worker_doc(pdf_path)
    attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
    items: list[tuple[str, dict]] = []
    for pno, cap_tuples in page_jobs:
        page = doc[pno]
        page_caps = [(tid, pymupdf.Rect(cb)) for tid, cb in cap_tuples]
        items.extend(
            _extract_tables_on_single_page(
                page,
                pno,
                page_caps,
                images_dir,
                zoom,
                force,
                include_caption,
                include_unlabeled,
            )
        )
    return items


def extract_caption_clip_tables(
    pdf_path: str,
    images_dir: str,
    page_end: int | None = None,
    page_start: int = 0,
    zoom: float = 2.5,
    force: bool = True,
    include_caption: bool = True,
    ids: set[str] | None = None,
    include_unlabeled: bool = False,
    workers: int | None = None,
    use_cache: bool = True,
) -> dict[str, dict]:
    """Extract table PNGs. Returns map key -> {file, page, method}."""
    doc = pymupdf.open(pdf_path)
    try:
        attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
        end = page_end if page_end is not None else content_page_limit(doc, use_cache=use_cache)
        end = min(end, len(doc))
        os.makedirs(images_dir, exist_ok=True)
        extracted: dict[str, dict] = {}

        seen_tids: set[str] = set()
        work_jobs: list[tuple[int, list[tuple[str, tuple[float, float, float, float]]]]] = []
        for pno in range(max(0, page_start), end):
            page = doc[pno]
            owned: list[tuple[str, tuple[float, float, float, float]]] = []
            for tid, cap in find_table_captions_on_page(page).items():
                if tid in seen_tids:
                    continue
                if ids is not None and tid not in ids:
                    continue
                seen_tids.add(tid)
                owned.append((tid, (cap.x0, cap.y0, cap.x1, cap.y1)))
            if owned or include_unlabeled:
                work_jobs.append((pno, owned))

        eff_workers = resolve_workers(len(work_jobs), workers=workers)
        if eff_workers <= 1 or len(work_jobs) <= 1:
            for pno, cap_tuples in work_jobs:
                page = doc[pno]
                page_caps = [(tid, pymupdf.Rect(cb)) for tid, cb in cap_tuples]
                for key, info in _extract_tables_on_single_page(
                    page,
                    pno,
                    page_caps,
                    images_dir,
                    zoom,
                    force,
                    include_caption,
                    include_unlabeled,
                ):
                    extracted[key] = info
            return extracted

        n_chunks = min(len(work_jobs), eff_workers * 2)
        base, rem = divmod(len(work_jobs), n_chunks)
        task_args: list[tuple] = []
        cur = 0
        for i in range(n_chunks):
            sz = base + (1 if i < rem else 0)
            chunk = work_jobs[cur : cur + sz]
            cur += sz
            task_args.append(
                (
                    pdf_path,
                    chunk,
                    images_dir,
                    zoom,
                    force,
                    include_caption,
                    include_unlabeled,
                    use_cache,
                )
            )

        for batch in run_page_tasks(task_args, _process_table_img_batch, workers=eff_workers):
            for key, info in batch:
                extracted[key] = info
        return extracted
    finally:
        evict_doc_context_cache(doc)
        doc.close()


def extract_unlabelled_margin_tables(
    page: pymupdf.Page,
    images_dir: str,
    prefix: str = "table_margin",
    zoom: float = 2.5,
    force: bool = True,
) -> list[str]:
    """Extract Stewart-style unlabelled vertical-border margin tables on a page."""
    os.makedirs(images_dir, exist_ok=True)
    cap_rects = list(find_table_captions_on_page(page).values())
    saved: list[str] = []
    idx = 1
    for t_rect in _detect_margin_tables(page):
        # Skip if already paired with a Table N caption above it
        if any(c.y1 <= t_rect.y0 + 24 and c.y1 >= t_rect.y0 - 40 and abs(c.x0 - t_rect.x0) < 60 for c in cap_rects):
            continue
        out_png = os.path.join(images_dir, f"{prefix}_{idx}.png")
        if force or not os.path.exists(out_png):
            _render_clip(page, t_rect, out_png, zoom=zoom)
        saved.append(out_png)
        idx += 1
    return saved


def write_manifest(images_dir: str, extracted: dict[str, dict]) -> None:
    manifest = os.path.join(images_dir, "tables_clip_manifest.json")
    files = {k: v["file"] for k, v in extracted.items()}
    with open(manifest, "w", encoding="utf-8") as f:
        json.dump(
            {"count": len(extracted), "tables": files, "details": extracted},
            f,
            indent=2,
            ensure_ascii=False,
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Extract PDF tables by clipping near TABLE/Table/Bảng captions "
            "(vector/find_tables preferred; vector_bbox_crop polish)"
        )
    )
    parser.add_argument("pdf_path", help="Source PDF")
    parser.add_argument(
        "--out-dir",
        required=True,
        help="Images directory, e.g. output/<book>/images/<chapter> or .../tables",
    )
    parser.add_argument("--page-start", type=int, default=0, help="Inclusive start page index (0-based)")
    parser.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    parser.add_argument("--zoom", type=float, default=2.5, help="Render zoom for clips")
    parser.add_argument("--no-force", action="store_true", help="Do not overwrite existing image files")
    parser.add_argument(
        "--no-caption",
        action="store_true",
        help="Crop grid only (exclude the Table N title line)",
    )
    parser.add_argument("--ids", nargs="*", help="Only extract these table ids (e.g. 1 2)")
    parser.add_argument(
        "--include-unlabeled",
        action="store_true",
        help="Also extract unlabeled grid tables via find_tables (e.g. exercise tables)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        help="Parallel worker processes (default: auto, 1 below 12 pages)",
    )
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Disable disk layout cache for this run",
    )
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    id_set = set(args.ids) if args.ids else None
    extracted = extract_caption_clip_tables(
        args.pdf_path,
        args.out_dir,
        page_end=args.page_end,
        page_start=args.page_start,
        zoom=args.zoom,
        force=not args.no_force,
        include_caption=not args.no_caption,
        ids=id_set,
        include_unlabeled=args.include_unlabeled,
        workers=args.workers,
        use_cache=not args.no_cache,
    )
    write_manifest(args.out_dir, extracted)
    print(f"OK: Extracted {len(extracted)} table(s) to '{args.out_dir}/'")
    for key, info in sorted(extracted.items(), key=lambda x: x[0]):
        print(f"  table_{key}: page {info['page']} method={info['method']} -> {info['file']}")
    print("OK: Wrote tables_clip_manifest.json")


if __name__ == "__main__":
    main()
