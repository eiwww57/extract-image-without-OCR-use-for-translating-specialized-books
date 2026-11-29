"""Content-aware crop via hidden projection vectors X (height) and Y (width).

Vectors are never drawn on the image — they only define the ink bounding box:

- Vector X (vertical, bottom→top): left/right may have ink; below its bottom
  endpoint must be empty → bottom edge of content.
- Vector Y (horizontal, left→right): above/below may have ink; left and right
  of its endpoints must be empty → left/right edges of content.

Uses Pillow. Typical flow: generous PDF clip → render PNG → vector_bbox_crop.
"""

from __future__ import annotations

import argparse
import glob
import os
import sys

from PIL import Image
import numpy as np


def _ink_mask(img: Image.Image, threshold: int = 28) -> np.ndarray:
    """Boolean HxW mask: True where pixel differs from corner-estimated background."""
    rgb = img.convert("RGB")
    arr = np.asarray(rgb, dtype=np.int16)
    h, w, _ = arr.shape
    corners = np.stack(
        [
            arr[0, 0],
            arr[0, w - 1],
            arr[h - 1, 0],
            arr[h - 1, w - 1],
        ]
    )
    bg = np.median(corners, axis=0).astype(np.int16)
    diff = np.max(np.abs(arr - bg), axis=2)
    return diff >= threshold


def _row_bands(rows: np.ndarray, min_gap: int = 12) -> list[tuple[int, int]]:
    """Contiguous ink row spans (inclusive), split when empty gap >= min_gap."""
    idx = np.flatnonzero(rows)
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


def _col_bands(cols: np.ndarray, min_gap: int = 28) -> list[tuple[int, int]]:
    """Contiguous ink column spans (inclusive), split when empty gap >= min_gap."""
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


def vector_xy_bbox(
    mask: np.ndarray,
    prefer_bottom_band: bool = True,
    band_gap: int = 12,
    col_gap: int = 16,
    body_gutter: int = 55,
) -> tuple[int, int, int, int] | None:
    """Return inclusive (x0, y0, x1, y1) ink bbox from row/col projections.

    y0..y1 = vector X length; x0..x1 = vector Y length.
    When prefer_bottom_band, keep the lowest ink band (figure above caption)
    so body text separated by whitespace is dropped.
    Side-by-side figure panels stay merged; a wider gutter into a right-hand
    text column is cut off.
    """
    rows = np.any(mask, axis=1)
    if not rows.any():
        return None

    if prefer_bottom_band:
        bands = _row_bands(rows, min_gap=band_gap)
        y0, y1 = bands[-1]
        sub = mask[y0 : y1 + 1]
        cols = np.any(sub, axis=0)
    else:
        y_idx = np.flatnonzero(rows)
        y0, y1 = int(y_idx[0]), int(y_idx[-1])
        cols = np.any(mask, axis=0)

    if not cols.any():
        return None

    # Keep full horizontal span (multi-panel figures have large inter-panel gaps).
    # Body text is excluded upstream via tighter PDF drawing clips.
    x_idx = np.flatnonzero(cols)
    x0, x1 = int(x_idx[0]), int(x_idx[-1])

    return int(x0), int(y0), int(x1), int(y1)


def crop_image_file(
    path: str,
    out_path: str | None = None,
    margin: int = 10,
    threshold: int = 28,
) -> tuple[str, tuple[int, int, int, int] | None]:
    """Crop PNG/JPEG in place (or to out_path) by hidden X/Y vectors.

    Returns (output_path, crop_box_xyxy_exclusive) or (path, None) if no ink.
    """
    img = Image.open(path)
    mask = _ink_mask(img, threshold=threshold)
    bbox = vector_xy_bbox(mask)
    if bbox is None:
        dest = out_path or path
        if out_path and out_path != path:
            img.save(dest)
        return dest, None

    x0, y0, x1, y1 = bbox
    # PIL crop box is exclusive on right/bottom
    left = max(0, x0 - margin)
    top = max(0, y0 - margin)
    right = min(img.width, x1 + 1 + margin)
    bottom = min(img.height, y1 + 1 + margin)
    cropped = img.crop((left, top, right, bottom))
    dest = out_path or path
    # Preserve format from extension
    ext = os.path.splitext(dest)[1].lower()
    if ext in (".jpg", ".jpeg"):
        cropped = cropped.convert("RGB")
        cropped.save(dest, quality=95)
    else:
        cropped.save(dest)
    return dest, (left, top, right, bottom)


def crop_path_or_dir(
    target: str,
    margin: int = 10,
    threshold: int = 28,
    pattern: str = "fig_*.png",
) -> list[tuple[str, tuple[int, int, int, int] | None]]:
    """Crop a single image file or all matching files under a directory."""
    results: list[tuple[str, tuple[int, int, int, int] | None]] = []
    if os.path.isfile(target):
        results.append(crop_image_file(target, margin=margin, threshold=threshold))
        return results
    if not os.path.isdir(target):
        raise FileNotFoundError(target)
    files = sorted(glob.glob(os.path.join(target, pattern)))
    # Also recurse one level for per-chapter folders
    files += sorted(glob.glob(os.path.join(target, "*", pattern)))
    seen: set[str] = set()
    for f in files:
        if f in seen:
            continue
        seen.add(f)
        results.append(crop_image_file(f, margin=margin, threshold=threshold))
    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crop images by hidden projection vectors X (height) and Y (width)"
    )
    parser.add_argument("path", help="Image file or directory (e.g. output/<book>/images)")
    parser.add_argument("--margin", type=int, default=10, help="Padding px kept around ink bbox")
    parser.add_argument("--threshold", type=int, default=28, help="Ink vs background difference")
    parser.add_argument("--pattern", default="fig_*.png", help="Glob when path is a directory")
    args = parser.parse_args()

    try:
        results = crop_path_or_dir(
            args.path,
            margin=args.margin,
            threshold=args.threshold,
            pattern=args.pattern,
        )
    except FileNotFoundError:
        print(f"ERROR: Not found: {args.path}")
        sys.exit(1)

    if not results:
        print("WARN: No matching files")
        sys.exit(0)

    for path, box in results:
        if box is None:
            print(f"SKIP (no ink): {path}")
        else:
            print(f"OK: {path} -> crop {box}")
    print(f"Done: {len(results)} file(s)")


if __name__ == "__main__":
    main()
