"""Extract PDF figures by clipping near FIGURE/Figure captions.

Prefer rendering vector artwork above the caption (clip pixmap).
Fall back to embedded raster images when no usable drawings exist.

Use this for textbooks where figures are vector drawings labeled
"FIGURE n" / "Figure n" near the artwork (as opposed to only embedded rasters).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

import pymupdf


CAPTION_RE = re.compile(
    r"(?i)\b(?:FIGURE|Figure)\s+(\d+(?:\.\d+)?)(?:-(\d+))?(?:\s*[\.:])?",
)
# Optional heuristic: stop before appended foreign PDF tail if this marker appears.
APPEND_TAIL_MARKER = re.compile(r"First published in July 2021", re.IGNORECASE)


def content_page_limit(doc: pymupdf.Document) -> int:
    """Return exclusive end page index (skip appended foreign PDF tail / Index)."""
    for pno in range(len(doc) - 1, max(0, len(doc) // 3), -1):
        if APPEND_TAIL_MARKER.search(doc[pno].get_text("text") or ""):
            return pno
    toc = doc.get_toc()
    if toc:
        starts = [max(0, page - 1) for _, title, page in toc if re.match(r"(?i)^index\b", title.strip())]
        if starts:
            return starts[0]
    return len(doc)


def fig_id(ch: str, sub: str | None) -> str:
    if sub:
        return f"{ch}_{sub}"
    return ch.replace(".", "_")


# Many textbooks encode real figure captions as bold caption fonts
# (e.g. MyriadPro-Bold "FIGURE \x03N"), so page.search_for("FIGURE N") often hits
# only inline body-text "Figure N". Do NOT treat "Figure 2) and computing..." as a
# caption: after the number require end / en-space / punctuation / short title —
# not ")" or mid-sentence prose.
_CAPTION_START_RE = re.compile(
    r"(?i)^FIGURE\s+(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+))?(?=\s|$|[.:]|[\u2002\u2003])"
)


def _normalize_caption_text(raw: str) -> str:
    """Strip PDF control chars (e.g. \\x03) between FIGURE and the number."""
    return re.sub(r"[\x00-\x1f]", "", raw).strip()


def _caption_quality(fonts: str, norm: str, bbox: tuple, page_width: float) -> tuple:
    """Higher is better. Prefer bold/caption-font margin FIGURE labels over body 'Figure N'."""
    is_myriad = bool(re.search(r"Myriad", fonts, re.I))
    is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
    left = 1 if bbox[0] < page_width * 0.35 else 0
    short = 1 if len(norm) <= 40 else 0
    return (1 if is_myriad else 0, 1 if is_bold else 0, left, short, -len(norm))


def find_figure_captions_on_page(page: pymupdf.Page) -> dict[str, pymupdf.Rect]:
    """Map fig id -> caption rect for real FIGURE labels (not inline references)."""
    found: dict[str, tuple[tuple, pymupdf.Rect]] = {}
    page_w = page.rect.width
    for block in page.get_text("dict").get("blocks", []):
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
            # Reject body prose after a Figure N hit (e.g. "Figure 2 and computing…")
            rest = norm[m.end() :].strip(" \t.:–—-")
            if len(rest) > 48:
                continue
            fonts = " ".join(s.get("font", "") for s in spans)
            is_myriad = bool(re.search(r"Myriad", fonts, re.I))
            is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
            # Reject body-text lines that merely mention "Figure N"
            if not is_myriad:
                if line["bbox"][0] > page_w * 0.4:
                    continue
                if len(norm) > 48:
                    continue
                if not is_bold and len(norm) > 28:
                    continue
            fid = fig_id(m.group(1), m.group(2))
            quality = _caption_quality(fonts, norm, line["bbox"], page_w)
            rect = pymupdf.Rect(line["bbox"])
            if fid not in found or quality > found[fid][0]:
                found[fid] = (quality, rect)
    return {fid: rect for fid, (_, rect) in found.items()}


def _caption_rects(page: pymupdf.Page, fid: str) -> list[pymupdf.Rect]:
    """Locate caption rectangles for FIGURE fid (real labels, not inline refs)."""
    caps = find_figure_captions_on_page(page)
    if fid in caps:
        return [caps[fid]]
    # Also try dotted / underscored variants
    alt = fid.replace("_", ".")
    if alt in caps:
        return [caps[alt]]
    # Last resort: search_for, but filter out mid-sentence hits via width+x0
    rects: list[pymupdf.Rect] = []
    for label in (f"FIGURE {fid}", f"Figure {fid}"):
        rects.extend(page.search_for(label) or [])
    return [r for r in rects if r.width >= 28 and r.x0 < page.rect.width * 0.45]


def _pick_caption(rects: list[pymupdf.Rect], page: pymupdf.Page) -> pymupdf.Rect | None:
    """Prefer left-margin captions; else the lowest on the page."""
    if not rects:
        return None
    margin = [r for r in rects if r.x0 < page.rect.width * 0.35]
    pool = margin or rects
    return max(pool, key=lambda r: r.y0)


def _cluster_rects(rects: list[pymupdf.Rect], gap: float = 18.0) -> list[list[pymupdf.Rect]]:
    """Cluster rectangles that vertically overlap or sit within gap."""
    if not rects:
        return []
    ordered = sorted(rects, key=lambda r: r.y0)
    clusters: list[list[pymupdf.Rect]] = [[ordered[0]]]
    for r in ordered[1:]:
        cur = clusters[-1]
        top = min(x.y0 for x in cur)
        bot = max(x.y1 for x in cur)
        if r.y0 <= bot + gap:
            cur.append(r)
        else:
            clusters.append([r])
    return clusters


# After ")" there is often a space (not a word-boundary), so do not use \b.
_PANEL_LABEL_RE = re.compile(r"(?i)^\([a-d]\)(?=\s|$|[A-Za-z“\"])")


def _is_callout_frame(item: dict) -> bool:
    """Tip/callout boxes: large stroked red rectangles, not figure artwork."""
    r = item.get("rect")
    if not r:
        return False
    rr = pymupdf.Rect(r)
    if rr.width < 140 or rr.height < 36:
        return False
    # Filled shapes are usually artwork; tip boxes are stroke-only.
    if item.get("fill"):
        return False
    color = item.get("color")
    if not color or len(color) < 3:
        return False
    red, green, blue = float(color[0]), float(color[1]), float(color[2])
    return red > 0.7 and green < 0.45 and blue < 0.45


def _panel_labels_above_caption(page: pymupdf.Page, caption: pymupdf.Rect) -> list[pymupdf.Rect]:
    """Collect (a)/(b)/… labels stacked above a FIGURE caption (multi-panel)."""
    found: list[pymupdf.Rect] = []
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            raw = _normalize_caption_text(
                "".join(s.get("text", "") for s in (line.get("spans") or []))
            )
            if not _PANEL_LABEL_RE.match(raw):
                continue
            r = pymupdf.Rect(line["bbox"])
            if r.y1 >= caption.y0 - 1:
                continue
            if r.y0 < caption.y0 - 320:
                continue
            # Panel labels sit near the figure column, not deep in body text.
            if r.x0 > caption.x0 + 160:
                continue
            found.append(r)
    return sorted(found, key=lambda r: r.y0)


def _sibling_figure_left_edge(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
) -> float | None:
    """If another FIGURE caption sits to the right at a similar band, return its x0."""
    limit = None
    for fid, other in find_figure_captions_on_page(page).items():
        if other == caption:
            continue
        if abs(other.y0 - caption.y0) > 80 and other.y0 < caption.y0 - 20:
            # Side-by-side figures often share a baseline; also allow slightly lower.
            if other.y0 < caption.y0 - 120:
                continue
        if other.x0 <= caption.x0 + 40:
            continue
        if other.y1 < caption.y0 - 200:
            continue
        if other.y0 > caption.y1 + 40:
            continue
        limit = other.x0 - 10 if limit is None else min(limit, other.x0 - 10)
    return limit


def _expand_for_labels(
    page: pymupdf.Page,
    art: pymupdf.Rect,
    caption: pymupdf.Rect,
) -> pymupdf.Rect:
    """Grow the artwork rect to include short nearby labels (Ox/Oy, P, y=f(x)).

    Prefer keeping axis labels and caption-adjacent figure text; allow a wider
    halo than a tight ink bbox so letters are not clipped later.
    """
    u = pymupdf.Rect(art)
    y0 = art.y0 - 28
    y1 = min(caption.y0 - 1, art.y1 + 36)
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            if _CAPTION_START_RE.match(raw):
                continue
            is_panel = bool(_PANEL_LABEL_RE.match(raw))
            # Skip long body lines in the text column (keep panel subcaptions).
            if not is_panel and len(raw) > 56 and line["bbox"][0] > page.rect.width * 0.28:
                continue
            line_r = pymupdf.Rect(line["bbox"])
            if line_r.y1 < y0 or line_r.y0 > y1:
                continue
            # Whole panel subcaption line (may be wider than a glyph span).
            if is_panel and line_r.x0 <= art.x1 + 48 and line_r.x1 >= art.x0 - 48:
                u |= line_r
                continue
            for span in spans:
                r = pymupdf.Rect(span["bbox"])
                # Axis titles like "Q (coulombs)" can be wider than a single glyph.
                if r.width > 110 or r.height > 24:
                    continue
                # Axis label "y" / "0" sit just left of Oy; keep that side wider.
                if r.x0 > art.x1 + 48 or r.x1 < art.x0 - 48:
                    continue
                u |= r
    return u


def _stop_before_body_text(
    page: pymupdf.Page,
    clip: pymupdf.Rect,
    caption: pymupdf.Rect,
) -> pymupdf.Rect:
    """Cut the right edge before a long text line that shares the figure's vertical band."""
    limit = clip.x1
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            r = pymupdf.Rect(line["bbox"])
            if r.width < 110:
                continue
            if r.y1 < clip.y0 + 4 or r.y0 > min(caption.y0, clip.y1) - 2:
                continue
            raw = _normalize_caption_text(
                "".join(s.get("text", "") for s in line.get("spans") or [])
            )
            if _CAPTION_START_RE.match(raw):
                continue
            if _PANEL_LABEL_RE.match(raw):
                continue
            if r.x0 > clip.x0 + 40:
                limit = min(limit, r.x0 - 8)
    sibling = _sibling_figure_left_edge(page, caption)
    if sibling is not None:
        limit = min(limit, sibling)
    if limit < clip.x0 + 36:
        return clip
    return pymupdf.Rect(clip.x0, clip.y0, limit, clip.y1)


def _union_drawing_bbox(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    y_pad_above: float = 280.0,
    y_below_caption: float = 4.0,
) -> pymupdf.Rect | None:
    """Union drawing rects in the cluster(s) immediately above the caption.

    Stacked figure panels (a)/(b) are merged. Red tip/callout frames and a
    side-by-side sibling FIGURE are excluded.
    """
    panels = _panel_labels_above_caption(page, caption)
    y_pad = y_pad_above
    if panels:
        # Reach the topmost panel label with a little headroom for Oy.
        y_pad = max(y_pad_above, caption.y0 - panels[0].y0 + 90)
    y_top = max(page.rect.y0 + 40, caption.y0 - y_pad)
    y_bot = caption.y0 + y_below_caption

    # Do not grow upward into a red tip box sitting *above* the figure.
    # Ignore side-margin tip boxes that only overlap the figure vertically.
    callout_ceiling = (panels[0].y0 - 8) if panels else (caption.y0 - 100)
    callout_bottom = None
    for item in page.get_drawings() or []:
        if not _is_callout_frame(item):
            continue
        rr = pymupdf.Rect(item["rect"])
        if rr.y1 <= callout_ceiling and rr.y1 > y_top - 20:
            callout_bottom = rr.y1 if callout_bottom is None else max(callout_bottom, rr.y1)
    if callout_bottom is not None:
        y_top = max(y_top, callout_bottom + 6)

    bands: list[pymupdf.Rect] = []
    for item in page.get_drawings() or []:
        r = item.get("rect")
        if not r:
            continue
        if _is_callout_frame(item):
            continue
        rr = pymupdf.Rect(r)
        # Skip tiny bullets / ornaments (e.g. section-header squares)
        if rr.width * rr.height < 120 or (rr.width < 14 and rr.height < 14):
            continue
        if rr.y1 < y_top or rr.y0 > y_bot:
            continue
        # Margin captions: allow full-width artwork (e.g. multi-panel figures)
        if caption.x0 < page.rect.width * 0.35:
            if rr.x1 < page.rect.x0 + 8:
                continue
        else:
            if rr.x1 < caption.x0 - 140 or rr.x0 > caption.x0 + 420:
                continue
        bands.append(rr)

    if not bands:
        return None

    clusters = _cluster_rects(bands, gap=22.0)
    # Pick cluster whose bottom is closest above the caption
    def score(cluster: list[pymupdf.Rect]) -> tuple:
        bot = max(r.y1 for r in cluster)
        area = sum(r.width * r.height for r in cluster)
        return (abs(bot - caption.y0), -area)

    above = [c for c in clusters if max(r.y1 for r in c) <= caption.y0 + 4]
    pool = above or clusters
    best = min(pool, key=score)
    u = best[0]
    for b in best[1:]:
        u |= b

    # Stacked (a)/(b) panels: merge every cluster from the top panel down to caption.
    if panels and above:
        top_y = panels[0].y0 - 40
        for cluster in above:
            top = min(r.y0 for r in cluster)
            bot = max(r.y1 for r in cluster)
            if bot < top_y:
                continue
            if top > caption.y0:
                continue
            for r in cluster:
                u |= r

    u = _expand_for_labels(page, u, caption)
    # Modest PDF pad so labels survive; vector_bbox_crop adds white canvas
    # left padding only when the rendered clip is still too tight.
    left_pad = 28
    u = pymupdf.Rect(
        u.x0 - left_pad,
        u.y0 - 16,
        u.x1 + 24,
        min(caption.y0 - 2, u.y1 + 12),
    )
    if callout_bottom is not None:
        u.y0 = max(u.y0, callout_bottom + 4)
    u = _stop_before_body_text(page, u, caption)
    u &= page.rect
    if u.width < 40 or u.height < 28:
        return None
    return u


def _render_clip(page: pymupdf.Page, clip: pymupdf.Rect, out_path: str, zoom: float = 2.5) -> None:
    mat = pymupdf.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
    pix.save(out_path)
    try:
        from vector_bbox_crop import DEFAULT_MARGIN, crop_image_file

        # Err on more padding around ink rather than aggressive tight crop.
        crop_image_file(out_path, margin=DEFAULT_MARGIN)
    except Exception:
        # Keep rendered file even if trim deps fail
        pass


def _extract_raster_near_caption(
    doc: pymupdf.Document,
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    used_xrefs: set[int],
) -> tuple[bytes, str, int] | None:
    imgs = [
        im
        for im in page.get_image_info(xrefs=True)
        if im["width"] > 60 and im["height"] > 40 and im["xref"] not in used_xrefs
    ]
    cands = [im for im in imgs if im["bbox"][3] <= caption.y0 + 40]
    if not cands:
        cands = imgs
    if not cands:
        return None
    best = max(cands, key=lambda im: (im["width"] * im["height"], -abs(im["bbox"][3] - caption.y0)))
    try:
        info = doc.extract_image(best["xref"])
    except ValueError:
        return None
    return info["image"], info["ext"], best["xref"]


def extract_caption_clip_figures(
    pdf_path: str,
    images_dir: str,
    page_end: int | None = None,
    page_start: int = 0,
    zoom: float = 2.5,
    force: bool = True,
) -> dict[str, str]:
    doc = pymupdf.open(pdf_path)
    end = page_end if page_end is not None else content_page_limit(doc)
    os.makedirs(images_dir, exist_ok=True)
    extracted: dict[str, str] = {}
    used_xrefs: set[int] = set()

    for pno in range(page_start, end):
        page = doc[pno]
        page_caps: list[tuple[str, pymupdf.Rect]] = []
        for fid, cap in find_figure_captions_on_page(page).items():
            if fid in extracted:
                continue
            page_caps.append((fid, cap))

        for fid, caption in sorted(page_caps, key=lambda x: x[1].y0):
            key = fid.replace(".", "-")
            fname_png = f"fig_{fid}.png"
            out_png = os.path.join(images_dir, fname_png)

            clip = _union_drawing_bbox(page, caption)
            if clip is not None:
                if force or not os.path.exists(out_png):
                    _render_clip(page, clip, out_png, zoom=zoom)
                extracted[key] = fname_png
                continue

            raster = _extract_raster_near_caption(doc, page, caption, used_xrefs)
            if raster is None:
                # Last resort: clip a band above the caption
                band = pymupdf.Rect(
                    max(page.rect.x0 + 10, caption.x0 - 80),
                    max(page.rect.y0 + 20, caption.y0 - 220),
                    min(page.rect.x1 - 10, caption.x1 + 280),
                    caption.y1 + 2,
                )
                if force or not os.path.exists(out_png):
                    _render_clip(page, band, out_png, zoom=zoom)
                extracted[key] = fname_png
                continue

            data, ext, xref = raster
            used_xrefs.add(xref)
            fname = f"fig_{fid}.{ext}"
            out_path = os.path.join(images_dir, fname)
            if force or not os.path.exists(out_path):
                with open(out_path, "wb") as f:
                    f.write(data)
                try:
                    from vector_bbox_crop import DEFAULT_MARGIN, crop_image_file

                    crop_image_file(out_path, margin=DEFAULT_MARGIN)
                except Exception:
                    pass
            extracted[key] = fname

    doc.close()
    return extracted


def write_manifest(images_dir: str, extracted: dict[str, str]) -> None:
    manifest = os.path.join(images_dir, "figures_manifest.json")
    with open(manifest, "w", encoding="utf-8") as f:
        json.dump({"count": len(extracted), "figures": extracted}, f, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Extract PDF figures by clipping near FIGURE captions (vector preferred)"
    )
    parser.add_argument("pdf_path", help="Source PDF")
    parser.add_argument("--out-dir", required=True, help="Images directory, e.g. output/<book>/images")
    parser.add_argument("--page-start", type=int, default=0, help="Inclusive start page index (0-based)")
    parser.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    parser.add_argument("--zoom", type=float, default=2.5, help="Render zoom for vector clips")
    parser.add_argument("--no-force", action="store_true", help="Do not overwrite existing image files")
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    extracted = extract_caption_clip_figures(
        args.pdf_path,
        args.out_dir,
        page_end=args.page_end,
        page_start=args.page_start,
        zoom=args.zoom,
        force=not args.no_force,
    )
    write_manifest(args.out_dir, extracted)
    print(f"OK: Extracted {len(extracted)} figure(s) to '{args.out_dir}/'")
    print("OK: Wrote figures_manifest.json")


if __name__ == "__main__":
    main()
