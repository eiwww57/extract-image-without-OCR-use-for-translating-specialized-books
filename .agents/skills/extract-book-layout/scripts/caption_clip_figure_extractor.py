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


def _is_panel_label_line(raw: str, rect: pymupdf.Rect) -> bool:
    """True for real short figure panel labels like '(a)' or '(b) Graph of f'.

    Rejects long body-text list items such as '(b) Using the Product Rule a second time, we get'
    that sit in the adjacent prose column.
    """
    if not _PANEL_LABEL_RE.match(raw):
        return False
    if len(raw) > 36 or rect.width > 130.0:
        return False
    return True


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
    if not (red > 0.7 and green < 0.45 and blue < 0.45):
        return False
    ops = [op[0] for op in (item.get("items") or [])]
    if "c" in ops or "qu" in ops:
        return False
    if "re" in ops:
        return True
    return len(ops) >= 4 and all(op == "l" for op in ops)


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
            r = pymupdf.Rect(line["bbox"])
            if not _is_panel_label_line(raw, r):
                continue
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


def _sibling_figure_right_edge(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
) -> float | None:
    """Left boundary when another FIGURE sits to the left (column divider).

    Symmetric with ``_sibling_figure_left_edge``: divider is this caption's
    ``x0 - 10``, not the left caption's narrow title box (which is too far left
    and would pull the right-hand clip into the left figure).
    """
    limit = None
    for fid, other in find_figure_captions_on_page(page).items():
        if other == caption:
            continue
        if abs(other.y0 - caption.y0) > 80 and other.y0 < caption.y0 - 20:
            if other.y0 < caption.y0 - 120:
                continue
        if other.x0 >= caption.x0 - 40:
            continue
        if other.y1 < caption.y0 - 200:
            continue
        if other.y0 > caption.y1 + 40:
            continue
        edge = caption.x0 - 10
        limit = edge if limit is None else max(limit, edge)
    return limit


def _figure_x_window(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
) -> tuple[float, float]:
    """Horizontal window for this figure when side-by-side captions share a band."""
    x_min = page.rect.x0
    x_max = page.rect.x1
    left_sib = _sibling_figure_right_edge(page, caption)
    right_sib = _sibling_figure_left_edge(page, caption)
    if left_sib is not None:
        x_min = max(x_min, left_sib)
    if right_sib is not None:
        x_max = min(x_max, right_sib)
    return x_min, x_max


def _rect_has_curves(page: pymupdf.Page, rect: pymupdf.Rect) -> bool:
    """True if rect contains curved graph paths or diagonal segments (i.e. a plot, not a table)."""
    for item in page.get_drawings() or []:
        r = item.get("rect")
        if not r:
            continue
        rr = pymupdf.Rect(r)
        if not rr.intersects(rect):
            continue
        for op in item.get("items") or []:
            if op[0] in ("c", "qu"):
                return True
            if op[0] == "l":
                p1, p2 = op[1], op[2]
                dx, dy = abs(p1.x - p2.x), abs(p1.y - p2.y)
                if dx > 4 and dy > 4:
                    return True
    return False


def _rect_has_tabular_rows(page: pymupdf.Page, rect: pymupdf.Rect, min_rows: int = 3) -> bool:
    """True if rect contains >= min_rows horizontally multi-column text rows."""
    words = page.get_text("words", clip=rect) or []
    if len(words) < min_rows * 2:
        return False
    words_sorted = sorted(words, key=lambda w: (w[1], w[0]))
    rows: list[list[tuple]] = [[words_sorted[0]]]
    for w in words_sorted[1:]:
        if abs(w[1] - rows[-1][0][1]) <= 4.0:
            rows[-1].append(w)
        else:
            rows.append([w])
    multi_col_rows = 0
    for row in rows:
        row.sort(key=lambda w: w[0])
        if len(row) >= 2 and (row[-1][0] - row[0][2]) >= 6.0:
            multi_col_rows += 1
    return multi_col_rows >= min_rows


def _detect_margin_tables(page: pymupdf.Page) -> list[pymupdf.Rect]:
    """Detect both PyMuPDF grid tables and Stewart-style vertical-border margin tables."""
    tables: list[pymupdf.Rect] = []
    try:
        tabs = page.find_tables()
        if tabs and tabs.tables:
            for t in tabs.tables:
                tables.append(pymupdf.Rect(t.bbox))
    except Exception:
        pass

    # Group vertical rule segments (width <= 1.5, height >= 8) by x coordinate
    by_x: dict[float, list[pymupdf.Rect]] = {}
    for item in page.get_drawings() or []:
        r = item.get("rect")
        if not r or _is_callout_frame(item):
            continue
        rr = pymupdf.Rect(r)
        if rr.width <= 1.5 and rr.height >= 8:
            by_x.setdefault(round(rr.x0, 1), []).append(rr)

    cols: list[tuple[float, float, float]] = []
    for x_val, segs in sorted(by_x.items()):
        y0 = min(s.y0 for s in segs)
        y1 = max(s.y1 for s in segs)
        if y1 - y0 >= 24:
            cols.append((x_val, y0, y1))

    # Pair vertical borders into table regions only when they enclose tabular rows and NO curves
    used_cols: set[int] = set()
    for i in range(len(cols)):
        if i in used_cols:
            continue
        x0, y0_a, y1_a = cols[i]
        best_j = None
        for j in range(i + 1, len(cols)):
            x1, y0_b, y1_b = cols[j]
            if x1 - x0 > 240:
                break
            if x1 - x0 < 20:
                continue
            ov_top = max(y0_a, y0_b)
            ov_bot = min(y1_a, y1_b)
            if ov_bot - ov_top >= 24:
                best_j = j
        if best_j is not None:
            x1, y0_b, y1_b = cols[best_j]
            t_rect = pymupdf.Rect(x0 - 2, min(y0_a, y0_b) - 18, x1 + 2, max(y1_a, y1_b) + 4)
            if _rect_has_curves(page, t_rect) or not _rect_has_tabular_rows(page, t_rect):
                continue
            for k in range(i, best_j + 1):
                if min(cols[k][2], t_rect.y1) - max(cols[k][1], t_rect.y0) >= 20:
                    used_cols.add(k)
            if not any(t.intersects(t_rect) for t in tables):
                tables.append(t_rect)
    return tables


def _build_page_obstacles(page: pymupdf.Page) -> dict[str, list[pymupdf.Rect]]:
    """Build a 2D map of non-figure obstacles: tables, callouts, captions+subtitles, prose."""
    tables = _detect_margin_tables(page)
    callouts: list[pymupdf.Rect] = []
    for item in page.get_drawings() or []:
        if _is_callout_frame(item) and item.get("rect"):
            callouts.append(pymupdf.Rect(item["rect"]))

    fig_caps = list(find_figure_captions_on_page(page).values())
    captions: list[pymupdf.Rect] = [pymupdf.Rect(c) for c in fig_caps]
    prose: list[pymupdf.Rect] = []
    page_w = page.rect.width

    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        block_lines = block.get("lines") or []
        block_has_long_prose = False
        parsed_lines: list[tuple[pymupdf.Rect, str, str]] = []
        for line in block_lines:
            spans = line.get("spans") or []
            if not spans:
                continue
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            fonts = " ".join(s.get("font", "") for s in spans)
            lr = pymupdf.Rect(line["bbox"])
            parsed_lines.append((lr, raw, fonts))
            is_real_fig_cap = any(
                abs(lr.x0 - fc.x0) <= 2.0 and abs(lr.y0 - fc.y0) <= 2.0 for fc in fig_caps
            )
            if (
                not is_real_fig_cap
                and not _is_panel_label_line(raw, lr)
                and (len(raw) >= 48 or lr.width >= 165)
            ):
                block_has_long_prose = True

        for lr, raw, fonts in parsed_lines:
            if not raw:
                continue
            # Skip text inside tables or red callout boxes (already covered by those obstacles)
            if any(lr.intersects(t) for t in tables) or any(lr.intersects(c) for c in callouts):
                continue
            is_real_fig_cap = any(
                abs(lr.x0 - fc.x0) <= 2.0 and abs(lr.y0 - fc.y0) <= 2.0 for fc in fig_caps
            )
            if is_real_fig_cap:
                continue
            if _is_panel_label_line(raw, lr):
                continue
            # Subtitle line immediately below a FIGURE N caption (skip single-letter axis labels like 'y')
            is_subtitle = (
                len(raw) >= 3
                and lr.width >= 12
                and any(
                    lr.y0 >= fc.y1 - 2
                    and lr.y0 <= fc.y1 + 18
                    and lr.x0 >= fc.x0 - 12
                    and lr.x0 <= fc.x1 + 140
                    and len(raw) <= 68
                    for fc in fig_caps
                )
            )
            if is_subtitle:
                captions.append(lr)
                continue
            # Prose detection: long lines, wide lines, or trailing wrapped lines in a prose block
            is_prose = (
                len(raw) >= 48
                or lr.width >= 165
                or (block_has_long_prose and len(raw) >= 4 and lr.width >= 18 and not re.search(r"Myriad", fonts, re.I))
                or (len(raw) >= 28 and lr.width >= 100 and lr.x0 < page_w * 0.65 and not re.search(r"Myriad", fonts, re.I))
            )
            if is_prose:
                prose.append(lr)

    return {
        "tables": tables,
        "callouts": callouts,
        "captions": captions,
        "prose": prose,
    }


def _collect_panel_labels(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]:
    """Collect valid short (a)-(d) panel sub-caption lines on the page."""
    labels: list[tuple[pymupdf.Rect, str]] = []
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            if not spans:
                continue
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            if not raw:
                continue
            lr = pymupdf.Rect(line["bbox"])
            if _is_panel_label_line(raw, lr):
                labels.append((lr, raw))
    return labels


def _drawing_subpath_rects(item: dict, page_rect: pymupdf.Rect) -> list[pymupdf.Rect]:
    """Split a PDF drawing into individual subpath rects so merged axes across sibling figures separate."""
    r = item.get("rect")
    if not r:
        return []
    rr = pymupdf.Rect(r)
    ops = item.get("items") or []
    # Only split wide multi-op drawings that may combine disconnected axes/shapes across sibling figures
    if len(ops) < 2 or rr.width <= 120.0:
        return [rr]

    op_rects: list[pymupdf.Rect] = []
    for op in ops:
        kind = op[0]
        if kind == "l":
            p1, p2 = op[1], op[2]
            op_rects.append(pymupdf.Rect(min(p1.x, p2.x), min(p1.y, p2.y), max(p1.x, p2.x), max(p1.y, p2.y)))
        elif kind == "re":
            op_rects.append(pymupdf.Rect(op[1]))
        elif kind == "c":
            pts = op[1:5]
            xs = [p.x for p in pts]
            ys = [p.y for p in pts]
            op_rects.append(pymupdf.Rect(min(xs), min(ys), max(xs), max(ys)))
        elif kind == "qu":
            op_rects.append(pymupdf.Rect(op[1].rect))
    if not op_rects:
        return [rr]

    # Merge contiguous ops (within 3pt) back into connected subpaths
    n = len(op_rects)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(n):
        a = op_rects[i]
        for j in range(i + 1, n):
            b = op_rects[j]
            if a.x0 - 3.0 <= b.x1 and b.x0 - 3.0 <= a.x1 and a.y0 - 3.0 <= b.y1 and b.y0 - 3.0 <= a.y1:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[rj] = ri

    groups: dict[int, pymupdf.Rect] = {}
    for i, op_r in enumerate(op_rects):
        root = find(i)
        if root not in groups:
            groups[root] = pymupdf.Rect(op_r)
        else:
            groups[root] |= op_r
    return list(groups.values())


def _clamp_rect_to_page(r: pymupdf.Rect, page_rect: pymupdf.Rect) -> pymupdf.Rect | None:
    """Clamp rect to page bounds and give zero-thickness axis lines minimal thickness so PyMuPDF |= keeps them."""
    x0 = max(page_rect.x0, r.x0)
    y0 = max(page_rect.y0, r.y0)
    x1 = min(page_rect.x1, r.x1)
    y1 = min(page_rect.y1, r.y1)
    if x1 < x0 or y1 < y0:
        return None
    if max(x1 - x0, y1 - y0) < 1.0:
        return None
    if x1 - x0 < 0.5:
        x0 = max(page_rect.x0, x0 - 0.25)
        x1 = min(page_rect.x1, x0 + 0.5)
    if y1 - y0 < 0.5:
        y0 = max(page_rect.y0, y0 - 0.25)
        y1 = min(page_rect.y1, y0 + 0.5)
    return pymupdf.Rect(x0, y0, x1, y1)


def _collect_artwork_primitives(
    page: pymupdf.Page,
    obstacles: dict[str, list[pymupdf.Rect]],
) -> list[pymupdf.Rect]:
    """Extract non-obstacle vector drawings and non-background embedded rasters."""
    page_w = page.rect.width
    page_h = page.rect.height
    tables = obstacles.get("tables", [])
    callouts = obstacles.get("callouts", [])
    prims: list[pymupdf.Rect] = []

    for item in page.get_drawings() or []:
        if _is_callout_frame(item):
            continue
        for sub in _drawing_subpath_rects(item, page.rect):
            rr = _clamp_rect_to_page(sub, page.rect)
            if rr is None:
                continue
            # Skip full-width horizontal divider rules
            if rr.height <= 1.5 and rr.width > page_w * 0.55:
                continue
            is_long_axis = max(rr.width, rr.height) >= 24.0 and min(rr.width, rr.height) <= 2.5
            if not is_long_axis and (rr.width * rr.height < 120.0 or (rr.width < 14.0 and rr.height < 14.0)):
                continue
            probe_r = pymupdf.Rect(rr.x0 - 0.5, rr.y0 - 0.5, rr.x1 + 0.5, rr.y1 + 0.5)
            if any(probe_r.intersects(t) for t in tables) or any(probe_r.intersects(c) for c in callouts):
                continue
            prims.append(rr)

    for im in page.get_image_info(xrefs=True) or []:
        bbox = im.get("bbox")
        if not bbox:
            continue
        rr = _clamp_rect_to_page(pymupdf.Rect(bbox), page.rect)
        if rr is None or rr.width < 6.0 or rr.height < 6.0:
            continue
        # Skip full-page background scans/watermarks
        if rr.width > page_w * 0.92 and rr.height > page_h * 0.92:
            continue
        if any(rr.intersects(t) for t in tables) or any(rr.intersects(c) for c in callouts):
            continue
        prims.append(rr)

    return prims


def _bridge_blocked_by_obstacles(
    a: pymupdf.Rect,
    b: pymupdf.Rect,
    blockers: list[pymupdf.Rect],
) -> bool:
    """True if an obstacle sits strictly between rects a and b (blocking 2D merge)."""
    # Compute the gap strip between a and b along whichever axis separates them
    if a.x1 < b.x0:
        gap_rect = pymupdf.Rect(a.x1, min(a.y0, b.y0), b.x0, max(a.y1, b.y1))
    elif b.x1 < a.x0:
        gap_rect = pymupdf.Rect(b.x1, min(a.y0, b.y0), a.x0, max(a.y1, b.y1))
    elif a.y1 < b.y0:
        gap_rect = pymupdf.Rect(min(a.x0, b.x0), a.y1, max(a.x1, b.x1), b.y0)
    elif b.y1 < a.y0:
        gap_rect = pymupdf.Rect(min(a.x0, b.x0), b.y1, max(a.x1, b.x1), a.y0)
    else:
        return False

    if gap_rect.is_empty:
        return False
    return any(gap_rect.intersects(obs) for obs in blockers)


def _cluster_rects_2d(
    rects: list[pymupdf.Rect],
    obstacles: dict[str, list[pymupdf.Rect]],
    gap_x: float = 10.0,
    gap_y: float = 10.0,
) -> list[pymupdf.Rect]:
    """Group 2D-adjacent artwork primitives into independent clusters with obstacle barriers."""
    n = len(rects)
    if n == 0:
        return []

    blockers = (
        obstacles.get("prose", [])
        + obstacles.get("captions", [])
        + obstacles.get("tables", [])
        + obstacles.get("callouts", [])
    )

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

    for i in range(n):
        a = rects[i]
        for j in range(i + 1, n):
            b = rects[j]
            if (
                a.x0 - gap_x <= b.x1
                and b.x0 - gap_x <= a.x1
                and a.y0 - gap_y <= b.y1
                and b.y0 - gap_y <= a.y1
            ):
                if not _bridge_blocked_by_obstacles(a, b, blockers):
                    union(i, j)

    groups: dict[int, pymupdf.Rect] = {}
    for i, r in enumerate(rects):
        root = find(i)
        if root not in groups:
            groups[root] = pymupdf.Rect(r)
        else:
            groups[root] |= r

    clusters = [u for u in groups.values() if u.width >= 24.0 and u.height >= 18.0]
    clusters.sort(key=lambda r: (r.y0, r.x0))
    return clusters


def _corridor_blocked(
    corridor: pymupdf.Rect,
    blockers: list[pymupdf.Rect],
    ignore_rects: list[pymupdf.Rect] | None = None,
) -> bool:
    """True if any blocker intersects corridor (skipping ignored rects)."""
    if corridor.is_empty or corridor.width <= 0.5 or corridor.height <= 0.5:
        return False
    ignore = ignore_rects or []
    for obs in blockers:
        if any(obs == ig or (obs & ig).get_area() > 0.8 * max(obs.get_area(), 1e-6) for ig in ignore):
            continue
        if corridor.intersects(obs):
            return True
    return False


def _assign_clusters_to_captions(
    page: pymupdf.Page,
    captions: dict[str, pymupdf.Rect],
    clusters: list[pymupdf.Rect],
    obstacles: dict[str, list[pymupdf.Rect]],
    panel_labels: list[tuple[pymupdf.Rect, str]],
) -> dict[str, tuple[pymupdf.Rect, str]]:
    """Assign 2D artwork clusters to FIGURE captions in 3 global phases.

    Phase 1: Upward ray probe for all captions (priority 1).
    Phase 2: Rightward ray probe for unclaimed left-margin captions (priority 2).
    Phase 3: Multi-panel horizontal & vertical chaining over remaining unclaimed clusters.
    """
    if not captions or not clusters:
        return {}

    page_w = page.rect.width
    static_blockers = (
        obstacles.get("prose", [])
        + obstacles.get("tables", [])
        + obstacles.get("callouts", [])
    )
    all_cap_rects = obstacles.get("captions", []) or list(captions.values())

    assigned_rect: dict[str, pymupdf.Rect] = {}
    assigned_mode: dict[str, str] = {}
    claimed: set[int] = set()

    # Phase 1: Upward ray probe across all captions, ranked globally by vertical proximity
    up_candidates: list[tuple[float, float, str, int]] = []
    for fid, cap in captions.items():
        cap_cx = (cap.x0 + cap.x1) * 0.5
        blockers = static_blockers + [c for c in all_cap_rects if c != cap]
        for idx, cl in enumerate(clusters):
            if cl.y1 > cap.y0 + 6.0:
                continue
            dist_y = max(0.0, cap.y0 - cl.y1)
            if dist_y > 140.0:
                continue
            if cl.x0 > cap.x1 + 4.0 or cl.x1 < cap.x0 - 4.0:
                continue
            ov_x0 = max(cap.x0, cl.x0)
            ov_x1 = min(cap.x1, cl.x1)
            if ov_x1 > ov_x0:
                corridor = pymupdf.Rect(ov_x0, cl.y1, ov_x1, cap.y0)
            else:
                corridor = pymupdf.Rect(min(cap.x1, cl.x1), cl.y1, max(cap.x0, cl.x0), cap.y0)
            if _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                continue
            cl_cx = (cl.x0 + cl.x1) * 0.5
            up_candidates.append((dist_y, abs(cl_cx - cap_cx), fid, idx))

    up_candidates.sort(key=lambda t: (t[0], t[1]))
    for _, _, fid, idx in up_candidates:
        if fid in assigned_rect or idx in claimed:
            continue
        assigned_rect[fid] = pymupdf.Rect(clusters[idx])
        assigned_mode[fid] = "up"
        claimed.add(idx)

    # Phase 2: Rightward ray probe for unclaimed left-margin captions
    right_candidates: list[tuple[float, float, str, int]] = []
    for fid, cap in captions.items():
        if fid in assigned_rect:
            continue
        if cap.x0 >= page_w * 0.42:
            continue
        blockers = static_blockers + [c for c in all_cap_rects if c != cap]
        for idx, cl in enumerate(clusters):
            if idx in claimed:
                continue
            if cl.x0 < cap.x1 - 8.0 or cl.x0 - cap.x1 > 95.0:
                continue
            if cl.y1 < cap.y0 - 30.0 or cl.y0 > cap.y1 + 20.0:
                continue
            band_y0 = max(cap.y0 - 10.0, cl.y0)
            band_y1 = min(cap.y1 + 10.0, cl.y1)
            if band_y1 <= band_y0:
                band_y0, band_y1 = min(cap.y0, cl.y0), max(cap.y1, cl.y1)
            corridor = pymupdf.Rect(cap.x1, band_y0, cl.x0, band_y1)
            if _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                continue
            dist_x = max(0.0, cl.x0 - cap.x1)
            dist_y = abs(cl.y1 - cap.y1)
            right_candidates.append((dist_x, dist_y, fid, idx))

    right_candidates.sort(key=lambda t: (t[0], t[1]))
    for _, _, fid, idx in right_candidates:
        if fid in assigned_rect or idx in claimed:
            continue
        assigned_rect[fid] = pymupdf.Rect(clusters[idx])
        assigned_mode[fid] = "right"
        claimed.add(idx)

    # Phase 3: Multi-panel chaining (horizontal, upward, and guarded downward for "right")
    changed = True
    while changed:
        changed = False
        for fid in list(assigned_rect.keys()):
            cap = captions[fid]
            mode = assigned_mode[fid]
            u = assigned_rect[fid]
            blockers = static_blockers + [c for c in all_cap_rects if c != cap]

            best_idx: int | None = None
            best_dist = 1e9
            for idx, cl in enumerate(clusters):
                if idx in claimed:
                    continue

                # Horizontal sibling panel
                ov_y = min(u.y1, cl.y1) - max(u.y0, cl.y0)
                min_h = min(u.height, cl.height)
                if min_h > 0 and ov_y >= 0.50 * min_h:
                    if cl.x0 >= u.x1 - 4.0 and cl.x0 - u.x1 <= 48.0:
                        corridor = pymupdf.Rect(u.x1, max(u.y0, cl.y0), cl.x0, min(u.y1, cl.y1))
                        if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                            d = max(0.0, cl.x0 - u.x1)
                            if d < best_dist:
                                best_dist, best_idx = d, idx
                            continue
                    if u.x0 >= cl.x1 - 4.0 and u.x0 - cl.x1 <= 48.0:
                        corridor = pymupdf.Rect(cl.x1, max(u.y0, cl.y0), u.x0, min(u.y1, cl.y1))
                        if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                            d = max(0.0, u.x0 - cl.x1)
                            if d < best_dist:
                                best_dist, best_idx = d, idx
                            continue

                # Upward stacked panel
                ov_x = min(u.x1, cl.x1) - max(u.x0, cl.x0)
                min_w = min(u.width, cl.width)
                if min_w > 0 and ov_x >= 0.30 * min_w:
                    if cl.y1 <= u.y0 + 4.0 and u.y0 - cl.y1 <= 55.0:
                        corridor = pymupdf.Rect(max(u.x0, cl.x0), cl.y1, min(u.x1, cl.x1), u.y0)
                        if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                            d = max(0.0, u.y0 - cl.y1)
                            if d < best_dist:
                                best_dist, best_idx = d, idx
                            continue
                    # Guarded downward panel for 2x2 grids attached to a right-probed margin caption
                    if mode == "right" and cl.y0 >= u.y1 - 4.0 and cl.y0 - u.y1 <= 45.0:
                        has_panel_tag = any(
                            cl.y0 - 20.0 <= lr.y0 <= cl.y1 + 28.0
                            and lr.x1 >= cl.x0 - 16.0
                            and lr.x0 <= cl.x1 + 16.0
                            for lr, _ in panel_labels
                        )
                        if has_panel_tag:
                            corridor = pymupdf.Rect(max(u.x0, cl.x0), u.y1, min(u.x1, cl.x1), cl.y0)
                            if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                                d = max(0.0, cl.y0 - u.y1)
                                if d < best_dist:
                                    best_dist, best_idx = d, idx
                                continue

            if best_idx is not None:
                assigned_rect[fid] |= clusters[best_idx]
                claimed.add(best_idx)
                changed = True

    return {fid: (assigned_rect[fid], assigned_mode[fid]) for fid in assigned_rect}


def _clamp_to_obstacles(
    clip: pymupdf.Rect,
    art_draw: pymupdf.Rect,
    caption: pymupdf.Rect,
    obstacles: dict[str, list[pymupdf.Rect]],
) -> pymupdf.Rect:
    """Strictly clamp clip edges so it never overlaps prose, captions, tables, or callouts."""
    u = pymupdf.Rect(clip)
    all_obs = (
        obstacles["tables"]
        + obstacles["callouts"]
        + obstacles["captions"]
        + obstacles["prose"]
    )
    for obs in all_obs:
        if not u.intersects(obs):
            continue
        h_ov = obs.x1 > art_draw.x0 - 2 and obs.x0 < art_draw.x1 + 2
        v_ov = obs.y1 > art_draw.y0 - 2 and obs.y0 < art_draw.y1 + 2
        # Anchor on art_draw so side prose trims X (not Y) and top/bottom prose trims Y (not X)
        if h_ov and obs.y1 <= art_draw.y0 + 4:
            u.y0 = max(u.y0, obs.y1 + 2)
        elif h_ov and obs.y0 >= art_draw.y1 - 4:
            u.y1 = min(u.y1, obs.y0 - 2)
        elif v_ov and obs.x1 <= art_draw.x0 + 4:
            u.x0 = max(u.x0, obs.x1 + 2)
        elif v_ov and obs.x0 >= art_draw.x1 - 4:
            u.x1 = min(u.x1, obs.x0 - 2)
        elif obs.x0 >= art_draw.x1 - 4:
            u.x1 = min(u.x1, obs.x0 - 2)
        elif obs.x1 <= art_draw.x0 + 4:
            u.x0 = max(u.x0, obs.x1 + 2)
        elif obs.y1 <= art_draw.y0 + 4:
            u.y0 = max(u.y0, obs.y1 + 2)
        elif obs.y0 >= caption.y0 - 4:
            u.y1 = min(u.y1, obs.y0 - 2)
    return u


def _left_table_border_x(page: pymupdf.Page, art: pymupdf.Rect) -> float | None:
    """Detect a vertical table border line just left of the artwork so labels don't cross into a table."""
    by_x: dict[float, list[pymupdf.Rect]] = {}
    for item in page.get_drawings() or []:
        r = item.get("rect")
        if not r:
            continue
        rr = pymupdf.Rect(r)
        if rr.width <= 1.5 and rr.height >= 8:
            if art.x0 - 95 <= rr.x0 <= art.x0 - 4:
                if rr.y1 >= art.y0 - 20 and rr.y0 <= art.y1 + 20:
                    by_x.setdefault(round(rr.x0, 1), []).append(rr)
    best_x: float | None = None
    for x_val, segs in by_x.items():
        span = max(s.y1 for s in segs) - min(s.y0 for s in segs)
        if span >= 24:
            best_x = x_val if best_x is None else max(best_x, x_val)
    return best_x


def _expand_for_labels(
    page: pymupdf.Page,
    art: pymupdf.Rect,
    caption: pymupdf.Rect,
    prose_obstacles: list[pymupdf.Rect] | None = None,
    x_bounds: tuple[float, float] | None = None,
) -> pymupdf.Rect:
    """Grow the artwork rect to include nearby labels (Ox/Oy, P, axis titles).

    Prefer keeping axis labels and caption-adjacent figure text; allow a wider
    halo than a tight ink bbox so letters are not clipped later. Long axis
    titles (e.g. "Years since 1900") under/ beside the plot are kept when they
    sit close to the artwork box.

    Do **not** absorb body/prose lines sitting above the artwork (short wrap
    lines like "increasing function." previously expanded the clip upward).
    Upward growth is limited to Oy-side ticks / short axis-end labels / panels.
    """
    u = pymupdf.Rect(art)
    left_border = _left_table_border_x(page, art)
    min_x_left = (left_border + 4) if left_border is not None else -1e9
    y0 = art.y0 - 28
    # When artwork sits above the caption (not a left-margin side caption), never reach at/below caption.y0
    # (otherwise the FIGURE N subtitle below the caption is absorbed as an Ox label).
    art_above_caption = art.y1 <= caption.y0 + 8 and caption.x1 >= art.x0 - 4
    if art_above_caption:
        y1 = min(caption.y0 - 2, art.y1 + 56)
        ox_y_hi = min(art.y1 + 52, caption.y0 - 2)
    else:
        y1 = max(caption.y0 - 1, art.y1 + 56)
        ox_y_hi = art.y1 + 40
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            if _CAPTION_START_RE.match(raw):
                continue
            line_r = pymupdf.Rect(line["bbox"])
            if prose_obstacles and any(line_r.intersects(pr) for pr in prose_obstacles):
                continue
            if x_bounds is not None and (line_r.x1 < x_bounds[0] or line_r.x0 > x_bounds[1]):
                continue
            is_panel = _is_panel_label_line(raw, line_r)
            # Skip long body lines in the text column (keep panel subcaptions).
            if not is_panel and len(raw) > 56 and line["bbox"][0] > page.rect.width * 0.28:
                continue
            if line_r.x0 < min_x_left:
                continue
            if line_r.y1 < y0 or line_r.y0 > y1:
                continue
            # Axis title line under Ox (often wider than 110pt) — keep whole line
            # when it hugs the artwork bottom or left of Oy.
            # Cap under_ox above caption.y0 when artwork is above the caption.
            under_ox = line_r.y0 >= art.y1 - 8 and line_r.y0 <= ox_y_hi
            left_of_oy = line_r.x1 <= art.x0 + 8 and line_r.x0 >= art.x0 - 90
            # Body/prose above the plot: skip (unless panel, left_of_oy, or an in-figure annotation/axis label sitting inside art's X span).
            above_art = line_r.y1 <= art.y0 + 2 and line_r.y0 < art.y0 - 2
            if above_art and not is_panel and not left_of_oy:
                in_art_x = line_r.x0 >= art.x0 - 8 and line_r.x1 <= art.x1 + 8
                is_short_annotation = in_art_x and len(raw) <= 28 and line_r.y0 >= art.y0 - 16
                if not is_short_annotation and not (line_r.x1 <= art.x0 + 30 and len(raw) <= 4):
                    continue
            # Whole panel subcaption line (may be wider than a glyph span).
            if is_panel and line_r.x0 <= art.x1 + 24 and line_r.x1 >= art.x0 - 24:
                u |= line_r
                continue
            near_art = (
                line_r.x0 <= art.x1 + 56
                and line_r.x1 >= art.x0 - 56
                and line_r.y0 <= ox_y_hi
                and line_r.y1 >= art.y0 - 36
            )
            if (under_ox or left_of_oy) and near_art and len(raw) <= 48:
                u |= line_r
                continue
            for span in spans:
                r = pymupdf.Rect(span["bbox"])
                if r.x0 < min_x_left:
                    continue
                # Tick / short labels; allow slightly taller scientific notation.
                if r.height > 28:
                    continue
                # Long single spans OK only when glued to the plot (axis titles).
                if r.width > 110 and not (under_ox or left_of_oy):
                    continue
                # Axis label "y" / "0" sit just left of Oy; keep that side wider.
                if r.x0 > art.x1 + 56 or r.x1 < art.x0 - 72:
                    continue
                if r.y0 > ox_y_hi:
                    continue
                # Above artwork: only Oy-tip / left-of-Oy ticks or short in-figure annotations.
                if r.y1 < art.y0 - 2:
                    in_art_x = r.x0 >= art.x0 - 8 and r.x1 <= art.x1 + 8
                    if not left_of_oy and not (
                        in_art_x and r.y0 >= art.y0 - 16 and len(span.get("text", "")) <= 28
                    ) and not (
                        r.x1 <= art.x0 + 30 and r.width <= 24 and len(span.get("text", "")) <= 4
                    ):
                        continue
                    if r.y1 < art.y0 - 36:
                        continue
                elif r.y1 < art.y0 - 36:
                    continue
                u |= r
    return u


def _body_text_below_y0(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    x0: float,
    x1: float,
) -> float:
    """Y0 of the first long body line below the caption in the figure column."""
    limit = page.rect.y1
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            r = pymupdf.Rect(line["bbox"])
            if r.y0 < caption.y1 - 2:
                continue
            if r.x1 < x0 + 8 or r.x0 > x1 - 8:
                continue
            raw = _normalize_caption_text(
                "".join(s.get("text", "") for s in line.get("spans") or [])
            )
            if _CAPTION_START_RE.match(raw) or _is_panel_label_line(raw, r):
                continue
            # Long prose / sentence starts — stop the figure clip above them.
            if r.width < 80 and len(raw) < 28:
                continue
            limit = min(limit, r.y0 - 2)
    return limit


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
            if _is_panel_label_line(raw, r):
                continue
            if r.x0 > clip.x0 + 40:
                # Tight gap: margin plots often sit ~4–8pt left of body text while
                # axis titles (e.g. "Years since 1900") reach almost to that gutter.
                limit = min(limit, r.x0 - 3)
    sibling = _sibling_figure_left_edge(page, caption)
    if sibling is not None:
        limit = min(limit, sibling)
    if limit < clip.x0 + 36:
        return clip
    return pymupdf.Rect(clip.x0, clip.y0, limit, clip.y1)


_PAGE_CLIPS_CACHE: dict[tuple[str, int, int], dict[str, tuple[pymupdf.Rect, str]]] = {}


def _evict_doc_cache(doc: pymupdf.Document) -> None:
    """Remove all cached page clips associated with doc so closed-doc ids never go stale."""
    doc_id = id(doc)
    for key in [k for k in _PAGE_CLIPS_CACHE if k[1] == doc_id]:
        _PAGE_CLIPS_CACHE.pop(key, None)


def _finalize_clip_from_art(
    page: pymupdf.Page,
    art_rect: pymupdf.Rect,
    caption: pymupdf.Rect,
    mode: str,
    obstacles: dict[str, list[pymupdf.Rect]],
    panel_labels: list[tuple[pymupdf.Rect, str]],
    sibling_arts: list[pymupdf.Rect] | None = None,
) -> pymupdf.Rect | None:
    """Expand assigned 2D artwork cluster for axis/panel labels, pad, and clamp against obstacles."""
    # Compute midpoint dividers against side-by-side sibling figures so labels never bleed across
    sib_x_min = page.rect.x0
    sib_x_max = page.rect.x1
    for other in sibling_arts or []:
        ov_y = min(art_rect.y1, other.y1) - max(art_rect.y0, other.y0)
        if ov_y <= 0:
            continue
        if other.x1 <= art_rect.x0 + 2.0:
            sib_x_min = max(sib_x_min, (other.x1 + art_rect.x0) * 0.5)
        elif other.x0 >= art_rect.x1 - 2.0:
            sib_x_max = min(sib_x_max, (art_rect.x1 + other.x0) * 0.5)

    u = _expand_for_labels(
        page,
        art_rect,
        caption,
        prose_obstacles=obstacles.get("prose", []),
        x_bounds=(sib_x_min, sib_x_max),
    )

    # Explicitly include (a)-(d) panel sub-captions sitting below or within the figure span
    prose_and_caps = obstacles.get("prose", []) + obstacles.get("captions", [])
    for lr, _ in panel_labels:
        if lr.x1 < max(sib_x_min, art_rect.x0 - 20.0) or lr.x0 > min(sib_x_max, art_rect.x1 + 20.0):
            continue
        if lr.y0 < art_rect.y0 - 16.0 or lr.y0 > art_rect.y1 + 28.0:
            continue
        if lr.y0 > art_rect.y1:
            corridor = pymupdf.Rect(lr.x0, art_rect.y1, lr.x1, lr.y0)
            if _corridor_blocked(corridor, prose_and_caps):
                continue
        u |= lr

    left = max(page.rect.x0, sib_x_min, u.x0 - 20.0)
    top = max(page.rect.y0, u.y0 - 14.0)
    right = min(page.rect.x1, sib_x_max, u.x1 + 20.0)
    bottom = min(page.rect.y1, u.y1 + 12.0)

    if mode == "up" and caption.x1 >= art_rect.x0 - 4.0:
        bottom = min(bottom, caption.y0 - 2.0)
    elif mode == "right" and caption.x1 < art_rect.x0 + 4.0:
        left = max(left, caption.x1 + 3.0)
    elif mode == "unlabeled":
        sib_y_min = page.rect.y0
        sib_y_max = page.rect.y1
        for other in sibling_arts or []:
            ov_x = min(art_rect.x1, other.x1) - max(art_rect.x0, other.x0)
            if ov_x <= 0:
                continue
            if other.y1 <= art_rect.y0 + 2.0:
                sib_y_min = max(sib_y_min, (other.y1 + art_rect.y0) * 0.5)
            elif other.y0 >= art_rect.y1 - 2.0:
                sib_y_max = min(sib_y_max, (art_rect.y1 + other.y0) * 0.5)
        top = max(top, sib_y_min)
        bottom = min(bottom, sib_y_max)

    clip = pymupdf.Rect(left, top, right, bottom)
    clip = _clamp_to_obstacles(clip, art_rect, caption, obstacles)
    clip &= page.rect
    if clip.width < 32.0 or clip.height < 24.0:
        return None
    return clip


def _compute_page_figure_clips(
    page: pymupdf.Page,
) -> dict[str, tuple[pymupdf.Rect, str]]:
    """Compute and cache 2D ray-probed (clip_rect, probe_mode) for all FIGURE captions on page."""
    doc_name = getattr(page.parent, "name", "") or ""
    cache_key = (doc_name, id(page.parent), page.number)
    if cache_key in _PAGE_CLIPS_CACHE:
        return _PAGE_CLIPS_CACHE[cache_key]

    captions = find_figure_captions_on_page(page)
    if not captions:
        _PAGE_CLIPS_CACHE[cache_key] = {}
        return {}

    obstacles = _build_page_obstacles(page)
    prims = _collect_artwork_primitives(page, obstacles)
    clusters = _cluster_rects_2d(prims, obstacles)
    panel_labels = _collect_panel_labels(page)
    assigned = _assign_clusters_to_captions(page, captions, clusters, obstacles, panel_labels)

    results: dict[str, tuple[pymupdf.Rect, str]] = {}
    for fid, (art_rect, mode) in assigned.items():
        sibs = [other_art for other_fid, (other_art, _) in assigned.items() if other_fid != fid]
        clip = _finalize_clip_from_art(
            page, art_rect, captions[fid], mode, obstacles, panel_labels, sibling_arts=sibs
        )
        if clip is not None:
            results[fid] = (clip, mode)

    # Keep cache bounded
    if len(_PAGE_CLIPS_CACHE) > 256:
        _PAGE_CLIPS_CACHE.clear()
    _PAGE_CLIPS_CACHE[cache_key] = results
    return results


def _extract_unlabeled_vector_clips(
    page: pymupdf.Page,
    claimed_rects: list[pymupdf.Rect],
    obstacles: dict[str, list[pymupdf.Rect]] | None = None,
    panel_labels: list[tuple[pymupdf.Rect, str]] | None = None,
) -> list[pymupdf.Rect]:
    """Find 2D vector graph clusters on page not claimed by any FIGURE caption or raster."""
    obs = obstacles if obstacles is not None else _build_page_obstacles(page)
    panels = panel_labels if panel_labels is not None else _collect_panel_labels(page)
    prims = _collect_artwork_primitives(page, obs)
    clusters = _cluster_rects_2d(prims, obs)

    raster_rects = [
        pymupdf.Rect(im["bbox"])
        for im in (page.get_image_info(xrefs=True) or [])
        if im.get("bbox")
        and pymupdf.Rect(im["bbox"]).width < page.rect.width * 0.92
    ]

    unclaimed: list[pymupdf.Rect] = []
    for cl in clusters:
        if cl.width < 32.0 or cl.height < 24.0:
            continue
        if any(cl.intersects(cr) for cr in claimed_rects):
            continue
        if any(cl.intersects(rr) for rr in raster_rects):
            continue
        # Require at least one curve/diagonal or axis-like drawing inside the cluster
        if not _rect_has_curves(page, cl):
            has_axis = any(
                (max(pymupdf.Rect(d["rect"]).width, pymupdf.Rect(d["rect"]).height) >= 24.0)
                and pymupdf.Rect(d["rect"]).intersects(cl)
                for d in (page.get_drawings() or [])
                if d.get("rect") and not _is_callout_frame(d)
            )
            if not has_axis:
                continue
        unclaimed.append(cl)

    if not unclaimed:
        return []

    clips: list[pymupdf.Rect] = []
    all_peers = unclaimed + claimed_rects
    for cl in sorted(unclaimed, key=lambda r: (r.y0, r.x0)):
        sibs = [p for p in all_peers if p != cl]
        # Place synthetic caption far outside page so _expand_for_labels keeps under-Ox tick labels
        synth_cap = pymupdf.Rect(cl.x0, page.rect.y1 + 50.0, cl.x0, page.rect.y1 + 50.0)
        clip = _finalize_clip_from_art(
            page, cl, synth_cap, "unlabeled", obs, panels, sibling_arts=sibs
        )
        if clip is not None:
            clips.append(clip)

    return clips


def _union_drawing_bbox(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    y_pad_above: float = 280.0,
    y_below_caption: float = 4.0,
) -> pymupdf.Rect | None:
    """Compute figure clip bbox via 2D artwork clustering + 3-phase caption ray probe.

    Falls back to legacy 1D vertical clustering only if caption does not match any
    detected page FIGURE caption.
    """
    captions = find_figure_captions_on_page(page)
    matched_fid: str | None = None
    for fid, cap in captions.items():
        if (
            abs(cap.x0 - caption.x0) <= 2.0
            and abs(cap.y0 - caption.y0) <= 2.0
            and abs(cap.x1 - caption.x1) <= 2.0
            and abs(cap.y1 - caption.y1) <= 2.0
        ):
            matched_fid = fid
            break
    if matched_fid is not None:
        page_clips = _compute_page_figure_clips(page)
        if matched_fid in page_clips:
            return page_clips[matched_fid][0]

    # Legacy fallback when caption is synthetic or unmatched by 2D probe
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

    obstacles = _build_page_obstacles(page)
    x_min, x_max = _figure_x_window(page, caption)
    # Stop y_top below any wide prose paragraph sitting above the artwork
    # (when prose is at least 40pt above caption so it's not an inline label).
    for pr in obstacles["prose"]:
        if pr.y1 <= caption.y0 - 40 and pr.y1 > y_top:
            if pr.width >= 150 and pr.x1 > x_min + 10 and pr.x0 < x_max - 10:
                # Only treat as ceiling if there is already a drawing cluster below pr.y1
                has_art_below = any(
                    pymupdf.Rect(it["rect"]).y0 >= pr.y1 - 4
                    and pymupdf.Rect(it["rect"]).y1 <= y_bot
                    and pymupdf.Rect(it["rect"]).x1 >= x_min + 4
                    and pymupdf.Rect(it["rect"]).x0 <= x_max - 4
                    for it in (page.get_drawings() or [])
                    if it.get("rect") and not _is_callout_frame(it)
                    and (pymupdf.Rect(it["rect"]).width * pymupdf.Rect(it["rect"]).height >= 120 or max(pymupdf.Rect(it["rect"]).width, pymupdf.Rect(it["rect"]).height) >= 24)
                )
                if has_art_below:
                    y_top = max(y_top, pr.y1 + 2)
    bands: list[pymupdf.Rect] = []
    for item in page.get_drawings() or []:
        r = item.get("rect")
        if not r:
            continue
        if _is_callout_frame(item):
            continue
        rr = pymupdf.Rect(r)
        # Keep long thin axis/number-line rules; skip tiny bullets/ornaments and full-width divider rules
        if rr.height <= 1.5 and rr.width > page.rect.width * 0.55:
            continue
        is_long_axis = max(rr.width, rr.height) >= 24 and min(rr.width, rr.height) <= 2.5
        if not is_long_axis and (rr.width * rr.height < 120 or (rr.width < 14 and rr.height < 14)):
            continue
        # Exclude drawings belonging to tables or red callout boxes
        if any(rr.intersects(t) for t in obstacles["tables"]):
            continue
        if any(rr.intersects(c) for c in obstacles["callouts"]):
            continue
        if rr.y1 < y_top or rr.y0 > y_bot:
            continue
        # Keep drawings in this figure's horizontal window (side-by-side safe).
        if rr.x1 < x_min + 4 or rr.x0 > x_max - 4:
            continue
        # Margin captions without a sibling: allow full-width multi-panel artwork.
        if caption.x0 < page.rect.width * 0.35 and x_max >= page.rect.x1 - 1:
            if rr.x1 < page.rect.x0 + 8:
                continue
        elif caption.x0 >= page.rect.width * 0.35:
            if rr.x1 < caption.x0 - 140 or rr.x0 > caption.x0 + 420:
                continue
        bands.append(rr)

    if not bands:
        return None

    clusters = _cluster_rects(bands, gap=22.0)
    # Pick cluster whose bottom is closest above the caption; prefer x-alignment.
    def score(cluster: list[pymupdf.Rect]) -> tuple:
        bot = max(r.y1 for r in cluster)
        area = sum(r.width * r.height for r in cluster)
        cx = (min(r.x0 for r in cluster) + max(r.x1 for r in cluster)) / 2
        return (abs(bot - caption.y0), abs(cx - caption.x0), -area)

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

    art_draw = pymupdf.Rect(u)
    u = _expand_for_labels(page, u, caption)
    # Do not absorb the sibling figure's labels/artwork.
    u = pymupdf.Rect(max(u.x0, x_min), u.y0, min(u.x1, x_max), u.y1)
    # Modest PDF pad so labels survive; vector_bbox_crop adds white canvas
    # left padding only when the rendered clip is still too tight.
    # Extra right/bottom pad for axis titles like "Years since 1900".
    left_pad = 28
    # Top: pad from expanded labels, but never climb above drawing-art headroom
    # into body prose (short wrap lines previously pulled clip.y0 up).
    top = u.y0 - 16
    art_ceiling = art_draw.y0 - 20
    top = max(top, art_ceiling)
    if callout_bottom is not None:
        top = max(top, callout_bottom + 4)
    # Bottom: classic stop above caption, OR keep under-Ox labels that sit in
    # the same y-band as a left-margin FIGURE caption (to the right of it).
    classic_bottom = caption.y0 - 2
    label_bottom = u.y1 + 4
    right = min(x_max, u.x1 + 36)
    left = max(page.rect.x0, x_min, u.x0 - left_pad)
    if label_bottom <= classic_bottom:
        bottom = min(classic_bottom, u.y1 + 28)
    else:
        body_floor = _body_text_below_y0(page, caption, left, right)
        bottom = min(label_bottom, body_floor, page.rect.y1 - 2)
        # If the caption sits below (horizontally overlaps) the artwork, never dip into caption.y0.
        if caption.x1 >= art_draw.x0 - 4:
            bottom = min(bottom, classic_bottom)
        # Avoid painting the left-margin FIGURE caption into the pixmap when
        # the clip dips past caption.y0 for under-plot axis labels,
        # but never chop off artwork that extends left of caption.x1.
        elif bottom > caption.y0 and caption.x1 < art_draw.x0 + 4:
            left = max(left, caption.x1 + 4)
    # Do not left-pad across a side-by-side sibling divider (x_min).
    u = pymupdf.Rect(left, top, right, bottom)
    u = _stop_before_body_text(page, u, caption)
    u = _clamp_to_obstacles(u, art_draw, caption, obstacles)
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
        from clipped_text_repair import trim_clipped_body_bands

        # Keep full multi-panel vertical ink span (clip is already obstacle-clamped).
        crop_image_file(out_path, margin=DEFAULT_MARGIN, prefer_bottom_band=False)
        trim_clipped_body_bands(out_path, margin=DEFAULT_MARGIN, prefer_bottom_band=False)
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


def _save_debug_overlay(
    page: pymupdf.Page,
    out_path: str,
    page_items: list[tuple[str, pymupdf.Rect | None, pymupdf.Rect | None, str]],
    zoom: float = 2.0,
) -> None:
    """Render page PNG with red caption boxes and blue/green clip_bbox overlays."""
    # Draw onto a temporary single-page copy so we never mutate the source doc page
    tmp_doc = pymupdf.open()
    try:
        tmp_doc.insert_pdf(page.parent, from_page=page.number, to_page=page.number)
        tp = tmp_doc[0]
        shape = tp.new_shape()
        for fid, cap, clip, probe in page_items:
            if cap is not None:
                shape.draw_rect(cap)
                shape.finish(color=(1, 0, 0), width=1.5)
                shape.insert_text((cap.x0, cap.y1 + 10), f"caption fig_{fid} ({probe})", fontsize=8.5, color=(1, 0, 0))
            if clip is not None:
                col = (0, 0.6, 0.2) if probe == "unlabeled_vector" else (0, 0.4, 1)
                label_prefix = fid if probe == "unlabeled_vector" else f"fig_{fid}"
                shape.draw_rect(clip)
                shape.finish(color=col, width=1.8)
                shape.insert_text(
                    (clip.x0 + 3, max(10.0, clip.y0 - 4)),
                    f"{label_prefix} [{clip.x0:.1f},{clip.y0:.1f},{clip.x1:.1f},{clip.y1:.1f}]",
                    fontsize=8.5,
                    color=col,
                )
        shape.commit()
        pix = tp.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        pix.save(out_path)
    finally:
        tmp_doc.close()


def extract_caption_clip_figures(
    pdf_path: str,
    images_dir: str,
    page_end: int | None = None,
    page_start: int = 0,
    zoom: float = 2.5,
    force: bool = True,
    debug_overlay: bool = False,
    details_out: dict[str, dict] | None = None,
    include_unlabeled: bool = False,
) -> dict[str, str]:
    doc = pymupdf.open(pdf_path)
    try:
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

            if not page_caps and not include_unlabeled:
                continue

            page_clips = _compute_page_figure_clips(page) if page_caps else {}
            overlay_items: list[tuple[str, pymupdf.Rect | None, pymupdf.Rect | None, str]] = []
            claimed_on_page: list[pymupdf.Rect] = []

            for fid, caption in sorted(page_caps, key=lambda x: x[1].y0):
                key = fid.replace(".", "-")
                fname_png = f"fig_{fid}.png"
                out_png = os.path.join(images_dir, fname_png)

                probe_mode = "up"
                clip: pymupdf.Rect | None = None
                if fid in page_clips:
                    clip, probe_mode = page_clips[fid]
                else:
                    clip = _union_drawing_bbox(page, caption)

                if clip is not None:
                    claimed_on_page.append(clip)
                    if force or not os.path.exists(out_png):
                        _render_clip(page, clip, out_png, zoom=zoom)
                    for im in page.get_image_info(xrefs=True) or []:
                        xref = int(im.get("xref") or 0)
                        ibbox = im.get("bbox")
                        if xref > 0 and ibbox and pymupdf.Rect(ibbox).intersects(clip):
                            used_xrefs.add(xref)
                    extracted[key] = fname_png
                    if details_out is not None:
                        details_out[key] = {
                            "file": fname_png,
                            "page": pno + 1,
                            "caption_bbox": [round(v, 2) for v in caption],
                            "clip_bbox": [round(v, 2) for v in clip],
                            "probe": probe_mode,
                        }
                    overlay_items.append((fid, caption, clip, probe_mode))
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
                    claimed_on_page.append(band)
                    if force or not os.path.exists(out_png):
                        _render_clip(page, band, out_png, zoom=zoom)
                    extracted[key] = fname_png
                    if details_out is not None:
                        details_out[key] = {
                            "file": fname_png,
                            "page": pno + 1,
                            "caption_bbox": [round(v, 2) for v in caption],
                            "clip_bbox": [round(v, 2) for v in band],
                            "probe": "band_fallback",
                        }
                    overlay_items.append((fid, caption, band, "band_fallback"))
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

                        crop_image_file(out_path, margin=DEFAULT_MARGIN, prefer_bottom_band=False)
                    except Exception:
                        pass
                extracted[key] = fname
                if details_out is not None:
                    details_out[key] = {
                        "file": fname,
                        "page": pno + 1,
                        "caption_bbox": [round(v, 2) for v in caption],
                        "clip_bbox": None,
                        "probe": "raster_fallback",
                    }
                overlay_items.append((fid, caption, None, "raster_fallback"))

            if include_unlabeled:
                unlabeled_clips = _extract_unlabeled_vector_clips(page, claimed_on_page)
                for idx, uclip in enumerate(unlabeled_clips, 1):
                    ukey = f"vec_p{pno + 1:04d}_i{idx:03d}"
                    ufname = f"{ukey}.png"
                    uout = os.path.join(images_dir, ufname)
                    if force or not os.path.exists(uout):
                        _render_clip(page, uclip, uout, zoom=zoom)
                    extracted[ukey] = ufname
                    if details_out is not None:
                        details_out[ukey] = {
                            "file": ufname,
                            "page": pno + 1,
                            "caption_bbox": None,
                            "clip_bbox": [round(v, 2) for v in uclip],
                            "probe": "unlabeled_vector",
                        }
                    overlay_items.append((ukey, None, uclip, "unlabeled_vector"))

            if debug_overlay and overlay_items:
                _save_debug_overlay(
                    page,
                    os.path.join(images_dir, f"debug_p{pno + 1:04d}.png"),
                    overlay_items,
                )

        return extracted
    finally:
        _evict_doc_cache(doc)
        doc.close()


def write_manifest(
    images_dir: str,
    extracted: dict[str, str],
    details: dict[str, dict] | None = None,
) -> None:
    manifest = os.path.join(images_dir, "figures_manifest.json")
    payload: dict = {"count": len(extracted), "figures": extracted}
    if details is not None:
        payload["details"] = details
    with open(manifest, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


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
    parser.add_argument(
        "--debug-overlay",
        action="store_true",
        help="Write debug_pXXXX.png overlays with red caption and blue clip_bbox boxes",
    )
    parser.add_argument(
        "--include-unlabeled",
        action="store_true",
        help="Also extract unlabeled vector graphs (e.g. exercise plots without FIGURE captions)",
    )
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    details: dict[str, dict] = {}
    extracted = extract_caption_clip_figures(
        args.pdf_path,
        args.out_dir,
        page_end=args.page_end,
        page_start=args.page_start,
        zoom=args.zoom,
        force=not args.no_force,
        debug_overlay=args.debug_overlay,
        details_out=details,
        include_unlabeled=args.include_unlabeled,
    )
    write_manifest(args.out_dir, extracted, details=details)
    print(f"OK: Extracted {len(extracted)} figure(s) to '{args.out_dir}/'")
    print("OK: Wrote figures_manifest.json")


if __name__ == "__main__":
    main()
