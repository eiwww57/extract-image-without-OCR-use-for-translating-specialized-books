"""Extract PDF figures by clipping near FIGURE/Figure captions.

Prefer rendering vector artwork above the caption (clip pixmap).
Fall back to embedded raster images when no usable drawings exist.

Use this for textbooks where figures are vector drawings labeled
"FIGURE n" / "Figure n" near the artwork (as opposed to only embedded rasters).
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass
import json
import os
import re
import sys

import pymupdf

from extract_perf import (
    DEFAULT_PNG_COMPRESS_LEVEL,
    LayoutCache,
    attach_doc_layout_cache,
    evict_doc_context_cache,
    get_page_context,
    get_worker_doc,
    polish_raster_bytes_and_save,
    render_and_polish_png,
    resolve_workers,
    run_page_tasks,
)


CAPTION_RE = re.compile(
    r"(?i)\b(?:FIGURE|Figure)\s+(\d+(?:\.\d+)?)(?:-(\d+))?(?:\s*[\.:])?",
)
_TABLE_CAPTION_LINE_RE = re.compile(r"(?i)^TABLE\s+\d")
# Optional heuristic: stop before appended foreign PDF tail if this marker appears.
APPEND_TAIL_MARKER = re.compile(r"First published in July 2021", re.IGNORECASE)


@dataclass(frozen=True)
class BookTypographyProfile:
    """Auto-detected typography and running header/footer profile for a PDF book."""

    body_family: str
    body_size: float
    body_line_width_p50: float
    header_y_max: float
    footer_y_min: float


_BOOK_TYPO_CACHE: dict[tuple[str, int], BookTypographyProfile] = {}


def _font_base_family(font_name: str) -> str:
    """Normalize a PDF font name (e.g. 'ABCDE+TimesLTPro-Roman') to its base family ('TimesLTPro')."""
    if not font_name:
        return ""
    name = font_name.split("+")[-1]
    base = name.split("-")[0]
    return base.strip()


def get_book_typography_profile(
    doc: pymupdf.Document | None,
    use_cache: bool = True,
) -> BookTypographyProfile:
    """Infer dominant body font family/size and running header/footer bounds by sampling pages."""
    default_profile = BookTypographyProfile(
        body_family="",
        body_size=10.0,
        body_line_width_p50=340.0,
        header_y_max=56.0,
        footer_y_min=9999.0,
    )
    if doc is None or len(doc) == 0:
        return default_profile

    doc_name = getattr(doc, "name", "") or ""
    cache_key = (doc_name, id(doc))
    cached_mem = _BOOK_TYPO_CACHE.get(cache_key)
    if cached_mem is not None:
        return cached_mem

    disk_cache = LayoutCache(doc_name, enabled=use_cache) if doc_name else None
    if disk_cache is not None:
        raw = disk_cache.get_typography_profile()
        if raw and isinstance(raw.get("body_family"), str):
            try:
                prof = BookTypographyProfile(
                    body_family=str(raw["body_family"]),
                    body_size=float(raw["body_size"]),
                    body_line_width_p50=float(raw["body_line_width_p50"]),
                    header_y_max=float(raw["header_y_max"]),
                    footer_y_min=float(raw["footer_y_min"]),
                )
                if len(_BOOK_TYPO_CACHE) > 64:
                    _BOOK_TYPO_CACHE.clear()
                _BOOK_TYPO_CACHE[cache_key] = prof
                return prof
            except (KeyError, TypeError, ValueError):
                pass

    n = len(doc)
    if n <= 10:
        sample_pages = list(range(n))
    else:
        lo = int(n * 0.10)
        hi = max(lo + 1, int(n * 0.90))
        step = max(1, (hi - lo) // 24)
        sample_pages = list(range(lo, hi, step))[:24]

    family_size_chars: collections.Counter[tuple[str, float]] = collections.Counter()
    family_widths: dict[str, list[float]] = {}
    top_pages = 0
    top_y1s: list[float] = []
    bot_pages = 0
    bot_y0s: list[float] = []
    page_heights: list[float] = []

    for pno in sample_pages:
        page = doc[pno]
        ph = float(page.rect.height)
        page_heights.append(ph)
        td = page.get_text("dict", flags=0)
        has_top = False
        has_bot = False
        for b in td.get("blocks", []):
            if b.get("type") != 0:
                continue
            for line in b.get("lines", []):
                spans = line.get("spans") or []
                if not spans:
                    continue
                txt = "".join(s.get("text", "") for s in spans).strip()
                if not txt:
                    continue
                bbox = line.get("bbox")
                if not bbox:
                    continue
                y0, y1 = float(bbox[1]), float(bbox[3])
                w = float(bbox[2]) - float(bbox[0])
                if y1 <= 62.0:
                    has_top = True
                    top_y1s.append(y1)
                    continue
                if y0 >= ph - 52.0:
                    has_bot = True
                    bot_y0s.append(y0)
                    continue
                if len(txt) < 40:
                    continue
                for s in spans:
                    s_txt = s.get("text", "")
                    if not s_txt:
                        continue
                    fam = _font_base_family(s.get("font", ""))
                    if not fam:
                        continue
                    sz = round(float(s.get("size", 0.0)) * 2.0) / 2.0
                    family_size_chars[(fam, sz)] += len(s_txt)
                    family_widths.setdefault(fam, []).append(w)
        if has_top:
            top_pages += 1
        if has_bot:
            bot_pages += 1

    median_ph = sorted(page_heights)[len(page_heights) // 2] if page_heights else 666.0
    if family_size_chars:
        body_family, body_size = family_size_chars.most_common(1)[0][0]
        ws = sorted(family_widths.get(body_family, []))
        body_w_p50 = ws[len(ws) // 2] if ws else 340.0
    else:
        body_family, body_size, body_w_p50 = "", 10.0, 340.0

    num_samples = len(sample_pages)
    if num_samples < 6:
        header_y_max = 56.0
        footer_y_min = median_ph - 42.0
    else:
        if top_pages >= 0.40 * num_samples and top_y1s:
            top_y1s.sort()
            idx95 = min(len(top_y1s) - 1, int(len(top_y1s) * 0.95))
            header_y_max = round(top_y1s[idx95], 2)
        else:
            header_y_max = 0.0
        if bot_pages >= 0.40 * num_samples and bot_y0s:
            bot_y0s.sort()
            idx05 = max(0, int(len(bot_y0s) * 0.05))
            footer_y_min = round(bot_y0s[idx05], 2)
        else:
            footer_y_min = round(median_ph, 2)

    prof = BookTypographyProfile(
        body_family=body_family,
        body_size=float(body_size),
        body_line_width_p50=round(float(body_w_p50), 2),
        header_y_max=float(header_y_max),
        footer_y_min=float(footer_y_min),
    )
    if len(_BOOK_TYPO_CACHE) > 64:
        _BOOK_TYPO_CACHE.clear()
    _BOOK_TYPO_CACHE[cache_key] = prof
    if disk_cache is not None:
        disk_cache.set_typography_profile(
            {
                "body_family": prof.body_family,
                "body_size": prof.body_size,
                "body_line_width_p50": prof.body_line_width_p50,
                "header_y_max": prof.header_y_max,
                "footer_y_min": prof.footer_y_min,
            }
        )
    return prof


def content_page_limit(doc: pymupdf.Document, use_cache: bool = True) -> int:
    """Return exclusive end page index (skip appended foreign PDF tail / Index)."""
    doc_name = getattr(doc, "name", "") or ""
    cache = LayoutCache(doc_name, enabled=use_cache) if doc_name else None
    if cache is not None:
        cached_limit = cache.get_content_limit()
        if cached_limit is not None and 0 < cached_limit <= len(doc):
            return cached_limit

    limit = len(doc)
    found_tail = False
    for pno in range(len(doc) - 1, max(0, len(doc) // 3), -1):
        if APPEND_TAIL_MARKER.search(doc[pno].get_text("text", flags=0) or ""):
            limit = pno
            found_tail = True
            break
    if not found_tail:
        toc = doc.get_toc()
        if toc:
            starts = [
                max(0, page - 1)
                for _, title, page in toc
                if re.match(r"(?i)^index\b", title.strip())
            ]
            if starts:
                limit = starts[0]

    if cache is not None:
        cache.set_content_limit(limit)
    return limit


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
    r"(?i)^FIGURE\s+(?:(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+))?|([IVX]+)\s*[-–]\s*(\d+))(?=\s|$|[.:]|[\u2002\u2003])"
)
_STRUCTURED_CAPTION_SEP_RE = re.compile(r"^\s*(?:[♦▪•◆●■:.\u2013\u2014-])(?:\s|$)")
_SPECIAL_CAPTION_BULLET_RE = re.compile(r"^\s*[♦▪•◆●■]")
_COLON_CAPTION_SEP_RE = re.compile(r"^\s*:(?:\s|$)")
_COLON_LOWERCASE_PROSE_RE = re.compile(r"^\s*:\s+[a-z]{2,}\b")
_DOT_CAPTION_SEP_RE = re.compile(r"^\s*\.\s+\S")
_PROSE_TAIL_PUNCT_RE = re.compile(r"^\s*[.)\]]+$")
_ITALIC_FONT_RE = re.compile(r"(?:^|[-_,\s])It(?:alic)?(?=$|[-_,\s0-9])|Italic|Oblique", re.I)


def _normalize_caption_text(raw: str) -> str:
    """Strip PDF control chars (e.g. \\x03) between FIGURE and the number."""
    return re.sub(r"[\x00-\x1f]", "", raw).strip()


def _is_structured_figure_caption(
    spans: list[dict], norm: str, m: re.Match
) -> bool:
    """True for textbook captions whose lead 'Figure X.Y' span uses a bold/caption font
    and is followed by a clear caption separator (e.g. '♦', ':', '.', '—') or end-of-line,
    LaTeX-style colon-delimited captions ('Figure 1.1: ...'), or O'Reilly italic captions
    ('Figure 1-1. ...', 'Figure II-1. ...')."""
    tail = norm[m.end() :]
    first_font = spans[0].get("font", "") if spans else ""
    if _COLON_CAPTION_SEP_RE.match(tail):
        # Reject regular body prose clauses like "Figure 7-4: for every object..."
        is_emph = bool(re.search(r"Bold|Semibold|Myriad|Caption", first_font, re.I)) or bool(
            _ITALIC_FONT_RE.search(first_font)
        )
        if not is_emph and _COLON_LOWERCASE_PROSE_RE.match(tail):
            return False
        return True
    if _ITALIC_FONT_RE.search(first_font) and _DOT_CAPTION_SEP_RE.match(tail):
        return True
    if not re.search(r"Bold|Semibold|Myriad|Caption", first_font, re.I):
        return False
    is_serif = bool(re.search(r"Times|Roman|Serif", first_font, re.I))
    if not tail.strip():
        return not is_serif
    if is_serif:
        return bool(_SPECIAL_CAPTION_BULLET_RE.match(tail))
    return bool(_STRUCTURED_CAPTION_SEP_RE.match(tail))


def _caption_quality(
    fonts: str,
    norm: str,
    bbox: tuple,
    page_width: float,
    is_structured: bool = False,
) -> tuple:
    """Higher is better. Prefer bold/caption-font margin FIGURE labels over body 'Figure N'."""
    is_myriad = bool(re.search(r"Myriad", fonts, re.I))
    is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
    left = 1 if bbox[0] < page_width * 0.35 else 0
    short = 1 if len(norm) <= 40 else 0
    return (
        1 if is_myriad else 0,
        1 if is_structured else 0,
        1 if is_bold else 0,
        left,
        short,
        -len(norm),
    )


def find_figure_captions_on_page(page: pymupdf.Page) -> dict[str, pymupdf.Rect]:
    """Map fig id -> caption rect for real FIGURE labels (not inline references)."""
    ctx = get_page_context(page)
    cached = ctx.get_extra("fig_captions")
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
            is_structured = _is_structured_figure_caption(spans, norm, m)
            fonts = " ".join(s.get("font", "") for s in spans)
            is_myriad = bool(re.search(r"Myriad", fonts, re.I))
            is_bold = bool(re.search(r"Myriad|Bold|Caption", fonts, re.I))
            if is_structured:
                if len(norm) > 140:
                    continue
                if (
                    not is_myriad
                    and line["bbox"][0] > page_w * 0.45
                    and not _SPECIAL_CAPTION_BULLET_RE.match(norm[m.end() :])
                ):
                    continue
            else:
                # Reject body prose after a Figure N hit (e.g. "Figure 2 and computing…")
                rest = norm[m.end() :].strip(" \t.:–—-")
                if len(rest) > 48:
                    continue
                # Reject body-text lines that merely mention "Figure N"
                if not is_myriad:
                    if line["bbox"][0] > page_w * 0.4:
                        continue
                    if len(norm) > 48:
                        continue
                    if not is_bold and len(norm) > 28:
                        continue
                    # Reject wrapped sentence-end body prose like "Figure 3-8.", "Figure II-1.", "Figure 9-1.)"
                    if (
                        _PROSE_TAIL_PUNCT_RE.match(norm[m.end() :])
                        and not is_bold
                        and not _ITALIC_FONT_RE.search(fonts)
                    ):
                        prof = get_book_typography_profile(page.parent)
                        first_fam = _font_base_family(spans[0].get("font", ""))
                        if prof.body_family and first_fam == prof.body_family:
                            continue
            ch = m.group(1) or m.group(3).upper()
            sub = m.group(2) or m.group(4)
            fid = fig_id(ch, sub)
            quality = _caption_quality(
                fonts, norm, line["bbox"], page_w, is_structured=is_structured
            )
            rect = pymupdf.Rect(line["bbox"])
            if fid not in found or quality > found[fid][0]:
                found[fid] = (quality, rect)
    result = {fid: rect for fid, (_, rect) in found.items()}
    ctx.set_extra("fig_captions", result)
    return result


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
_PANEL_LABEL_RE = re.compile(
    r"^(?:\([a-dA-D]\)(?=\s|$|[A-Za-z“\"])|[a-d]\.\s+[A-Z])"
)
_EXERCISE_PROSE_RE = re.compile(r"^(?:\d+(?:[-–]\d+)?\.\s+\S|\([a-h]\)\s+f\s*['′9])", re.I)
_EXERCISE_NUM_ONLY_RE = re.compile(r"^\d+\.\s*$")
_MONO_CODE_FONT_RE = re.compile(r"Courier|Consolas|Monaco|Inconsolata|Mono", re.I)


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
    """Tip/callout boxes: large stroked red or green rectangles, not figure artwork."""
    r = item.get("rect")
    if not r:
        return False
    rr = pymupdf.Rect(r)
    if rr.width < 120 or rr.height < 36:
        return False
    # Filled shapes are handled separately from stroke-only callout frames.
    if item.get("fill"):
        return False
    color = item.get("color")
    if not color or len(color) < 3:
        return False
    red, green, blue = float(color[0]), float(color[1]), float(color[2])
    is_red = red > 0.7 and green < 0.45 and blue < 0.45
    is_green = green > 0.45 and red < 0.35 and blue < 0.45
    if not (is_red or is_green):
        return False
    ops = [op[0] for op in (item.get("items") or [])]
    if "c" in ops or "qu" in ops:
        return False
    if "re" in ops:
        return True
    return len(ops) >= 4 and all(op == "l" for op in ops)


def _is_decorative_box_or_bar(item: dict, page_w: float) -> bool:
    """True for large filled background/PS/banner boxes or thin vertical margin bars."""
    r = item.get("rect")
    if not r:
        return False
    rr = pymupdf.Rect(r)
    if item.get("fill"):
        ops = [op[0] for op in (item.get("items") or [])]
        is_rect_like = ("re" in ops) or (len(ops) >= 4 and all(op == "l" for op in ops))
        if is_rect_like:
            # Large tinted background panel (e.g. PS box, section header banner, theorem/bio box)
            if rr.width >= 120.0 and rr.height >= 28.0:
                return True
            # Thin vertical margin bar (e.g. blue bar beside Problems Plus boxes)
            if rr.width <= 16.0 and rr.height >= 48.0:
                return True
    # Wide horizontal decorative rules near section headers
    if rr.height <= 2.0 and rr.width > page_w * 0.25 and not item.get("fill"):
        ops = [op[0] for op in (item.get("items") or [])]
        if ops and all(op == "l" for op in ops):
            return True
    return False


def _is_tinted_prose_box(rr: pymupdf.Rect, prose_rects: list[pymupdf.Rect]) -> bool:
    """True when a filled rectangle encloses prose lines (sidebar/theorem/callout box, not diagram)."""
    if not prose_rects:
        return False
    enclosed = 0
    for pr in prose_rects:
        if not rr.intersects(pr):
            continue
        inter = rr & pr
        pr_area = pr.get_area()
        if pr_area <= 0 or inter.get_area() < 0.50 * pr_area:
            continue
        if pr.width >= 165.0:
            return True
        enclosed += 1
        if enclosed >= 2:
            return True
    return False


def _is_non_diagram_box_or_bar(
    item: dict,
    page_w: float,
    prose_rects: list[pymupdf.Rect],
) -> bool:
    """Stricter filter for caption-anchored figures: preserve colored diagram boxes while
    still excluding white page fills, full-width borderless banners, tinted prose sidebars,
    thin vertical margin bars, and decorative horizontal rules."""
    r = item.get("rect")
    if not r:
        return False
    rr = pymupdf.Rect(r)
    fill = item.get("fill")
    ops = [op[0] for op in (item.get("items") or [])]
    is_rect_like = ("re" in ops) or (len(ops) >= 4 and all(op == "l" for op in ops))
    if fill:
        if is_rect_like:
            if rr.width <= 16.0 and rr.height >= 48.0:
                return True
            if rr.width >= 120.0 and rr.height >= 18.0:
                if _is_tinted_prose_box(rr, prose_rects):
                    return True
            if rr.width >= 120.0 and rr.height >= 28.0:
                is_white = len(fill) >= 3 and min(float(c) for c in fill[:3]) >= 0.97
                if is_white:
                    return True
                if rr.width >= page_w * 0.72 and not item.get("color"):
                    return True
        elif rr.width >= 120.0 and rr.height >= 28.0 and _is_tinted_prose_box(rr, prose_rects):
            # Rounded-corner callout/theorem boxes (e.g. LaTeX tcolorbox) enclosing body prose
            return True
    else:
        # Stroked outer frame of a sidebar/callout enclosing prose lines (e.g. Kurose p580)
        if is_rect_like and rr.width >= 120.0 and rr.height >= 28.0:
            if _is_tinted_prose_box(rr, prose_rects):
                return True
        if rr.height <= 2.0 and rr.width > page_w * 0.55:
            if ops and all(op == "l" for op in ops):
                return True
    return False


_NUMBERED_ITEM_RE = re.compile(r"^(\d+)\.\s+(.*)$")


def _join_hyphenated_lines(lines: list[str]) -> str:
    """Join wrapped PDF lines inside a paragraph, stitching end-of-line hyphenation."""
    merged: list[str] = []
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if merged and (
            merged[-1].endswith("\u2010")
            or (
                merged[-1].endswith("-")
                and len(merged[-1]) >= 2
                and merged[-1][-2].isalpha()
                and s[0].islower()
            )
        ):
            merged[-1] = merged[-1][:-1] + s
        else:
            merged.append(s)
    text = " ".join(merged)
    return re.sub(r"\s{2,}", " ", text).strip()


def _format_text_figure_blockquote(
    page: pymupdf.Page,
    fid: str,
    frame_rect: pymupdf.Rect,
    caption_rect: pymupdf.Rect,
) -> tuple[str, str]:
    """Extract framed text-only figure content and format as Markdown blockquote (`>`)."""
    ctx = get_page_context(page)
    inner_lines: list[tuple[float, float, str]] = []
    cap_lines: list[tuple[float, str]] = []

    for block in ctx.text_dict.get("blocks", []):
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
            cx = (lr.x0 + lr.x1) * 0.5
            cy = (lr.y0 + lr.y1) * 0.5
            if (
                frame_rect.x0 - 2.0 <= cx <= frame_rect.x1 + 2.0
                and frame_rect.y0 - 2.0 <= cy <= frame_rect.y1 + 2.0
            ):
                inner_lines.append((lr.y0, lr.x0, raw))
            elif (
                abs(lr.y0 - caption_rect.y0) <= 2.5
                and abs(lr.x0 - caption_rect.x0) <= 4.0
            ):
                cap_lines.append((lr.y0, raw))

    inner_lines.sort(key=lambda t: (round(t[0], 1), t[1]))
    cap_lines.sort(key=lambda t: t[0])
    caption_text = " ".join(t[1] for t in cap_lines).strip() or f"Figure {fid.replace('_', '.')}"
    caption_text = re.sub(r"\s{2,}", " ", caption_text)

    # Group into numbered items if present, otherwise paragraphs separated by vertical gaps
    items: list[tuple[str | None, list[str]]] = []
    prev_y: float | None = None
    for y0, _, txt in inner_lines:
        m = _NUMBERED_ITEM_RE.match(txt)
        if m:
            items.append((m.group(1), [m.group(2)]))
        elif items and (prev_y is None or y0 - prev_y <= 18.0):
            items[-1][1].append(txt)
        else:
            items.append((None, [txt]))
        prev_y = y0

    md_lines = [
        f"<!-- text-figure: {fid} -->",
        f"> **{caption_text}**",
        ">",
    ]
    for num, parts in items:
        body = _join_hyphenated_lines(parts)
        if not body:
            continue
        if num is not None:
            # Bold a concise lead heading sentence (e.g. "Data received from above.") if present
            dot_idx = body.find(".")
            if 0 < dot_idx <= 75 and (dot_idx + 1 == len(body) or body[dot_idx + 1] == " "):
                lead = body[: dot_idx + 1].strip()
                tail = body[dot_idx + 1 :].strip()
                if tail:
                    md_lines.append(f"> {num}. **{lead}** {tail}")
                else:
                    md_lines.append(f"> {num}. **{lead}**")
            else:
                md_lines.append(f"> {num}. {body}")
        else:
            md_lines.append(f"> {body}")

    return caption_text, "\n".join(md_lines)


def detect_text_only_framed_figures(page: pymupdf.Page) -> dict[str, dict]:
    """Detect Figures that are purely stroked prose boxes (no internal artwork/images),
    returning structured metadata and Markdown blockquote text so translators can translate them."""
    ctx = get_page_context(page)
    cached = ctx.get_extra("text_only_framed_figures")
    if cached is not None:
        return cached

    # Fast pre-check: require at least one large stroked rectangular frame on the page
    candidate_frames: list[pymupdf.Rect] = []
    for d in ctx.drawings:
        if d.get("fill"):
            continue
        ops = [o[0] for o in (d.get("items") or [])]
        is_rect = ("re" in ops) or (len(ops) >= 4 and all(o == "l" for o in ops))
        if not is_rect or not d.get("rect"):
            continue
        rr = pymupdf.Rect(d["rect"])
        if rr.width >= 120.0 and rr.height >= 40.0:
            candidate_frames.append(rr)

    if not candidate_frames:
        ctx.set_extra("text_only_framed_figures", {})
        return {}

    caps = find_figure_captions_on_page(page)
    if not caps:
        ctx.set_extra("text_only_framed_figures", {})
        return {}

    obs = _build_page_obstacles(page)
    prose_rects = obs.get("prose", [])
    result: dict[str, dict] = {}

    for fid, fc in caps.items():
        for rr in candidate_frames:
            if not (rr.y1 <= fc.y0 + 4.0 and 0.0 <= fc.y0 - rr.y1 <= 28.0):
                continue
            ov_x = min(rr.x1, fc.x1) - max(rr.x0, fc.x0)
            if ov_x < 0.50 * max(1.0, min(rr.width, fc.width)):
                continue
            if not _is_tinted_prose_box(rr, prose_rects):
                continue
            has_img = any(
                im.get("bbox") and pymupdf.Rect(im["bbox"]).intersects(rr)
                for im in ctx.image_info
            )
            if has_img:
                continue
            inner_graphics = 0
            for d2 in ctx.drawings:
                if not d2.get("rect"):
                    continue
                r2 = pymupdf.Rect(d2["rect"])
                if (
                    abs(r2.x0 - rr.x0) < 3.0
                    and abs(r2.y0 - rr.y0) < 3.0
                    and abs(r2.x1 - rr.x1) < 3.0
                    and abs(r2.y1 - rr.y1) < 3.0
                ):
                    continue
                if (
                    r2.x0 >= rr.x0 - 2.0
                    and r2.y0 >= rr.y0 - 2.0
                    and r2.x1 <= rr.x1 + 2.0
                    and r2.y1 <= rr.y1 + 2.0
                    and (r2.width >= 8.0 or r2.height >= 8.0)
                ):
                    inner_graphics += 1
                    break
            if inner_graphics > 0:
                continue

            caption_text, md = _format_text_figure_blockquote(page, fid, rr, fc)
            result[fid] = {
                "page": page.number + 1,
                "frame_bbox": [round(v, 2) for v in rr],
                "caption_bbox": [round(v, 2) for v in fc],
                "caption": caption_text,
                "markdown": md,
            }
            break

    ctx.set_extra("text_only_framed_figures", result)
    return result


def _panel_labels_above_caption(page: pymupdf.Page, caption: pymupdf.Rect) -> list[pymupdf.Rect]:
    """Collect (a)/(b)/… labels stacked above a FIGURE caption (multi-panel)."""
    found: list[pymupdf.Rect] = []
    for block in get_page_context(page).text_dict.get("blocks", []):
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
    for item in get_page_context(page).drawings:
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
    rx0, ry0, rx1, ry1 = rect.x0, rect.y0, rect.x1, rect.y1
    words = [
        w
        for w in get_page_context(page).text_words
        if w[2] > rx0 and w[0] < rx1 and w[3] > ry0 and w[1] < ry1
    ]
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
    ctx = get_page_context(page)
    cached = ctx.get_extra("margin_tables")
    if cached is not None:
        return cached

    tables: list[pymupdf.Rect] = [
        pymupdf.Rect(t.bbox) for t in ctx.find_tables(extract_cells=False)
    ]

    # Group vertical rule segments (width <= 1.5, height >= 8) by x coordinate
    by_x: dict[float, list[pymupdf.Rect]] = {}
    for item in ctx.drawings:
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
    ctx.set_extra("margin_tables", tables)
    return tables


def _is_bold_heading_line(
    raw: str,
    lr: pymupdf.Rect,
    fonts: str,
    max_size: float | None = None,
    body_size: float | None = None,
) -> bool:
    """True for multi-word bold section/margin headings (not math equations, code, panel tags, or tiny diagram labels)."""
    if len(raw) < 18 or lr.width < 60.0 or "=" in raw:
        return False
    if _is_panel_label_line(raw, lr):
        return False
    if _MONO_CODE_FONT_RE.search(fonts) or any(tok in raw for tok in ("(", "_", "::", "->")):
        return False
    if max_size is not None and body_size is not None and max_size <= body_size - 1.5:
        return False
    if not re.search(r"Bold", fonts, re.I):
        return False
    if re.search(r"Semibold", fonts, re.I) and not re.search(r"(?<!Semi)Bold", fonts, re.I):
        return False
    alpha_words = re.findall(r"[A-Za-z]{2,}", raw)
    return len(alpha_words) >= 2


def _line_uses_body_family(spans: list[dict], body_family: str) -> bool:
    """True if at least 40% of non-space characters on the line belong to the book's body font family."""
    if not body_family:
        return True
    total = 0
    matched = 0
    for s in spans:
        txt = s.get("text", "").strip()
        if not txt:
            continue
        n = len(txt)
        total += n
        if _font_base_family(s.get("font", "")) == body_family:
            matched += n
    if total == 0:
        return False
    return matched >= 0.40 * total


def _build_page_obstacles(page: pymupdf.Page) -> dict[str, list[pymupdf.Rect]]:
    """Build a 2D map of non-figure obstacles: tables, callouts, captions+subtitles, prose."""
    ctx = get_page_context(page)
    cached = ctx.get_extra("obstacles")
    if cached is not None:
        return cached

    profile = get_book_typography_profile(page.parent)
    raw_tables = _detect_margin_tables(page)
    callouts: list[pymupdf.Rect] = []
    for item in ctx.drawings:
        if _is_callout_frame(item) and item.get("rect"):
            callouts.append(pymupdf.Rect(item["rect"]))

    fig_caps = list(find_figure_captions_on_page(page).values())
    captions: list[pymupdf.Rect] = [pymupdf.Rect(c) for c in fig_caps]

    # Detect explicit TABLE captions so table-like Figures (labeled "Figure X.Y", no "Table" label)
    # are not mistakenly suppressed as table obstacles.
    table_caps: list[pymupdf.Rect] = []
    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            if not spans:
                continue
            raw_t = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            if _TABLE_CAPTION_LINE_RE.match(raw_t):
                table_caps.append(pymupdf.Rect(line["bbox"]))

    tables: list[pymupdf.Rect] = []
    figure_tables: list[pymupdf.Rect] = []
    for t in raw_tables:
        has_own_table_cap = any(
            tc.y1 >= t.y0 - 40.0
            and tc.y0 <= t.y1 + 40.0
            and tc.x1 > t.x0 - 20.0
            and tc.x0 < t.x1 + 20.0
            for tc in table_caps
        )
        is_figure_table = (not has_own_table_cap) and any(
            t.y1 <= fc.y0 + 12.0
            and 0.0 <= fc.y0 - t.y1 <= 50.0
            and (min(t.x1, fc.x1) - max(t.x0, fc.x0)) >= 0.25 * max(1.0, min(t.width, fc.width))
            for fc in fig_caps
        )
        if is_figure_table:
            figure_tables.append(t)
        else:
            tables.append(t)

    prose: list[pymupdf.Rect] = []
    page_w = page.rect.width
    page_h = page.rect.height

    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        block_lines = block.get("lines") or []
        block_has_long_body_prose = False
        block_nonbody_long_lines = 0
        parsed_lines: list[tuple[pymupdf.Rect, str, str, float, bool]] = []
        for line in block_lines:
            spans = line.get("spans") or []
            if not spans:
                continue
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            fonts = " ".join(s.get("font", "") for s in spans)
            max_sz = max((float(s.get("size", 0.0)) for s in spans), default=0.0)
            is_body = _line_uses_body_family(spans, profile.body_family)
            lr = pymupdf.Rect(line["bbox"])
            parsed_lines.append((lr, raw, fonts, max_sz, is_body))
            is_real_fig_cap = any(
                abs(lr.x0 - fc.x0) <= 2.0 and abs(lr.y0 - fc.y0) <= 2.0 for fc in fig_caps
            )
            if not is_real_fig_cap and not _is_panel_label_line(raw, lr):
                if is_body and (len(raw) >= 48 or lr.width >= 165):
                    block_has_long_body_prose = True
                elif (
                    not is_body
                    and not _MONO_CODE_FONT_RE.search(fonts)
                    and (len(raw) >= 55 or lr.width >= 210.0)
                ):
                    block_nonbody_long_lines += 1

        for lr, raw, fonts, max_sz, is_body in parsed_lines:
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
            # Always block running headers / footers based on learned book bounds
            is_running_hf = (
                (profile.header_y_max > 0.0 and lr.y1 <= profile.header_y_max + 2.0)
                or (profile.footer_y_min < page_h and lr.y0 >= profile.footer_y_min - 2.0)
            )
            if is_running_hf:
                prose.append(lr)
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

            # Prose detection: split by learned body font family so diagram labels in non-body fonts
            # (e.g. Frutiger, Myriad, Courier) are not mistaken for prose obstacles, while real
            # multi-line sidebars and bold margin/section headings are still blocked.
            if is_body:
                is_prose = (
                    len(raw) >= 48
                    or lr.width >= 165
                    or bool(_EXERCISE_PROSE_RE.match(raw))
                    or bool(_EXERCISE_NUM_ONLY_RE.match(raw))
                    or _is_bold_heading_line(
                        raw, lr, fonts, max_size=max_sz, body_size=profile.body_size
                    )
                    or (block_has_long_body_prose and len(raw) >= 4 and lr.width >= 18)
                    or (len(raw) >= 28 and lr.width >= 100 and lr.x0 < page_w * 0.65)
                )
            else:
                if _MONO_CODE_FONT_RE.search(fonts):
                    is_prose = False
                else:
                    is_body_sized = max_sz >= profile.body_size - 0.5
                    is_exercise_sized = max_sz >= profile.body_size - 1.0
                    is_prose = (
                        (is_exercise_sized and bool(_EXERCISE_PROSE_RE.match(raw)))
                        or bool(_EXERCISE_NUM_ONLY_RE.match(raw))
                        or _is_bold_heading_line(
                            raw, lr, fonts, max_size=max_sz, body_size=profile.body_size
                        )
                        or (block_nonbody_long_lines >= 2 and len(raw) >= 4 and lr.width >= 18)
                        or (
                            is_body_sized
                            and len(raw) >= 28
                            and lr.width >= 100
                            and lr.x0 < page_w * 0.65
                            and not re.search(r"Myriad", fonts, re.I)
                        )
                        or (
                            max_sz >= profile.body_size + 3.0
                            and (len(raw) >= 6 or bool(re.match(r"^\d+\.\d+$", raw)))
                        )
                        or (len(raw) >= 62 and lr.width >= 215.0)
                    )
            if is_prose:
                prose.append(lr)

    result = {
        "tables": tables,
        "figure_tables": figure_tables,
        "callouts": callouts,
        "captions": captions,
        "prose": prose,
    }
    ctx.set_extra("obstacles", result)
    return result


def _collect_panel_labels(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]:
    """Collect valid short (a)-(d) panel sub-caption lines on the page."""
    ctx = get_page_context(page)
    cached = ctx.get_extra("panel_labels")
    if cached is not None:
        return cached

    labels: list[tuple[pymupdf.Rect, str]] = []
    for block in ctx.text_dict.get("blocks", []):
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
    ctx.set_extra("panel_labels", labels)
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

    # Merge contiguous ops (within 3pt) back into connected subpaths via x0 sweep-line
    n = len(op_rects)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    order = sorted(range(n), key=lambda k: op_rects[k].x0)
    for ii in range(n):
        i = order[ii]
        a = op_rects[i]
        ax1_lim = a.x1 + 3.0
        ay0_lim = a.y0 - 3.0
        ay1_lim = a.y1 + 3.0
        for jj in range(ii + 1, n):
            j = order[jj]
            b = op_rects[j]
            if b.x0 > ax1_lim:
                break
            if ay0_lim <= b.y1 and b.y0 <= ay1_lim:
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


def _decorative_banner_rule_indices(drawings: list[dict]) -> set[int]:
    """Identify groups of >=3 closely-spaced colored parallel horizontal banner rules
    (e.g. Stewart section '2.1' blue 4-line headers and 'APPLIED PROJECT' green 4-line banners)
    plus any adjacent same-colored vertical separator bar in the same y-band."""
    horiz_groups: dict[tuple[int, int, tuple[int, int, int]], list[tuple[int, float]]] = {}
    vert_bars: list[tuple[int, pymupdf.Rect, tuple[int, int, int]]] = []

    for idx, d in enumerate(drawings):
        r = d.get("rect")
        col = d.get("color")
        if not r or d.get("fill") or not col or len(col) < 3:
            continue
        ops = [o[0] for o in (d.get("items") or [])]
        if not ops or not all(o == "l" for o in ops):
            continue
        r_c, g_c, b_c = float(col[0]), float(col[1]), float(col[2])
        # Require non-neutral colored decorative rule (skip black/gray diagram axes)
        if max(r_c, g_c, b_c) - min(r_c, g_c, b_c) < 0.15:
            continue
        ckey = (int(round(r_c * 20)), int(round(g_c * 20)), int(round(b_c * 20)))
        rr = pymupdf.Rect(r)
        if rr.height <= 1.5 and rr.width >= 60.0:
            gkey = (int(round(rr.x0 / 2.0)), int(round(rr.x1 / 2.0)), ckey)
            horiz_groups.setdefault(gkey, []).append((idx, float(rr.y0)))
        elif rr.width <= 1.5 and 12.0 <= rr.height <= 30.0:
            vert_bars.append((idx, rr, ckey))

    skip: set[int] = set()
    banner_bands: list[tuple[float, float, tuple[int, int, int]]] = []
    for (_, _, ckey), entries in horiz_groups.items():
        if len(entries) < 3:
            continue
        entries.sort(key=lambda t: t[1])
        run: list[tuple[int, float]] = [entries[0]]
        for item in entries[1:]:
            if item[1] - run[-1][1] <= 8.5:
                run.append(item)
            else:
                if len(run) >= 3:
                    skip.update(i for i, _ in run)
                    banner_bands.append((run[0][1] - 4.0, run[-1][1] + 4.0, ckey))
                run = [item]
        if len(run) >= 3:
            skip.update(i for i, _ in run)
            banner_bands.append((run[0][1] - 4.0, run[-1][1] + 4.0, ckey))

    for vidx, vr, ckey in vert_bars:
        if any(c == ckey and vr.y0 >= y0 - 4.0 and vr.y1 <= y1 + 4.0 for y0, y1, c in banner_bands):
            skip.add(vidx)
    return skip


def _collect_artwork_primitives(
    page: pymupdf.Page,
    obstacles: dict[str, list[pymupdf.Rect]],
    skip_tinted_panels: bool = True,
) -> list[pymupdf.Rect]:
    """Extract non-obstacle vector drawings and non-background embedded rasters."""
    ctx = get_page_context(page)
    page_w = page.rect.width
    page_h = page.rect.height
    tables = obstacles.get("tables", [])
    callouts = obstacles.get("callouts", [])
    prose_rects = obstacles.get("prose", [])
    prims: list[pymupdf.Rect] = []
    banner_rule_idxs = _decorative_banner_rule_indices(ctx.drawings)

    for d_idx, item in enumerate(ctx.drawings):
        if d_idx in banner_rule_idxs:
            continue
        if _is_callout_frame(item):
            continue
        if skip_tinted_panels:
            if _is_decorative_box_or_bar(item, page_w):
                continue
        else:
            if _is_non_diagram_box_or_bar(item, page_w, prose_rects):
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

    for im in ctx.image_info:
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

    if not skip_tinted_panels:
        for ft in obstacles.get("figure_tables", []):
            rr = _clamp_rect_to_page(ft, page.rect)
            if rr is not None and rr.width >= 24.0 and rr.height >= 18.0:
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
    min_height: float = 18.0,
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

    order = sorted(range(n), key=lambda k: rects[k].x0)
    for ii in range(n):
        i = order[ii]
        a = rects[i]
        ax1_lim = a.x1 + gap_x
        ay0_lim = a.y0 - gap_y
        ay1_lim = a.y1 + gap_y
        for jj in range(ii + 1, n):
            j = order[jj]
            b = rects[j]
            if b.x0 > ax1_lim:
                break
            if ay0_lim <= b.y1 and b.y0 <= ay1_lim:
                if not _bridge_blocked_by_obstacles(a, b, blockers):
                    union(i, j)

    groups: dict[int, pymupdf.Rect] = {}
    for i, r in enumerate(rects):
        root = find(i)
        if root not in groups:
            groups[root] = pymupdf.Rect(r)
        else:
            groups[root] |= r

    clusters = [u for u in groups.values() if u.width >= 24.0 and u.height >= min_height]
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
            if dist_y > 180.0:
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

    def _closer_to_other_caption(cl: pymupdf.Rect, fid: str, cap: pymupdf.Rect) -> bool:
        """True if another caption on the page sits clearly closer to cl (protect sibling figures)."""
        if len(captions) <= 1:
            return False
        cl_cx = (cl.x0 + cl.x1) * 0.5
        cap_dx = 0.0 if cap.x0 <= cl_cx <= cap.x1 else min(abs(cl_cx - cap.x0), abs(cl_cx - cap.x1))
        cap_dy = max(0.0, cap.y0 - cl.y1) if cl.y1 <= cap.y0 + 8.0 else abs(cl.y1 - cap.y0)
        for other_fid, other_cap in captions.items():
            if other_fid == fid:
                continue
            # Only compete with other captions sitting below/near the same vertical band
            if other_cap.y0 < cl.y0 - 40.0 or other_cap.y0 > cl.y1 + 140.0:
                continue
            other_dx = (
                0.0
                if other_cap.x0 <= cl_cx <= other_cap.x1
                else min(abs(cl_cx - other_cap.x0), abs(cl_cx - other_cap.x1))
            )
            other_dy = (
                max(0.0, other_cap.y0 - cl.y1)
                if cl.y1 <= other_cap.y0 + 8.0
                else abs(cl.y1 - other_cap.y0)
            )
            if other_dx + 12.0 < cap_dx and other_dy <= cap_dy + 40.0:
                return True
        return False

    # Phase 3: Multi-panel & overlapping chaining (overlapping, horizontal left/right, upward, guarded downward)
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

                # Directly overlapping / enclosing cluster (e.g. disconnected house inside HFC network)
                if u.intersects(cl):
                    if mode == "up" and cl.y1 > cap.y0 + 8.0:
                        continue
                    if not _closer_to_other_caption(cl, fid, cap):
                        if 0.0 < best_dist:
                            best_dist, best_idx = 0.0, idx
                        continue

                # Horizontal sibling panel (expands both right and left up to 95pt in clean zone)
                ov_y = min(u.y1, cl.y1) - max(u.y0, cl.y0)
                min_h = min(u.height, cl.height)
                if min_h > 0 and ov_y >= 0.35 * min_h:
                    if cl.x0 >= u.x1 - 4.0 and cl.x0 - u.x1 <= 95.0:
                        d = max(0.0, cl.x0 - u.x1)
                        if d > 48.0 and (
                            (mode == "up" and cl.y1 > cap.y0 + 8.0)
                            or _closer_to_other_caption(cl, fid, cap)
                        ):
                            continue
                        corridor = pymupdf.Rect(u.x1, max(u.y0, cl.y0), cl.x0, min(u.y1, cl.y1))
                        if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                            if d < best_dist:
                                best_dist, best_idx = d, idx
                            continue
                    if u.x0 >= cl.x1 - 4.0 and u.x0 - cl.x1 <= 95.0:
                        d = max(0.0, u.x0 - cl.x1)
                        if d > 48.0 and (
                            (mode == "up" and cl.y1 > cap.y0 + 8.0)
                            or _closer_to_other_caption(cl, fid, cap)
                        ):
                            continue
                        corridor = pymupdf.Rect(cl.x1, max(u.y0, cl.y0), u.x0, min(u.y1, cl.y1))
                        if not _corridor_blocked(corridor, blockers, ignore_rects=[cap]):
                            if d < best_dist:
                                best_dist, best_idx = d, idx
                            continue

                # Upward stacked panel (up to 70pt in clean zone)
                ov_x = min(u.x1, cl.x1) - max(u.x0, cl.x0)
                min_w = min(u.width, cl.width)
                if min_w > 0 and ov_x >= 0.25 * min_w:
                    if cl.y1 <= u.y0 + 4.0 and u.y0 - cl.y1 <= 70.0:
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
    for item in get_page_context(page).drawings:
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
    max_above_gap: float = 16.0,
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
    profile = get_book_typography_profile(page.parent)
    left_border = _left_table_border_x(page, art)
    min_x_left = (left_border + 4) if left_border is not None else -1e9
    y0 = art.y0 - max(28.0, max_above_gap + 6.0)
    # When artwork sits above the caption (not a left-margin side caption), never reach at/below caption.y0
    # (otherwise the FIGURE N subtitle below the caption is absorbed as an Ox label).
    art_above_caption = art.y1 <= caption.y0 + 8 and caption.x1 >= art.x0 - 4
    if art_above_caption:
        clean_bot = min(caption.y0 - 2.0, art.y1 + 180.0)
        for pr in prose_obstacles or []:
            if (
                pr.y0 >= art.y1 - 2.0
                and pr.y0 < clean_bot
                and pr.x1 > art.x0 - 20.0
                and pr.x0 < art.x1 + 20.0
            ):
                clean_bot = min(clean_bot, pr.y0 - 2.0)
        y1 = clean_bot
        ox_y_hi = clean_bot
    else:
        y1 = max(caption.y0 - 1, art.y1 + 56)
        ox_y_hi = art.y1 + 40
    above_x_pad_l = 16.0 if max_above_gap > 16.0 else 8.0
    above_x_pad_r = 24.0 if max_above_gap > 16.0 else 8.0
    above_y_lim = max(36.0, max_above_gap + 10.0)
    for block in get_page_context(page).text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            max_sz = max((float(s.get("size", 0.0)) for s in spans), default=0.0)
            is_exercise_line = bool(_EXERCISE_PROSE_RE.match(raw)) and (
                max_sz >= profile.body_size - 1.0
            )
            if _CAPTION_START_RE.match(raw) or _EXERCISE_NUM_ONLY_RE.match(raw) or is_exercise_line:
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
            right_of_art = (
                line_r.x0 >= art.x1 - 16.0
                and line_r.x0 <= art.x1 + 24.0
                and line_r.y1 >= art.y0 - 4.0
                and line_r.y0 <= art.y1 + 4.0
            )
            # Body/prose above the plot: skip (unless panel, left_of_oy, or an in-figure annotation/axis label sitting inside art's X span).
            above_art = line_r.y1 <= art.y0 + 2 and line_r.y0 < art.y0 - 2
            blocked_above = False
            if above_art and prose_obstacles:
                corridor = pymupdf.Rect(line_r.x0, line_r.y1, line_r.x1, art.y0)
                blocked_above = _corridor_blocked(corridor, prose_obstacles)
            if above_art and not is_panel and not left_of_oy:
                in_art_x = (
                    line_r.x0 >= art.x0 - above_x_pad_l
                    and line_r.x1 <= art.x1 + above_x_pad_r
                )
                is_short_annotation = (
                    in_art_x
                    and not blocked_above
                    and len(raw) <= 28
                    and line_r.y0 >= art.y0 - max_above_gap
                )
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
                and line_r.y1 >= art.y0 - above_y_lim
            )
            if (under_ox or left_of_oy) and near_art and len(raw) <= 48:
                u |= line_r
                continue
            if right_of_art and len(raw) <= 56 and line_r.width <= 185.0:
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
                    in_art_x = (
                        r.x0 >= art.x0 - above_x_pad_l
                        and r.x1 <= art.x1 + above_x_pad_r
                    )
                    if not left_of_oy and not (
                        in_art_x
                        and not blocked_above
                        and r.y0 >= art.y0 - max_above_gap
                        and len(span.get("text", "")) <= 28
                    ) and not (
                        r.x1 <= art.x0 + 30 and r.width <= 24 and len(span.get("text", "")) <= 4
                    ):
                        continue
                    if r.y1 < art.y0 - above_y_lim:
                        continue
                elif r.y1 < art.y0 - above_y_lim:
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
    for block in get_page_context(page).text_dict.get("blocks", []):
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
    for block in get_page_context(page).text_dict.get("blocks", []):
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
            if _CAPTION_START_RE.match(raw) or _EXERCISE_NUM_ONLY_RE.match(raw) or _EXERCISE_PROSE_RE.match(raw):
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
    for key in [k for k in _BOOK_TYPO_CACHE if k[1] == doc_id]:
        _BOOK_TYPO_CACHE.pop(key, None)
    evict_doc_context_cache(doc)


def _caption_visual_top(page: pymupdf.Page, caption: pymupdf.Rect) -> float:
    """Include math numerators/superscripts belonging to the caption line that rise above caption.y0."""
    top = caption.y0
    ctx = get_page_context(page)
    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = _normalize_caption_text("".join(s.get("text", "") for s in spans))
            if not raw:
                continue
            lr = pymupdf.Rect(line["bbox"])
            if lr.height > 16.0 or lr.width > 80.0:
                continue
            if lr.x1 < caption.x0 - 4.0 or lr.x0 > caption.x1 + 120.0:
                continue
            if caption.y0 - 12.0 <= lr.y0 < top and caption.y0 - 1.0 <= lr.y1 <= caption.y1 + 4.0:
                top = lr.y0
    return top


def _find_standalone_raster_for_art(
    page: pymupdf.Page,
    art_rect: pymupdf.Rect,
    caption: pymupdf.Rect,
    panel_labels: list[tuple[pymupdf.Rect, str]],
) -> tuple[int, pymupdf.Rect, int, int] | None:
    """Return (xref, image_rect, native_w, native_h) when art_rect is a self-contained
    embedded raster figure with no surrounding vector artwork, panel labels, or overlaid PDF text."""
    ctx = get_page_context(page)
    matched: tuple[int, pymupdf.Rect, int, int] | None = None
    for im in ctx.image_info:
        xref = int(im.get("xref") or 0)
        if xref <= 0:
            continue
        im_w = int(im.get("width") or 0)
        im_h = int(im.get("height") or 0)
        if im_w < 200 or im_h < 150:
            continue
        ibbox = im.get("bbox")
        if not ibbox:
            continue
        ir = pymupdf.Rect(ibbox)
        if (
            abs(ir.x0 - art_rect.x0) <= 4.0
            and abs(ir.y0 - art_rect.y0) <= 4.0
            and abs(ir.x1 - art_rect.x1) <= 4.0
            and abs(ir.y1 - art_rect.y1) <= 4.0
        ):
            matched = (xref, ir, im_w, im_h)
            break
    if matched is None:
        return None

    xref, ir, im_w, im_h = matched
    # Reject if any panel sub-caption ((a)/(b)) sits near the image
    for lr, _ in panel_labels:
        if (
            lr.x1 >= ir.x0 - 20.0
            and lr.x0 <= ir.x1 + 20.0
            and lr.y0 >= ir.y0 - 16.0
            and lr.y0 <= ir.y1 + 28.0
        ):
            return None

    # Reject if non-trivial vector artwork extends outside or frames the raster edge
    page_w = float(page.rect.width)
    obs = ctx.get_extra("obstacles") or {}
    prose_rects = obs.get("prose", [])
    near_zone = pymupdf.Rect(ir.x0 - 18.0, ir.y0 - 18.0, ir.x1 + 18.0, ir.y1 + 18.0)
    inner_zone = pymupdf.Rect(ir.x0 - 3.0, ir.y0 - 3.0, ir.x1 + 3.0, ir.y1 + 3.0)
    strict_inner = pymupdf.Rect(ir.x0 + 0.5, ir.y0 + 0.5, ir.x1 - 0.5, ir.y1 - 0.5)
    for d in ctx.drawings:
        r = d.get("rect")
        if not r or _is_callout_frame(d) or _is_non_diagram_box_or_bar(d, page_w, prose_rects):
            continue
        dr = pymupdf.Rect(r)
        if max(dr.width, dr.height) < 8.0:
            continue
        if not dr.intersects(near_zone):
            continue
        # Preserve stroked vector frames drawn along or slightly outside the raster edge
        zone = strict_inner if d.get("color") is not None else inner_zone
        if (
            dr.x0 >= zone.x0
            and dr.y0 >= zone.y0
            and dr.x1 <= zone.x1
            and dr.y1 <= zone.y1
        ):
            continue
        return None

    # Reject if PDF text is overlaid inside the raster (needs page render to keep text)
    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            lr = pymupdf.Rect(line["bbox"])
            if lr == caption:
                continue
            cx = (lr.x0 + lr.x1) * 0.5
            cy = (lr.y0 + lr.y1) * 0.5
            if ir.x0 <= cx <= ir.x1 and ir.y0 <= cy <= ir.y1:
                raw = _normalize_caption_text(
                    "".join(s.get("text", "") for s in (line.get("spans") or []))
                )
                if raw:
                    return None

    return xref, ir, im_w, im_h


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
            gap = art_rect.x0 - other.x1
            bound = (other.x1 + art_rect.x0) * 0.5 if gap <= 40.0 else (other.x1 + 6.0)
            sib_x_min = max(sib_x_min, bound)
        elif other.x0 >= art_rect.x1 - 2.0:
            gap = other.x0 - art_rect.x1
            bound = (art_rect.x1 + other.x0) * 0.5 if gap <= 40.0 else min((art_rect.x1 + other.x0) * 0.5, art_rect.x1 + 24.0)
            sib_x_max = min(sib_x_max, bound)

    u = _expand_for_labels(
        page,
        art_rect,
        caption,
        prose_obstacles=obstacles.get("prose", []),
        x_bounds=(sib_x_min, sib_x_max),
        max_above_gap=32.0 if mode != "unlabeled" else 16.0,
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
        cap_top = _caption_visual_top(page, caption)
        bottom = min(bottom, cap_top - 2.0)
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


def _find_code_block_art_above_caption(
    page: pymupdf.Page,
    cap: pymupdf.Rect,
    obstacles: dict[str, list[pymupdf.Rect]],
) -> pymupdf.Rect | None:
    """Detect code/monospace-only figures (e.g. pseudocode, PGP blocks) sitting cleanly above a Figure caption."""
    ctx = get_page_context(page)
    blockers = (
        obstacles.get("prose", [])
        + obstacles.get("tables", [])
        + obstacles.get("callouts", [])
        + [c for c in obstacles.get("captions", []) if c != cap]
    )
    y_ceil = 55.0
    for obs in blockers:
        if obs.y1 <= cap.y0 - 2.0 and obs.x1 > cap.x0 - 20.0 and obs.x0 < cap.x1 + 160.0:
            y_ceil = max(y_ceil, obs.y1)

    mono_rects: list[pymupdf.Rect] = []
    other_rects: list[pymupdf.Rect] = []
    for block in ctx.text_dict.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            if not spans:
                continue
            lr = pymupdf.Rect(line["bbox"])
            if lr.y0 < y_ceil - 2.0 or lr.y1 > cap.y0 - 2.0:
                continue
            if any(lr.intersects(obs) for obs in blockers):
                continue
            fonts = " ".join(s.get("font", "") for s in spans)
            if _MONO_CODE_FONT_RE.search(fonts):
                mono_rects.append(lr)
            else:
                other_rects.append(lr)

    if len(mono_rects) < 2:
        return None
    u = pymupdf.Rect(mono_rects[0])
    for r in mono_rects[1:]:
        u |= r
    if u.width < 60.0 or u.height < 18.0:
        return None
    # Include non-prose inline annotations sitting inside the code block's vertical band
    for r in other_rects:
        if r.y0 >= u.y0 - 14.0 and r.y1 <= u.y1 + 14.0 and r.x1 >= u.x0 - 80.0 and r.x0 <= u.x1 + 80.0:
            u |= r
    return u


def _compute_page_figure_clips(
    page: pymupdf.Page,
) -> dict[str, tuple[pymupdf.Rect, str]]:
    """Compute and cache 2D ray-probed (clip_rect, probe_mode) for all FIGURE captions on page."""
    ctx = get_page_context(page)
    doc_name = getattr(page.parent, "name", "") or ""
    cache_key = (doc_name, id(page.parent), page.number)
    cached_in_ctx = ctx.get_extra("page_clips")
    if cached_in_ctx is not None and cache_key in _PAGE_CLIPS_CACHE:
        return cached_in_ctx

    captions = find_figure_captions_on_page(page)
    if not captions:
        _PAGE_CLIPS_CACHE[cache_key] = {}
        ctx.set_extra("page_clips", {})
        return {}

    obstacles = _build_page_obstacles(page)
    prims = ctx.get_extra("art_prims_fig")
    if prims is None:
        prims = _collect_artwork_primitives(page, obstacles, skip_tinted_panels=False)
        ctx.set_extra("art_prims_fig", prims)
    clusters = ctx.get_extra("art_clusters_fig")
    if clusters is None:
        clusters = _cluster_rects_2d(prims, obstacles, min_height=14.0)
        ctx.set_extra("art_clusters_fig", clusters)
    panel_labels = _collect_panel_labels(page)
    assigned = _assign_clusters_to_captions(page, captions, clusters, obstacles, panel_labels)

    # Monospace code/PGP-only figures (no vector boxes) sitting cleanly above an unclaimed caption
    code_fig_ids: set[str] = set()
    for fid, cap in captions.items():
        if fid in assigned:
            continue
        code_rect = _find_code_block_art_above_caption(page, cap, obstacles)
        if code_rect is not None:
            assigned[fid] = (code_rect, "up")
            code_fig_ids.add(fid)
    ctx.set_extra("code_fig_ids", code_fig_ids)

    results: dict[str, tuple[pymupdf.Rect, str]] = {}
    standalone_rasters: dict[str, tuple[int, pymupdf.Rect, int, int]] = {}
    for fid, (art_rect, mode) in assigned.items():
        sr = _find_standalone_raster_for_art(page, art_rect, captions[fid], panel_labels)
        if sr is not None:
            xref, im_rect, native_w, native_h = sr
            standalone_rasters[fid] = (xref, im_rect, native_w, native_h)
            results[fid] = (im_rect, mode)
            continue
        sibs = [other_art for other_fid, (other_art, _) in assigned.items() if other_fid != fid]
        clip = _finalize_clip_from_art(
            page, art_rect, captions[fid], mode, obstacles, panel_labels, sibling_arts=sibs
        )
        if clip is not None:
            results[fid] = (clip, mode)

    ctx.set_extra("standalone_rasters", standalone_rasters)

    # Keep cache bounded
    if len(_PAGE_CLIPS_CACHE) > 256:
        _PAGE_CLIPS_CACHE.clear()
    _PAGE_CLIPS_CACHE[cache_key] = results
    ctx.set_extra("page_clips", results)
    return results


def _extract_unlabeled_vector_clips(
    page: pymupdf.Page,
    claimed_rects: list[pymupdf.Rect],
    obstacles: dict[str, list[pymupdf.Rect]] | None = None,
    panel_labels: list[tuple[pymupdf.Rect, str]] | None = None,
) -> list[pymupdf.Rect]:
    """Find 2D vector graph clusters on page not claimed by any FIGURE caption or raster."""
    ctx = get_page_context(page)
    use_default_obs = obstacles is None
    obs = obstacles if obstacles is not None else _build_page_obstacles(page)
    panels = panel_labels if panel_labels is not None else _collect_panel_labels(page)

    if use_default_obs and ctx.get_extra("art_clusters") is not None:
        clusters = ctx.get_extra("art_clusters")
    else:
        prims = _collect_artwork_primitives(page, obs)
        clusters = _cluster_rects_2d(prims, obs)
        if use_default_obs:
            ctx.set_extra("art_prims", prims)
            ctx.set_extra("art_clusters", clusters)

    raster_rects = [
        pymupdf.Rect(im["bbox"])
        for im in ctx.image_info
        if im.get("bbox")
        and pymupdf.Rect(im["bbox"]).width < page.rect.width * 0.92
    ]

    axis_rects = [
        pymupdf.Rect(d["rect"])
        for d in ctx.drawings
        if d.get("rect")
        and not _is_callout_frame(d)
        and max(
            float(d["rect"][2]) - float(d["rect"][0]),
            float(d["rect"][3]) - float(d["rect"][1]),
        )
        >= 24.0
    ]

    unclaimed: list[pymupdf.Rect] = []
    prose_obs = obs.get("prose", [])
    callout_obs = obs.get("callouts", [])
    for cl in clusters:
        if cl.width < 32.0 or cl.height < 24.0:
            continue
        if any(cl.intersects(cr) for cr in claimed_rects):
            continue
        if any(cl.intersects(rr) for rr in raster_rects):
            continue
        if any(cl.intersects(co) for co in callout_obs):
            continue

        # Reject clusters dominated by inline math radicals or prose (e.g. sqrt(x) inside Example 3)
        cl_area = max(cl.width * cl.height, 1.0)
        prose_overlap = sum((cl & pr).get_area() for pr in prose_obs if cl.intersects(pr))
        if prose_overlap > 0.15 * cl_area:
            continue

        # Require at least one curve/diagonal OR perpendicular x+y axes (not banner horizontal rules)
        if not _rect_has_curves(page, cl):
            has_h_axis = False
            has_v_axis = False
            for d in ctx.drawings:
                dr = d.get("rect")
                if not dr or _is_callout_frame(d) or _is_decorative_box_or_bar(d, page.rect.width):
                    continue
                drr = pymupdf.Rect(dr)
                if not drr.intersects(cl):
                    continue
                if drr.width >= 24.0 and drr.height <= 3.0:
                    has_h_axis = True
                elif drr.height >= 24.0 and drr.width <= 3.0:
                    has_v_axis = True
            if not (has_h_axis and has_v_axis):
                continue

        # Reject text-heavy non-graph regions (PS boxes, theorem/bio boxes, section banners)
        inner_txt = page.get_text("text", clip=cl) or ""
        if re.search(r"\b(?:Theorem|Exercises|The Derivative as a Function)\b", inner_txt):
            continue
        if inner_txt.lstrip().startswith("PS\n") or inner_txt.lstrip().startswith("PS "):
            continue
        unclaimed.append(cl)

    if not unclaimed:
        return []

    # Deduplicate nested/heavily-overlapping clusters (e.g., curves inside their own axes bbox)
    deduped: list[pymupdf.Rect] = []
    for cl in sorted(unclaimed, key=lambda r: r.get_area(), reverse=True):
        cl_area = max(cl.get_area(), 1.0)
        if any(((cl & kept).get_area() / cl_area) >= 0.80 for kept in deduped):
            continue
        deduped.append(cl)
    unclaimed = deduped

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

    ctx = get_page_context(page)
    drawings = ctx.drawings
    # Do not grow upward into a red tip box sitting *above* the figure.
    # Ignore side-margin tip boxes that only overlap the figure vertically.
    callout_ceiling = (panels[0].y0 - 8) if panels else (caption.y0 - 100)
    callout_bottom = None
    for item in drawings:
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
                    for it in drawings
                    if it.get("rect") and not _is_callout_frame(it)
                    and (pymupdf.Rect(it["rect"]).width * pymupdf.Rect(it["rect"]).height >= 120 or max(pymupdf.Rect(it["rect"]).width, pymupdf.Rect(it["rect"]).height) >= 24)
                )
                if has_art_below:
                    y_top = max(y_top, pr.y1 + 2)
    bands: list[pymupdf.Rect] = []
    for item in drawings:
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


def _render_standalone_raster_png(
    page: pymupdf.Page,
    im_rect: pymupdf.Rect,
    native_w: int,
    native_h: int,
    out_png: str,
    base_zoom: float = 2.5,
    max_zoom: float = 5.0,
) -> None:
    """Render a standalone embedded raster tightly at adaptive native zoom so PDF
    colorspaces (CMYK/Separation/ICC), SMasks, Decode arrays, and rotations render accurately."""
    zx = float(native_w) / max(float(im_rect.width), 1.0)
    zy = float(native_h) / max(float(im_rect.height), 1.0)
    eff_zoom = min(max_zoom, max(base_zoom, zx, zy))
    tight_rect = pymupdf.Rect(im_rect)
    if tight_rect.width >= 20.5 and tight_rect.height >= 20.5:
        tight_rect = pymupdf.Rect(
            tight_rect.x0 + 0.25,
            tight_rect.y0 + 0.25,
            tight_rect.x1 - 0.25,
            tight_rect.y1 - 0.25,
        )
    tight_rect &= page.rect
    if tight_rect.is_empty or tight_rect.width < 4.0 or tight_rect.height < 4.0:
        tight_rect = im_rect & page.rect
    try:
        from vector_bbox_crop import DEFAULT_MARGIN
    except Exception:
        DEFAULT_MARGIN = 24
    render_and_polish_png(
        page,
        tight_rect,
        out_png,
        zoom=eff_zoom,
        margin=DEFAULT_MARGIN,
        prefer_bottom_band=False,
        run_trim_repair=False,
        compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
    )


def _render_clip(
    page: pymupdf.Page,
    clip: pymupdf.Rect,
    out_path: str,
    zoom: float = 2.5,
    run_trim_repair: bool = True,
) -> None:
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
        run_trim_repair=run_trim_repair,
        compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
    )


def _find_raster_near_caption(
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    used_xrefs: set[int],
) -> tuple[int, pymupdf.Rect, int, int] | None:
    """Return (xref, bbox_rect, native_w, native_h) for the best unused raster near caption."""
    imgs = [
        im
        for im in get_page_context(page).image_info
        if im["width"] > 60 and im["height"] > 40 and im["xref"] not in used_xrefs and im.get("bbox")
    ]
    cands = [im for im in imgs if im["bbox"][3] <= caption.y0 + 40]
    if not cands:
        cands = imgs
    if not cands:
        return None
    best = max(cands, key=lambda im: (im["width"] * im["height"], -abs(im["bbox"][3] - caption.y0)))
    return int(best["xref"]), pymupdf.Rect(best["bbox"]), int(best["width"]), int(best["height"])


def _extract_raster_near_caption(
    doc: pymupdf.Document,
    page: pymupdf.Page,
    caption: pymupdf.Rect,
    used_xrefs: set[int],
) -> tuple[bytes, str, int] | None:
    imgs = [
        im
        for im in get_page_context(page).image_info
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


def _section_has_min_text(
    doc: pymupdf.Document,
    start_p: int,
    end_p: int,
    min_chars: int = 80,
) -> bool:
    """Fast check matching pdf_text_extractor's 80-char threshold for skipping empty divider pages."""
    total = 0
    for pno in range(start_p, end_p):
        total += len((doc[pno].get_text("text", flags=0) or "").strip())
        if total >= min_chars:
            return True
    return False


def build_page_section_map(
    doc: pymupdf.Document,
    raw_dir: str | None = None,
) -> dict[int, str]:
    """Map 0-based page index -> section key aligned 1-to-1 with raw/<book>/*.md (or TOC slugs).

    Returns an empty dict when the PDF has fewer than 2 usable TOC sections.
    """
    try:
        from pdf_text_extractor import get_chapter_ranges_from_toc, slugify
    except Exception:
        return {}

    ranges = get_chapter_ranges_from_toc(doc)
    active: list[tuple[str, int, int]] = []
    for title, start_p, end_p in ranges:
        lower_t = title.lower()
        if any(k in lower_t for k in ("cover", "copyright", "table of contents", "colophon")):
            continue
        active.append((title, start_p, end_p))
    if len(active) < 2:
        return {}

    # Match against existing raw/<book>/*.md stems in ascending order so duplicate TOC titles
    # (e.g. multiple "Summary" / "Exercises" sections) map to distinct files instead of collapsing.
    raw_by_slug: dict[str, list[str]] = {}
    if raw_dir and os.path.isdir(raw_dir):
        for fname in sorted(os.listdir(raw_dir)):
            if not fname.endswith(".md") or fname.endswith("_VI.md"):
                continue
            stem = os.path.splitext(fname)[0]
            no_prefix = re.sub(r"^\d+_", "", stem)
            raw_by_slug.setdefault(no_prefix.lower(), []).append(stem)

    page_map: dict[int, str] = {}
    total_pages = len(doc)
    first_start = active[0][1]
    last_end = active[-1][2]
    # Pre-fill every page deterministically so filtered front/back matter (e.g. TOC or Colophon)
    # never leaves holes or maps a trailing Colophon into 00_Front_Matter.
    mid_page = total_pages // 2
    for pno in range(total_pages):
        page_map[pno] = "00_Front_Matter" if pno < first_start or pno < mid_page else "99_Back_Matter"
    file_idx = 0
    for title, start_p, end_p in active:
        slug = slugify(title)
        cands = raw_by_slug.get(slug.lower())
        if cands:
            sec_key = cands.pop(0)
            file_idx += 1
        elif _section_has_min_text(doc, start_p, end_p, min_chars=80):
            sec_key = f"{file_idx:02d}_{slug}"
            file_idx += 1
        else:
            # Short divider page (<80 chars) skipped by pdf_text_extractor: do not shift file_idx
            sec_key = f"00_{slug}"
        for pno in range(start_p, end_p):
            page_map[pno] = sec_key
    for pno in range(last_end, total_pages):
        page_map[pno] = "99_Back_Matter"
    return page_map


def resolve_figure_layout(
    scanned_caps: list[tuple[int, dict[str, pymupdf.Rect]]],
    page_sections: dict[int, str],
    requested_layout: str = "auto",
) -> str:
    """Resolve effective output layout ('flat' or 'per-section')."""
    if requested_layout == "flat":
        return "flat"
    if len(set(page_sections.values())) < 2:
        return "flat"
    if requested_layout == "per-section":
        return "per-section"

    # Auto-detect section-reset numbering (e.g. Stewart: FIGURE 1..N per section)
    total_caps = 0
    fid_sections: dict[str, set[str]] = {}
    for pno, caps in scanned_caps:
        sec = page_sections.get(pno, "00_Front_Matter")
        for fid in caps:
            total_caps += 1
            fid_sections.setdefault(fid, set()).add(sec)

    unique_fids = len(fid_sections)
    if unique_fids == 0:
        return "flat"
    dup_ratio = float(total_caps) / float(unique_fids)
    cross_section_dups = sum(1 for secs in fid_sections.values() if len(secs) >= 2)
    if dup_ratio >= 1.5 or cross_section_dups >= 3:
        return "per-section"
    return "flat"


def _figure_output_spec(
    images_dir: str,
    section_key: str | None,
    file_stem: str,
    ext: str,
    item_id: str,
) -> tuple[str, str, str]:
    """Return (manifest_key, posix_rel_file, abs_out_path) and ensure parent dir exists."""
    fname = f"{file_stem}.{ext}"
    if section_key:
        sec_dir = os.path.join(images_dir, section_key)
        os.makedirs(sec_dir, exist_ok=True)
        return (
            f"{section_key}/{item_id}",
            f"{section_key}/{fname}",
            os.path.join(sec_dir, fname),
        )
    return item_id, fname, os.path.join(images_dir, fname)


def _process_figure_page_batch(args: tuple) -> list[dict]:
    """Worker entrypoint: process a batch of (pno, section_key, owned_caps) deterministically."""
    (
        pdf_path,
        page_jobs,
        images_dir,
        zoom,
        force,
        debug_overlay,
        include_unlabeled,
        use_cache,
    ) = args
    doc = get_worker_doc(pdf_path)
    attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))

    batch_out: list[dict] = []
    for pno, section_key, cap_tuples in page_jobs:
        page = doc[pno]
        ctx = get_page_context(page)
        page_caps = [
            (fid, pymupdf.Rect(cb), file_stem, item_id)
            for fid, cb, file_stem, item_id in cap_tuples
        ]
        text_only_figs = detect_text_only_framed_figures(page) if page_caps else {}
        page_clips = _compute_page_figure_clips(page) if page_caps else {}
        code_fig_ids: set[str] = ctx.get_extra("code_fig_ids") or set()
        standalone_rasters: dict[str, tuple[int, pymupdf.Rect, int, int]] = (
            ctx.get_extra("standalone_rasters") or {}
        )
        overlay_items: list[tuple[str, pymupdf.Rect | None, pymupdf.Rect | None, str]] = []
        claimed_on_page: list[pymupdf.Rect] = []
        extracted_items: list[tuple[str, str, dict]] = []
        text_figure_items: list[tuple[str, dict]] = []
        clip_used_xrefs: list[int] = []
        pending_fallbacks: list[tuple[str, tuple[float, float, float, float], str, str]] = []

        for fid, caption, file_stem, item_id in sorted(page_caps, key=lambda x: x[1].y0):
            fig_num = fid.replace(".", "-")
            key, rel_png, out_png = _figure_output_spec(
                images_dir, section_key, file_stem, "png", item_id
            )

            if fid in text_only_figs:
                tf_info = text_only_figs[fid]
                claimed_on_page.append(pymupdf.Rect(tf_info["frame_bbox"]))
                if force:
                    for stale in (out_png, os.path.splitext(out_png)[0] + ".clip_issues.json"):
                        if os.path.isfile(stale):
                            try:
                                os.remove(stale)
                            except OSError:
                                pass
                text_figure_items.append((key, tf_info))
                continue

            probe_mode = "up"
            clip: pymupdf.Rect | None = None
            if fid in page_clips:
                clip, probe_mode = page_clips[fid]
            else:
                clip = _union_drawing_bbox(page, caption)

            if clip is not None:
                claimed_on_page.append(clip)
                if fid in standalone_rasters:
                    sr_xref, sr_rect, sr_w, sr_h = standalone_rasters[fid]
                    if force or not os.path.exists(out_png):
                        _render_standalone_raster_png(
                            page,
                            sr_rect,
                            sr_w,
                            sr_h,
                            out_png,
                            base_zoom=zoom,
                        )
                    probe_mode = "standalone_raster"
                    clip_used_xrefs.append(sr_xref)
                else:
                    if force or not os.path.exists(out_png):
                        _render_clip(
                            page,
                            clip,
                            out_png,
                            zoom=zoom,
                            run_trim_repair=(fid not in code_fig_ids),
                        )
                    for im in ctx.image_info:
                        xref = int(im.get("xref") or 0)
                        ibbox = im.get("bbox")
                        if xref > 0 and ibbox and pymupdf.Rect(ibbox).intersects(clip):
                            clip_used_xrefs.append(xref)
                detail = {
                    "file": rel_png,
                    "page": pno + 1,
                    "caption_bbox": [round(v, 2) for v in caption],
                    "clip_bbox": [round(v, 2) for v in clip],
                    "probe": probe_mode,
                }
                if section_key:
                    detail["section"] = section_key
                    detail["fig_id"] = fig_num
                extracted_items.append((key, rel_png, detail))
                overlay_items.append((fid, caption, clip, probe_mode))
            else:
                pending_fallbacks.append(
                    (fid, (caption.x0, caption.y0, caption.x1, caption.y1), file_stem, item_id)
                )

        if include_unlabeled and not pending_fallbacks:
            unlabeled_clips = _extract_unlabeled_vector_clips(page, claimed_on_page)
            for idx, uclip in enumerate(unlabeled_clips, 1):
                u_stem = f"vec_p{pno + 1:04d}_i{idx:03d}"
                ukey, urel, uout = _figure_output_spec(
                    images_dir, section_key, u_stem, "png", u_stem
                )
                if force or not os.path.exists(uout):
                    _render_clip(page, uclip, uout, zoom=zoom)
                detail = {
                    "file": urel,
                    "page": pno + 1,
                    "caption_bbox": None,
                    "clip_bbox": [round(v, 2) for v in uclip],
                    "probe": "unlabeled_vector",
                }
                if section_key:
                    detail["section"] = section_key
                    detail["fig_id"] = u_stem
                extracted_items.append((ukey, urel, detail))
                overlay_items.append((ukey, None, uclip, "unlabeled_vector"))

        if debug_overlay and overlay_items and not pending_fallbacks:
            _save_debug_overlay(
                page,
                os.path.join(images_dir, f"debug_p{pno + 1:04d}.png"),
                overlay_items,
            )

        batch_out.append(
            {
                "pno": pno,
                "section_key": section_key,
                "extracted_items": extracted_items,
                "text_figure_items": text_figure_items,
                "clip_used_xrefs": clip_used_xrefs,
                "pending_fallbacks": pending_fallbacks,
                "claimed_on_page": [(r.x0, r.y0, r.x1, r.y1) for r in claimed_on_page],
                "overlay_items": [
                    (
                        fid,
                        (cap.x0, cap.y0, cap.x1, cap.y1) if cap is not None else None,
                        (cl.x0, cl.y0, cl.x1, cl.y1) if cl is not None else None,
                        prb,
                    )
                    for fid, cap, cl, prb in overlay_items
                ],
            }
        )
    return batch_out


def _resolve_caption_fallback(
    doc: pymupdf.Document,
    page: pymupdf.Page,
    pno: int,
    fid: str,
    caption: pymupdf.Rect,
    images_dir: str,
    zoom: float,
    force: bool,
    used_xrefs: set[int],
    claimed_on_page: list[pymupdf.Rect],
    extracted: dict[str, str],
    details_out: dict[str, dict] | None,
    overlay_items: list[tuple[str, pymupdf.Rect | None, pymupdf.Rect | None, str]],
    section_key: str | None = None,
    file_stem: str | None = None,
    item_id: str | None = None,
) -> None:
    fig_num = fid.replace(".", "-")
    stem = file_stem or f"fig_{fid}"
    iid = item_id or fig_num
    key, rel_png, out_png = _figure_output_spec(images_dir, section_key, stem, "png", iid)

    raster_info = _find_raster_near_caption(page, caption, used_xrefs)
    if raster_info is not None:
        xref, im_rect, native_w, native_h = raster_info
        im_clamped = im_rect & page.rect
        if not im_clamped.is_empty and im_clamped.width >= 10.0 and im_clamped.height >= 10.0:
            used_xrefs.add(xref)
            claimed_on_page.append(im_clamped)
            if force or not os.path.exists(out_png):
                _render_standalone_raster_png(
                    page,
                    im_clamped,
                    native_w,
                    native_h,
                    out_png,
                    base_zoom=zoom,
                )
            extracted[key] = rel_png
            if details_out is not None:
                det = {
                    "file": rel_png,
                    "page": pno + 1,
                    "caption_bbox": [round(v, 2) for v in caption],
                    "clip_bbox": [round(v, 2) for v in im_clamped],
                    "probe": "raster_fallback",
                }
                if section_key:
                    det["section"] = section_key
                    det["fig_id"] = fig_num
                details_out[key] = det
            overlay_items.append((fid, caption, im_clamped, "raster_fallback"))
            return

    raster = _extract_raster_near_caption(doc, page, caption, used_xrefs)
    if raster is None:
        band = pymupdf.Rect(
            max(page.rect.x0 + 10, caption.x0 - 80),
            max(page.rect.y0 + 20, caption.y0 - 220),
            min(page.rect.x1 - 10, caption.x1 + 280),
            caption.y1 + 2,
        )
        claimed_on_page.append(band)
        if force or not os.path.exists(out_png):
            _render_clip(page, band, out_png, zoom=zoom)
        extracted[key] = rel_png
        if details_out is not None:
            det = {
                "file": rel_png,
                "page": pno + 1,
                "caption_bbox": [round(v, 2) for v in caption],
                "clip_bbox": [round(v, 2) for v in band],
                "probe": "band_fallback",
            }
            if section_key:
                det["section"] = section_key
                det["fig_id"] = fig_num
            details_out[key] = det
        overlay_items.append((fid, caption, band, "band_fallback"))
        return

    data, ext, xref = raster
    used_xrefs.add(xref)
    key, rel_path, out_path = _figure_output_spec(images_dir, section_key, stem, ext, iid)
    if force or not os.path.exists(out_path):
        try:
            from vector_bbox_crop import DEFAULT_MARGIN
        except Exception:
            DEFAULT_MARGIN = 24
        polish_raster_bytes_and_save(
            data,
            out_path,
            margin=DEFAULT_MARGIN,
            prefer_bottom_band=False,
            compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
        )
    extracted[key] = rel_path
    if details_out is not None:
        det = {
            "file": rel_path,
            "page": pno + 1,
            "caption_bbox": [round(v, 2) for v in caption],
            "clip_bbox": None,
            "probe": "raster_fallback",
        }
        if section_key:
            det["section"] = section_key
            det["fig_id"] = fig_num
        details_out[key] = det
    overlay_items.append((fid, caption, None, "raster_fallback"))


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
    workers: int | None = None,
    use_cache: bool = True,
    text_figures_out: dict[str, dict] | None = None,
    layout: str = "auto",
    raw_dir: str | None = None,
    layout_out: dict[str, str] | None = None,
    embedded_fallback: str = "auto",
) -> dict[str, str]:
    doc = pymupdf.open(pdf_path)
    try:
        attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
        end = page_end if page_end is not None else content_page_limit(doc, use_cache=use_cache)
        end = min(end, len(doc))
        os.makedirs(images_dir, exist_ok=True)
        extracted: dict[str, str] = {}
        used_xrefs: set[int] = set()

        # Pre-scan captions in strict ascending page order to detect layout & lock ownership
        scanned_caps: list[tuple[int, dict[str, pymupdf.Rect]]] = []
        for pno in range(max(0, page_start), end):
            scanned_caps.append((pno, find_figure_captions_on_page(doc[pno])))

        # Additive fallback for captionless PDFs (e.g. Educative/Word exports with 0 Figure N labels).
        # Never triggers on books with >= 1 Figure caption or when caller explicitly requests include_unlabeled vector graphs.
        if (
            embedded_fallback == "auto"
            and not include_unlabeled
            and not any(caps for _, caps in scanned_caps)
        ):
            from extract_all_embedded_images import extract_all_embedded_images

            page_sections = build_page_section_map(doc, raw_dir=raw_dir)
            if layout_out is not None:
                layout_out["layout"] = "embedded-fallback"
            records = extract_all_embedded_images(
                pdf_path,
                images_dir,
                page_start=max(0, page_start),
                page_end=end,
                min_width=40,
                min_height=40,
                mode="render",
                zoom=max(zoom, 2.5),
                pad=4.0,
                dedupe_xref=True,
                force=force,
                workers=workers,
                write_manifest_file=False,
            )
            for rec in records:
                fname = rec["file"]
                key = os.path.splitext(fname)[0]
                extracted[key] = fname
                if details_out is not None:
                    p_idx = int(rec["page"]) - 1
                    det = {
                        "file": fname,
                        "page": rec["page"],
                        "caption_bbox": None,
                        "clip_bbox": rec.get("clip_bbox"),
                        "bbox": rec.get("bbox"),
                        "xref": rec.get("xref"),
                        "probe": "embedded_fallback",
                    }
                    if p_idx in page_sections:
                        det["section"] = page_sections[p_idx]
                    details_out[key] = det
            return extracted

        page_sections = build_page_section_map(doc, raw_dir=raw_dir) if layout != "flat" else {}
        effective_layout = resolve_figure_layout(scanned_caps, page_sections, requested_layout=layout)
        if layout_out is not None:
            layout_out["layout"] = effective_layout

        work_jobs: list[
            tuple[int, str | None, list[tuple[str, tuple[float, float, float, float], str, str]]]
        ] = []
        if effective_layout == "per-section":
            seen_in_section: set[tuple[str, str]] = set()
            for pno, caps in scanned_caps:
                sec_key = page_sections.get(pno, "00_Front_Matter")
                owned: list[tuple[str, tuple[float, float, float, float], str, str]] = []
                for fid, cap in caps.items():
                    fig_num = fid.replace(".", "-")
                    if (sec_key, fid) not in seen_in_section:
                        seen_in_section.add((sec_key, fid))
                        file_stem = f"fig_{fid}"
                        item_id = fig_num
                    else:
                        file_stem = f"fig_{fid}__p{pno + 1:04d}"
                        item_id = f"{fig_num}__p{pno + 1:04d}"
                    owned.append((fid, (cap.x0, cap.y0, cap.x1, cap.y1), file_stem, item_id))
                if owned or include_unlabeled:
                    work_jobs.append((pno, sec_key, owned))
        else:
            seen_fids: set[str] = set()
            for pno, caps in scanned_caps:
                owned = []
                for fid, cap in caps.items():
                    if fid in seen_fids:
                        continue
                    seen_fids.add(fid)
                    owned.append((fid, (cap.x0, cap.y0, cap.x1, cap.y1), f"fig_{fid}", fid.replace(".", "-")))
                if owned or include_unlabeled:
                    work_jobs.append((pno, None, owned))

        eff_workers = resolve_workers(len(work_jobs), workers=workers)
        if eff_workers <= 1 or len(work_jobs) <= 1:
            for pno, section_key, cap_tuples in work_jobs:
                page = doc[pno]
                ctx = get_page_context(page)
                page_caps = [
                    (fid, pymupdf.Rect(cb), file_stem, item_id)
                    for fid, cb, file_stem, item_id in cap_tuples
                ]
                text_only_figs = detect_text_only_framed_figures(page) if page_caps else {}
                page_clips = _compute_page_figure_clips(page) if page_caps else {}
                code_fig_ids = ctx.get_extra("code_fig_ids") or set()
                standalone_rasters = ctx.get_extra("standalone_rasters") or {}
                overlay_items: list[tuple[str, pymupdf.Rect | None, pymupdf.Rect | None, str]] = []
                claimed_on_page: list[pymupdf.Rect] = []

                for fid, caption, file_stem, item_id in sorted(page_caps, key=lambda x: x[1].y0):
                    fig_num = fid.replace(".", "-")
                    key, rel_png, out_png = _figure_output_spec(
                        images_dir, section_key, file_stem, "png", item_id
                    )

                    if fid in text_only_figs:
                        tf_info = text_only_figs[fid]
                        claimed_on_page.append(pymupdf.Rect(tf_info["frame_bbox"]))
                        if force:
                            for stale in (
                                out_png,
                                os.path.splitext(out_png)[0] + ".clip_issues.json",
                            ):
                                if os.path.isfile(stale):
                                    try:
                                        os.remove(stale)
                                    except OSError:
                                        pass
                        if text_figures_out is not None:
                            text_figures_out[key] = tf_info
                        continue

                    probe_mode = "up"
                    clip: pymupdf.Rect | None = None
                    if fid in page_clips:
                        clip, probe_mode = page_clips[fid]
                    else:
                        clip = _union_drawing_bbox(page, caption)

                    if clip is not None:
                        claimed_on_page.append(clip)
                        if fid in standalone_rasters:
                            sr_xref, sr_rect, sr_w, sr_h = standalone_rasters[fid]
                            if force or not os.path.exists(out_png):
                                _render_standalone_raster_png(
                                    page,
                                    sr_rect,
                                    sr_w,
                                    sr_h,
                                    out_png,
                                    base_zoom=zoom,
                                )
                            probe_mode = "standalone_raster"
                            used_xrefs.add(sr_xref)
                        else:
                            if force or not os.path.exists(out_png):
                                _render_clip(
                                    page,
                                    clip,
                                    out_png,
                                    zoom=zoom,
                                    run_trim_repair=(fid not in code_fig_ids),
                                )
                            for im in ctx.image_info:
                                xref = int(im.get("xref") or 0)
                                ibbox = im.get("bbox")
                                if xref > 0 and ibbox and pymupdf.Rect(ibbox).intersects(clip):
                                    used_xrefs.add(xref)
                        extracted[key] = rel_png
                        if details_out is not None:
                            det = {
                                "file": rel_png,
                                "page": pno + 1,
                                "caption_bbox": [round(v, 2) for v in caption],
                                "clip_bbox": [round(v, 2) for v in clip],
                                "probe": probe_mode,
                            }
                            if section_key:
                                det["section"] = section_key
                                det["fig_id"] = fig_num
                            details_out[key] = det
                        overlay_items.append((fid, caption, clip, probe_mode))
                        continue

                    _resolve_caption_fallback(
                        doc,
                        page,
                        pno,
                        fid,
                        caption,
                        images_dir,
                        zoom,
                        force,
                        used_xrefs,
                        claimed_on_page,
                        extracted,
                        details_out,
                        overlay_items,
                        section_key=section_key,
                        file_stem=file_stem,
                        item_id=item_id,
                    )

                if include_unlabeled:
                    unlabeled_clips = _extract_unlabeled_vector_clips(page, claimed_on_page)
                    for idx, uclip in enumerate(unlabeled_clips, 1):
                        u_stem = f"vec_p{pno + 1:04d}_i{idx:03d}"
                        ukey, urel, uout = _figure_output_spec(
                            images_dir, section_key, u_stem, "png", u_stem
                        )
                        if force or not os.path.exists(uout):
                            _render_clip(page, uclip, uout, zoom=zoom)
                        extracted[ukey] = urel
                        if details_out is not None:
                            det = {
                                "file": urel,
                                "page": pno + 1,
                                "caption_bbox": None,
                                "clip_bbox": [round(v, 2) for v in uclip],
                                "probe": "unlabeled_vector",
                            }
                            if section_key:
                                det["section"] = section_key
                                det["fig_id"] = u_stem
                            details_out[ukey] = det
                        overlay_items.append((ukey, None, uclip, "unlabeled_vector"))

                if debug_overlay and overlay_items:
                    _save_debug_overlay(
                        page,
                        os.path.join(images_dir, f"debug_p{pno + 1:04d}.png"),
                        overlay_items,
                    )
            return extracted

        # Parallel multi-process execution with deterministic ascending page merge
        n_chunks = min(len(work_jobs), eff_workers * 2)
        base, rem = divmod(len(work_jobs), n_chunks)
        task_args: list[tuple] = []
        idx_cur = 0
        for i in range(n_chunks):
            sz = base + (1 if i < rem else 0)
            chunk = work_jobs[idx_cur : idx_cur + sz]
            idx_cur += sz
            task_args.append(
                (
                    pdf_path,
                    chunk,
                    images_dir,
                    zoom,
                    force,
                    debug_overlay,
                    include_unlabeled,
                    use_cache,
                )
            )

        batch_results = run_page_tasks(task_args, _process_figure_page_batch, workers=eff_workers)
        for batch in batch_results:
            for item in batch:
                pno = item["pno"]
                section_key = item.get("section_key")
                for key, rel_file, detail in item["extracted_items"]:
                    extracted[key] = rel_file
                    if details_out is not None:
                        details_out[key] = detail
                if text_figures_out is not None:
                    for key, tf_info in item.get("text_figure_items", []):
                        text_figures_out[key] = tf_info
                used_xrefs.update(item["clip_used_xrefs"])

                if item["pending_fallbacks"]:
                    page = doc[pno]
                    claimed_on_page = [pymupdf.Rect(r) for r in item["claimed_on_page"]]
                    overlay_items = [
                        (
                            fid,
                            pymupdf.Rect(cap) if cap is not None else None,
                            pymupdf.Rect(cl) if cl is not None else None,
                            prb,
                        )
                        for fid, cap, cl, prb in item["overlay_items"]
                    ]
                    for fid, cap_t, file_stem, item_id in item["pending_fallbacks"]:
                        _resolve_caption_fallback(
                            doc,
                            page,
                            pno,
                            fid,
                            pymupdf.Rect(cap_t),
                            images_dir,
                            zoom,
                            force,
                            used_xrefs,
                            claimed_on_page,
                            extracted,
                            details_out,
                            overlay_items,
                            section_key=section_key,
                            file_stem=file_stem,
                            item_id=item_id,
                        )
                    if include_unlabeled:
                        unlabeled_clips = _extract_unlabeled_vector_clips(page, claimed_on_page)
                        for idx, uclip in enumerate(unlabeled_clips, 1):
                            u_stem = f"vec_p{pno + 1:04d}_i{idx:03d}"
                            ukey, urel, uout = _figure_output_spec(
                                images_dir, section_key, u_stem, "png", u_stem
                            )
                            if force or not os.path.exists(uout):
                                _render_clip(page, uclip, uout, zoom=zoom)
                            extracted[ukey] = urel
                            if details_out is not None:
                                det = {
                                    "file": urel,
                                    "page": pno + 1,
                                    "caption_bbox": None,
                                    "clip_bbox": [round(v, 2) for v in uclip],
                                    "probe": "unlabeled_vector",
                                }
                                if section_key:
                                    det["section"] = section_key
                                    det["fig_id"] = u_stem
                                details_out[ukey] = det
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
    text_figures: dict[str, dict] | None = None,
    layout: str | None = None,
) -> None:
    manifest = os.path.join(images_dir, "figures_manifest.json")
    payload: dict = {"count": len(extracted), "figures": extracted}
    if layout is not None:
        payload["layout"] = layout
    if details is not None:
        payload["details"] = details
    if text_figures:
        payload["text_figures"] = text_figures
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
    parser.add_argument(
        "--layout",
        choices=("auto", "flat", "per-section"),
        default="auto",
        help="Output folder layout: auto-detect section-reset numbering, flat, or per-section",
    )
    parser.add_argument(
        "--raw-dir",
        help="Optional raw/<book>/ directory to align per-section folder names 1-to-1 with .md files",
    )
    parser.add_argument(
        "--embedded-fallback",
        choices=("auto", "off"),
        default="auto",
        help="Auto-extract embedded rasters when a PDF has 0 Figure captions (default: auto; use off for legacy 0-figure behavior)",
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

    details: dict[str, dict] = {}
    text_figures: dict[str, dict] = {}
    layout_out: dict[str, str] = {}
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
        workers=args.workers,
        use_cache=not args.no_cache,
        text_figures_out=text_figures,
        layout=args.layout,
        raw_dir=args.raw_dir,
        layout_out=layout_out,
        embedded_fallback=args.embedded_fallback,
    )
    resolved_layout = layout_out.get("layout", "flat")
    write_manifest(
        args.out_dir,
        extracted,
        details=details,
        text_figures=text_figures,
        layout=resolved_layout,
    )
    if text_figures:
        print(
            f"OK: Extracted {len(extracted)} figure(s) to '{args.out_dir}/' "
            f"(layout={resolved_layout}, skipped {len(text_figures)} text-only framed figure(s) -> text_figures)"
        )
    else:
        print(f"OK: Extracted {len(extracted)} figure(s) to '{args.out_dir}/' (layout={resolved_layout})")
    print("OK: Wrote figures_manifest.json")


if __name__ == "__main__":
    main()
