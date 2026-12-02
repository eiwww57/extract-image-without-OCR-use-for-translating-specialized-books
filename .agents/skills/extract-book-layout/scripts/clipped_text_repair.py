"""Repair figure PNGs that have clipped body-text bands at the crop edge (option A).

Detect a short ink band glued to the top (or bottom) of the image, separated by
whitespace from the main artwork, and trim that band away. Typical case: PDF
clip cut through a prose line above FIGURE, leaving half a sentence on the PNG.

Does NOT OCR-paint missing glyphs onto the figure. For axis-label shortfalls,
re-run caption-clip with a wider PDF window instead.

CLI:
  python clipped_text_repair.py path/to/fig_3.png
  python clipped_text_repair.py path/to/dir --pattern 'fig_*.png'
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np
from PIL import Image

from vector_bbox_crop import DEFAULT_MARGIN, DEFAULT_THRESHOLD, _ink_mask, crop_image_file


def _row_bands(ink: np.ndarray) -> list[tuple[int, int]]:
    rows = np.any(ink, axis=1)
    idx = np.flatnonzero(rows)
    if idx.size == 0:
        return []
    bands: list[tuple[int, int]] = []
    start = int(idx[0])
    prev = int(idx[0])
    for i in idx[1:]:
        i = int(i)
        if i - prev > 1:
            bands.append((start, prev))
            start = i
        prev = i
    bands.append((start, prev))
    return bands


def find_top_body_band_trim(
    ink: np.ndarray,
    *,
    max_band_height: int = 36,
    max_band_top: int = 48,
    min_gap: int = 8,
    white_pad: int = 8,
) -> int | None:
    """Return new crop_top (inclusive y) if a short top body band should be trimmed."""
    bands = _row_bands(ink)
    if len(bands) < 2:
        return None
    b0 = bands[0]
    b1 = bands[1]
    h0 = b0[1] - b0[0] + 1
    gap = b1[0] - b0[1] - 1
    if b0[0] <= max_band_top and h0 <= max_band_height and gap >= min_gap:
        return max(0, b1[0] - white_pad)
    return None


def find_bottom_body_band_trim(
    ink: np.ndarray,
    *,
    max_band_height: int = 36,
    min_gap: int = 8,
    white_pad: int = 8,
) -> int | None:
    """Return exclusive crop_bottom if a short bottom body band should be trimmed."""
    bands = _row_bands(ink)
    if len(bands) < 2:
        return None
    b_last = bands[-1]
    b_prev = bands[-2]
    h = ink.shape[0]
    h_last = b_last[1] - b_last[0] + 1
    gap = b_last[0] - b_prev[1] - 1
    # Band stuck near bottom edge
    if b_last[1] >= h - 4 and h_last <= max_band_height and gap >= min_gap:
        return min(h, b_prev[1] + 1 + white_pad)
    return None


def _col_bands(ink: np.ndarray, min_gap: int = 1) -> list[tuple[int, int]]:
    cols = np.any(ink, axis=0)
    idx = np.flatnonzero(cols)
    if idx.size == 0:
        return []
    bands: list[tuple[int, int]] = []
    start = int(idx[0])
    prev = int(idx[0])
    for i in idx[1:]:
        i = int(i)
        if i - prev > min_gap:
            bands.append((start, prev))
            start = i
        prev = i
    bands.append((start, prev))
    return bands


def _is_prose_only_strip(sub_ink: np.ndarray, max_line_height: int = 42) -> bool:
    """True if ink inside a side strip consists solely of short horizontal text lines (not a plot)."""
    rbands = _row_bands(sub_ink)
    if not rbands:
        return False
    return all((b[1] - b[0] + 1) <= max_line_height for b in rbands)


def find_right_body_band_trim(
    ink: np.ndarray,
    *,
    min_gap: int = 48,
    max_line_height: int = 42,
    white_pad: int = 8,
) -> int | None:
    """Return exclusive crop_right if a detached prose column sits on the right side."""
    w = ink.shape[1]
    bands = _col_bands(ink, min_gap=16)
    if len(bands) < 2:
        return None
    # Walk from right to left while detached right bands are separated by a wide gutter
    # and contain only text-line-height rows (never trimming side-by-side plots).
    cut_idx = len(bands)
    while cut_idx >= 2:
        b_right = bands[cut_idx - 1]
        b_prev = bands[cut_idx - 2]
        gap = b_right[0] - b_prev[1] - 1
        if gap < min_gap:
            break
        sub = ink[:, b_right[0] : b_right[1] + 1]
        if not _is_prose_only_strip(sub, max_line_height=max_line_height):
            break
        cut_idx -= 1
    if cut_idx < len(bands):
        b_keep = bands[cut_idx - 1]
        return min(w, b_keep[1] + 1 + white_pad)
    return None


def find_left_body_band_trim(
    ink: np.ndarray,
    *,
    min_gap: int = 48,
    max_line_height: int = 42,
    white_pad: int = 8,
) -> int | None:
    """Return inclusive crop_left if a detached prose column sits on the left side."""
    bands = _col_bands(ink, min_gap=16)
    if len(bands) < 2:
        return None
    cut_idx = 0
    while cut_idx <= len(bands) - 2:
        b_left = bands[cut_idx]
        b_next = bands[cut_idx + 1]
        gap = b_next[0] - b_left[1] - 1
        if gap < min_gap:
            break
        sub = ink[:, b_left[0] : b_left[1] + 1]
        if not _is_prose_only_strip(sub, max_line_height=max_line_height):
            break
        cut_idx += 1
    if cut_idx > 0:
        b_keep = bands[cut_idx]
        return max(0, b_keep[0] - white_pad)
    return None


def trim_clipped_body_bands(
    path: str,
    *,
    threshold: int = DEFAULT_THRESHOLD,
    margin: int = DEFAULT_MARGIN,
    write_vectors: bool = True,
    prefer_bottom_band: bool = True,
) -> dict:
    """Trim short edge body-text bands (top/bottom/left/right); re-polish with vector_bbox_crop."""
    img = Image.open(path).convert("RGB")
    mask = _ink_mask(img, threshold=threshold)
    top = find_top_body_band_trim(mask)
    bottom = find_bottom_body_band_trim(mask)
    left_trim = find_left_body_band_trim(mask)
    right_trim = find_right_body_band_trim(mask)
    report: dict = {
        "image": os.path.basename(path),
        "action": "none",
        "top_trim": top,
        "bottom_trim": bottom,
        "left_trim": left_trim,
        "right_trim": right_trim,
    }
    if top is None and bottom is None and left_trim is None and right_trim is None:
        report["resolved"] = False
        return report

    left, upper, right, lower = 0, 0, img.width, img.height
    if top is not None:
        upper = top
    if bottom is not None:
        lower = bottom
    if left_trim is not None:
        left = left_trim
    if right_trim is not None:
        right = right_trim
    if lower <= upper + 8 or right <= left + 8:
        report["action"] = "skipped_degenerate"
        report["resolved"] = False
        return report

    cropped = img.crop((left, upper, right, lower))
    cropped.save(path)
    crop_image_file(
        path,
        margin=margin,
        write_vectors=write_vectors,
        prefer_bottom_band=prefer_bottom_band,
    )
    report["action"] = "A_trim"
    report["resolved"] = True
    report["crop_box_xyxy"] = [left, upper, right, lower]

    side = os.path.splitext(path)[0] + ".clip_issues.json"
    with open(side, "w", encoding="utf-8") as f:
        json.dump(
            {
                **report,
                "reason": "clipped_body_prose_edge",
                "resolution": "A_trim",
            },
            f,
            indent=2,
            ensure_ascii=False,
        )
    report["sidecar"] = side
    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Trim clipped body-text bands from figure PNGs (option A)"
    )
    parser.add_argument("path", help="Image file or directory")
    parser.add_argument("--pattern", default="fig_*.png", help="Glob when path is a directory")
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    parser.add_argument("--margin", type=int, default=DEFAULT_MARGIN)
    args = parser.parse_args()

    files: list[str] = []
    if os.path.isfile(args.path):
        files = [args.path]
    elif os.path.isdir(args.path):
        files = sorted(glob.glob(os.path.join(args.path, args.pattern)))
        files += sorted(glob.glob(os.path.join(args.path, "*", args.pattern)))
    else:
        print(f"ERROR: Not found: {args.path}")
        sys.exit(1)

    if not files:
        print("WARN: No matching files")
        sys.exit(0)

    n_ok = 0
    for f in files:
        rep = trim_clipped_body_bands(
            f, threshold=args.threshold, margin=args.margin
        )
        if rep.get("resolved"):
            n_ok += 1
            print(f"TRIM: {f} -> {rep.get('crop_box_xyxy')}")
        else:
            print(f"SKIP: {f} ({rep.get('action')})")
    print(f"Done: trimmed {n_ok}/{len(files)}")


if __name__ == "__main__":
    main()
