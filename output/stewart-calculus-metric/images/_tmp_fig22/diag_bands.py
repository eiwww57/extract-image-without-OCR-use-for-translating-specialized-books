"""Check pixel-band gaps in rendered uncropped clip vs crop logic."""
from __future__ import annotations

import sys

sys.path.insert(
    0,
    r"c:\Users\admin\Downloads\EPUB\.agents\skills\translate-nonfiction\scripts",
)

import pymupdf
import numpy as np
from PIL import Image
from caption_clip_figure_extractor import (
    _union_drawing_bbox,
    find_figure_captions_on_page,
)
from vector_bbox_crop import (
    BAND_MERGE_GAP,
    GROW_STEP_PX,
    GROW_WHITE_BUFFER_STEPS,
    MIN_FIGURE_BAND_HEIGHT,
    _ink_mask,
    _merge_bottom_figure_bands,
    _row_bands,
    expand_bbox_until_whitespace,
    vector_xy_bbox,
)

pdf = (
    r"c:\Users\admin\Downloads\EPUB\Calculus Early Transcendentals, Metric Edition "
    r"by Stewart J., Clegg D., Watson S (by Stewart J., Clegg D., Watson S.) "
    r"(z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
doc = pymupdf.open(pdf)
page = doc[51]
cap = find_figure_captions_on_page(page)["22"]
clip = _union_drawing_bbox(page, cap)
zoom = 2.5
mat = pymupdf.Matrix(zoom, zoom)
pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
raw = r"c:\Users\admin\Downloads\EPUB\output\stewart-calculus-metric\images\_tmp_fig22\fig_22_raw_clip.png"
pix.save(raw)
img = Image.open(raw)
mask = _ink_mask(img)
rows = np.any(mask, axis=1)
bands = _row_bands(rows, min_gap=12)
print(f"raw clip size={img.size} clip_pdf={tuple(clip)}")
print(f"BAND_MERGE_GAP={BAND_MERGE_GAP} MIN_FIGURE_BAND_HEIGHT={MIN_FIGURE_BAND_HEIGHT}")
print(f"GROW_STEP_PX={GROW_STEP_PX} GROW_WHITE_BUFFER_STEPS={GROW_WHITE_BUFFER_STEPS}")
print(f"row bands ({len(bands)}):")
for i, (y0, y1) in enumerate(bands):
    gap = "" if i == 0 else f" gap_above={bands[i][0] - bands[i-1][1] - 1}"
    print(f"  band{i}: y={y0}..{y1} h={y1-y0+1}{gap}")

merged = _merge_bottom_figure_bands(bands)
print("merged bottom bands:", merged)
base = vector_xy_bbox(mask, prefer_bottom_band=True)
print("vector_xy_bbox prefer_bottom:", base)
exp = expand_bbox_until_whitespace(mask, prefer_bottom_band=True)
print("expand_bbox_until_whitespace:", exp)

# How much of label glyphs sit below clip.y1 in PDF space?
print("\nLabel overflow below clip.y1:")
for block in page.get_text("dict").get("blocks", []):
    if block.get("type") != 0:
        continue
    for line in block.get("lines", []):
        for span in line.get("spans") or []:
            t = span.get("text", "")
            if t not in ("a", "b", "c", "d", "0", "x", "x¡", "x™"):
                continue
            sr = pymupdf.Rect(span["bbox"])
            if sr.y0 < 190:
                continue
            overflow = sr.y1 - clip.y1
            print(
                f"  {t!r}: y0={sr.y0:.1f} y1={sr.y1:.1f} "
                f"clip.y1={clip.y1:.1f} overflow_pt={overflow:.1f} "
                f"overflow_px@{zoom}={overflow*zoom:.1f}"
            )
doc.close()
