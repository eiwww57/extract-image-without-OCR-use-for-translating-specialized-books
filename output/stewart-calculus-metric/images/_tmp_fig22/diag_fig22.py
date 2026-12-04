"""One-shot diagnostic for FIGURE 22 clip / label geometry."""
from __future__ import annotations

import sys

sys.path.insert(
    0,
    r"c:\Users\admin\Downloads\EPUB\.agents\skills\translate-nonfiction\scripts",
)

import pymupdf
from caption_clip_figure_extractor import (
    _cluster_rects,
    _expand_for_labels,
    _figure_x_window,
    _is_callout_frame,
    _union_drawing_bbox,
    find_figure_captions_on_page,
)

pdf = (
    r"c:\Users\admin\Downloads\EPUB\Calculus Early Transcendentals, Metric Edition "
    r"by Stewart J., Clegg D., Watson S (by Stewart J., Clegg D., Watson S.) "
    r"(z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
doc = pymupdf.open(pdf)
page = None
cap = None
for pno in (50, 51, 52):
    caps = find_figure_captions_on_page(doc[pno])
    print(f"page {pno} captions: {sorted(caps)}")
    if "22" in caps:
        page = doc[pno]
        cap = caps["22"]
        print(f"  FIGURE 22 on page {pno}: {tuple(cap)}")

assert page is not None and cap is not None
print("page.rect:", tuple(page.rect))
clip = _union_drawing_bbox(page, cap)
print("final clip:", None if clip is None else tuple(clip))
if clip is not None:
    print("  height=", clip.height, "width=", clip.width)
    print("  caption.y0 - clip.y1 =", cap.y0 - clip.y1)
    print("  gap caption to clip bottom:", cap.y0 - clip.y1)

print("\nText lines within 350pt above caption:")
for block in page.get_text("dict").get("blocks", []):
    if block.get("type") != 0:
        continue
    for line in block.get("lines", []):
        r = pymupdf.Rect(line["bbox"])
        if r.y0 < cap.y0 - 350 or r.y0 > cap.y1 + 20:
            continue
        raw = "".join(s.get("text", "") for s in (line.get("spans") or []))[:100]
        print(
            f"  y0={r.y0:.1f} y1={r.y1:.1f} x0={r.x0:.1f} w={r.width:.1f} | {raw!r}"
        )

y_pad = 280.0
y_top = max(page.rect.y0 + 40, cap.y0 - y_pad)
y_bot = cap.y0 + 4
x_min, x_max = _figure_x_window(page, cap)
bands: list[pymupdf.Rect] = []
for item in page.get_drawings() or []:
    if not item.get("rect") or _is_callout_frame(item):
        continue
    rr = pymupdf.Rect(item["rect"])
    if rr.width * rr.height < 120 or (rr.width < 14 and rr.height < 14):
        continue
    if rr.y1 < y_top or rr.y0 > y_bot:
        continue
    if rr.x1 < x_min + 4 or rr.x0 > x_max - 4:
        continue
    bands.append(rr)

clusters = _cluster_rects(bands, gap=22.0)
print(f"\ndrawing clusters ({len(clusters)}) y_top={y_top:.1f}..y_bot={y_bot:.1f}:")
for i, c in enumerate(clusters):
    u = c[0]
    for b in c[1:]:
        u |= b
    print(f"  c{i}: n={len(c)} bbox={tuple(round(x,1) for x in u)} h={u.height:.1f}")

above = [c for c in clusters if max(r.y1 for r in c) <= cap.y0 + 4]
pool = above or clusters


def score(cluster: list[pymupdf.Rect]) -> tuple:
    bot = max(r.y1 for r in cluster)
    area = sum(r.width * r.height for r in cluster)
    cx = (min(r.x0 for r in cluster) + max(r.x1 for r in cluster)) / 2
    return (abs(bot - cap.y0), abs(cx - cap.x0), -area)


best = min(pool, key=score)
art = best[0]
for b in best[1:]:
    art |= b
print("\nbest cluster art:", tuple(round(x, 1) for x in art))
expanded = _expand_for_labels(page, art, cap)
print(
    "after _expand_for_labels:",
    tuple(round(x, 1) for x in expanded),
    "dy_bottom=",
    round(expanded.y1 - art.y1, 1),
    "dy_top=",
    round(art.y0 - expanded.y0, 1),
)

# Mimic pad step in _union_drawing_bbox
padded = pymupdf.Rect(
    max(page.rect.x0, x_min, expanded.x0 - 28),
    expanded.y0 - 16,
    min(x_max, expanded.x1 + 36),
    min(cap.y0 - 2, expanded.y1 + 28),
)
print("after pad (pre body-stop):", tuple(round(x, 1) for x in padded))
print(
    "  pad bottom reaches labels? art.y1=",
    round(art.y1, 1),
    "padded.y1=",
    round(padded.y1, 1),
    "cap.y0=",
    round(cap.y0, 1),
)

print("\nUnder-Ox / near-axis text (art.y1-20 .. art.y1+80):")
for block in page.get_text("dict").get("blocks", []):
    if block.get("type") != 0:
        continue
    for line in block.get("lines", []):
        line_r = pymupdf.Rect(line["bbox"])
        if line_r.y0 < art.y1 - 20 or line_r.y0 > art.y1 + 80:
            continue
        raw = "".join(s.get("text", "") for s in (line.get("spans") or []))
        under_ox = line_r.y0 >= art.y1 - 8 and line_r.y0 <= art.y1 + 52
        print(
            f"  under_ox={under_ox} {raw!r} y0={line_r.y0:.1f} y1={line_r.y1:.1f} "
            f"x0={line_r.x0:.1f} w={line_r.width:.1f}"
        )
        for span in line.get("spans") or []:
            sr = pymupdf.Rect(span["bbox"])
            print(
                f"    span {span.get('text')!r} font={span.get('font')} "
                f"h={sr.height:.1f} w={sr.width:.1f} {tuple(round(x,1) for x in sr)}"
            )

# Body prose above art
print("\nBody lines ABOVE art (art.y0-80 .. art.y0):")
for block in page.get_text("dict").get("blocks", []):
    if block.get("type") != 0:
        continue
    for line in block.get("lines", []):
        line_r = pymupdf.Rect(line["bbox"])
        if line_r.y1 < art.y0 - 80 or line_r.y0 > art.y0 + 5:
            continue
        raw = "".join(s.get("text", "") for s in (line.get("spans") or []))[:110]
        print(
            f"  {raw!r} y0={line_r.y0:.1f} y1={line_r.y1:.1f} "
            f"gap_to_art={art.y0 - line_r.y1:.1f}"
        )

# Compare clip.y0 to body
if clip is not None:
    print("\nDoes final clip include body prose above?")
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            line_r = pymupdf.Rect(line["bbox"])
            if line_r.y1 < clip.y0 or line_r.y0 > art.y0:
                continue
            raw = "".join(s.get("text", "") for s in (line.get("spans") or []))[:110]
            if len(raw) < 20:
                continue
            print(f"  IN CLIP: {raw!r} y0={line_r.y0:.1f} y1={line_r.y1:.1f}")

doc.close()
