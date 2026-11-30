"""Content-aware crop via hidden projection vectors X (height) and Y (width).

Vectors are never drawn on the PNG — they only define the ink bounding box and
are written to a sidecar `*.vectors.json` after crop:

- Vector X (height, vertical, bottom→top; scan left→right): left/right may have
  ink; BELOW the bottom endpoint must be empty whitespace → measures height.
- Vector Y (width, horizontal, left→right; scan bottom→top): top/bottom may have
  ink; LEFT and RIGHT of the endpoints must be empty whitespace → measures width.

Uses Pillow. Typical flow: generous PDF clip → render PNG → vector_bbox_crop.

Default margin errs on the side of keeping axis labels (Ox/Oy) and nearby
figure text rather than an aggressive tight crop.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from typing import Any

from PIL import Image
import numpy as np

# Modest padding so thin axis ticks / letterforms are not clipped.
# Left target is only slightly above the other sides; white canvas is added only
# when the source clip does not already provide enough left whitespace.
DEFAULT_MARGIN = 24
DEFAULT_MARGIN_LEFT = 28
DEFAULT_THRESHOLD = 28
# Subfigure labels like "(b)" under a graph are often < this tall (at ~2.5–3× zoom).
MIN_FIGURE_BAND_HEIGHT = 48
# When walking upward from the bottom band, allow merging across gaps up to this.
BAND_MERGE_GAP = 40


def _ink_mask(img: Image.Image, threshold: int = DEFAULT_THRESHOLD) -> np.ndarray:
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


def _merge_bottom_figure_bands(
    bands: list[tuple[int, int]],
    merge_gap: int = BAND_MERGE_GAP,
    min_figure_height: int = MIN_FIGURE_BAND_HEIGHT,
) -> tuple[int, int]:
    """Keep the bottom figure group without stranding a tiny label band alone.

    Walk upward from the lowest band. Always absorb tiny bottom bands (subfigure
    letters like "(b)") into the artwork above. Stop when a large empty gap
    separates a substantial figure from body text further up the page.
    """
    y0, y1 = bands[-1]
    for i in range(len(bands) - 2, -1, -1):
        by0, by1 = bands[i]
        gap = y0 - by1 - 1
        height_so_far = y1 - y0 + 1
        # Tiny bottom band = label/caption fragment → keep merging upward.
        if height_so_far < min_figure_height or gap <= merge_gap:
            y0 = by0
            continue
        break
    return y0, y1


def vector_xy_bbox(
    mask: np.ndarray,
    prefer_bottom_band: bool = True,
    band_gap: int = 12,
    col_gap: int = 16,
    body_gutter: int = 55,
    merge_gap: int = BAND_MERGE_GAP,
    min_figure_height: int = MIN_FIGURE_BAND_HEIGHT,
) -> tuple[int, int, int, int] | None:
    """Return inclusive (x0, y0, x1, y1) ink bbox from row/col projections.

    y0..y1 = vector X length; x0..x1 = vector Y length.
    When prefer_bottom_band, keep the lowest figure group (artwork + nearby
    labels) so body text separated by a large whitespace gap is dropped — but
    never keep a tiny bottom-only band (e.g. "(b)") without the graph above.
    Side-by-side figure panels stay merged; a wider gutter into a right-hand
    text column is cut off.
    """
    rows = np.any(mask, axis=1)
    if not rows.any():
        return None

    if prefer_bottom_band:
        bands = _row_bands(rows, min_gap=band_gap)
        y0, y1 = _merge_bottom_figure_bands(
            bands, merge_gap=merge_gap, min_figure_height=min_figure_height
        )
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


def _column_empty(mask: np.ndarray, x: int, y0: int, y1: int) -> bool:
    """True if mask[y0:y1+1, x] has no ink (inclusive y)."""
    if y1 < y0:
        return True
    return not bool(np.any(mask[y0 : y1 + 1, x]))


def _row_empty(mask: np.ndarray, y: int, x0: int, x1: int) -> bool:
    """True if mask[y, x0:x1+1] has no ink (inclusive x)."""
    if x1 < x0:
        return True
    return not bool(np.any(mask[y, x0 : x1 + 1]))


def measure_hidden_vectors(
    mask: np.ndarray,
    content_box_xyxy_exclusive: tuple[int, int, int, int],
) -> dict[str, Any] | None:
    """Place hidden measure vectors X (height) and Y (width) on a cropped canvas.

    Coordinates are in the final image pixel space. Vectors are metadata only
    (never drawn). Returns None if the content box is empty/invalid.

    Vector X — height (vertical, bottom→top; candidate columns scanned L→R):
      left/right of the column may have ink; every row BELOW the bottom endpoint
      must be empty.

    Vector Y — width (horizontal, left→right; candidate rows scanned bottom→top):
      above/below the row may have ink; every column LEFT of x0 and RIGHT of x1
      must be empty.
    """
    h, w = mask.shape
    left, top, right, bottom = content_box_xyxy_exclusive
    left = max(0, min(w, int(left)))
    right = max(0, min(w, int(right)))
    top = max(0, min(h, int(top)))
    bottom = max(0, min(h, int(bottom)))
    if right - left < 1 or bottom - top < 1:
        return None

    # Inclusive content ink box inside the padded canvas.
    cx0, cy0 = left, top
    cx1, cy1 = right - 1, bottom - 1

    # --- Vector X (height): scan columns left→right; require empty below cy1 ---
    vector_x_col = None
    for x in range(cx0, cx1 + 1):
        if cy1 + 1 <= h - 1 and not _column_empty(mask, x, cy1 + 1, h - 1):
            continue
        # Prefer a column that actually hits ink in the content band.
        if not np.any(mask[cy0 : cy1 + 1, x]):
            continue
        vector_x_col = int(x)
        break
    if vector_x_col is None:
        # Fallback: center column if below is empty (margins), else still record.
        vector_x_col = int((cx0 + cx1) // 2)

    height_px = int(cy1 - cy0 + 1)
    vector_x = {
        "role": "height",
        "orientation": "bottom_to_top",
        "scan": "left_to_right",
        "constraint": "below_endpoint_empty",
        "segment": {
            "x": vector_x_col,
            "y_bottom": int(cy1),
            "y_top": int(cy0),
        },
        "length_px": height_px,
        "below_empty": bool(
            cy1 + 1 > h - 1 or _column_empty(mask, vector_x_col, cy1 + 1, h - 1)
        ),
    }

    # --- Vector Y (width): scan rows bottom→top; require empty left of cx0 & right of cx1 ---
    vector_y_row = None
    for y in range(cy1, cy0 - 1, -1):
        left_ok = cx0 == 0 or _row_empty(mask, y, 0, cx0 - 1)
        right_ok = cx1 >= w - 1 or _row_empty(mask, y, cx1 + 1, w - 1)
        if not (left_ok and right_ok):
            continue
        if not np.any(mask[y, cx0 : cx1 + 1]):
            continue
        vector_y_row = int(y)
        break
    if vector_y_row is None:
        vector_y_row = int((cy0 + cy1) // 2)

    width_px = int(cx1 - cx0 + 1)
    left_empty = bool(cx0 == 0 or _row_empty(mask, vector_y_row, 0, cx0 - 1))
    right_empty = bool(cx1 >= w - 1 or _row_empty(mask, vector_y_row, cx1 + 1, w - 1))
    vector_y = {
        "role": "width",
        "orientation": "left_to_right",
        "scan": "bottom_to_top",
        "constraint": "left_and_right_of_endpoints_empty",
        "segment": {
            "y": vector_y_row,
            "x_left": int(cx0),
            "x_right": int(cx1),
        },
        "length_px": width_px,
        "left_empty": left_empty,
        "right_empty": right_empty,
    }

    return {
        "image_size": {"width": int(w), "height": int(h)},
        "content_box_xyxy_exclusive": [int(left), int(top), int(right), int(bottom)],
        "vector_x": vector_x,
        "vector_y": vector_y,
        "drawn_on_image": False,
    }


def vectors_sidecar_path(image_path: str) -> str:
    """Return `foo.vectors.json` beside `foo.png` / `foo.jpg`."""
    base, _ = os.path.splitext(image_path)
    return base + ".vectors.json"


def write_vectors_sidecar(image_path: str, vectors: dict[str, Any]) -> str:
    """Write hidden-vector metadata next to the image (not embedded in pixels)."""
    path = vectors_sidecar_path(image_path)
    payload = {
        "image": os.path.basename(image_path),
        "schema": "hidden-measure-vectors/v1",
        **vectors,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    return path


def crop_image_file(
    path: str,
    out_path: str | None = None,
    margin: int = DEFAULT_MARGIN,
    threshold: int = DEFAULT_THRESHOLD,
    prefer_bottom_band: bool = True,
    margin_left: int | None = None,
    write_vectors: bool = True,
) -> tuple[str, tuple[int, int, int, int] | None]:
    """Crop PNG/JPEG in place (or to out_path) by hidden X/Y vectors.

    Returns (output_path, content_box_xyxy_exclusive) or (path, None) if no ink.
    After crop, optionally writes `<stem>.vectors.json` with measure vectors X/Y
    (metadata only — never drawn on the PNG).
    """
    img = Image.open(path)
    mask = _ink_mask(img, threshold=threshold)
    bbox = vector_xy_bbox(mask, prefer_bottom_band=prefer_bottom_band)
    if bbox is None:
        dest = out_path or path
        if out_path and out_path != path:
            img.save(dest)
        return dest, None

    x0, y0, x1, y1 = bbox
    m_left_target = DEFAULT_MARGIN_LEFT if margin_left is None else margin_left
    # Prefer whitespace already in the source clip; only invent white canvas
    # pixels when a side still falls short of the target margin.
    avail_left = x0
    avail_top = y0
    avail_right = img.width - (x1 + 1)
    avail_bottom = img.height - (y1 + 1)
    use_left = min(avail_left, m_left_target)
    use_top = min(avail_top, margin)
    use_right = min(avail_right, margin)
    use_bottom = min(avail_bottom, margin)
    cropped = img.crop(
        (x0 - use_left, y0 - use_top, x1 + 1 + use_right, y1 + 1 + use_bottom)
    )
    if cropped.mode not in ("RGB", "L"):
        cropped = cropped.convert("RGB")

    need_left = max(0, m_left_target - use_left)
    need_top = max(0, margin - use_top)
    need_right = max(0, margin - use_right)
    need_bottom = max(0, margin - use_bottom)
    if need_left or need_top or need_right or need_bottom:
        canvas = Image.new(
            "RGB",
            (cropped.width + need_left + need_right, cropped.height + need_top + need_bottom),
            (255, 255, 255),
        )
        canvas.paste(cropped, (need_left, need_top))
    else:
        canvas = cropped if cropped.mode == "RGB" else cropped.convert("RGB")

    dest = out_path or path
    ext = os.path.splitext(dest)[1].lower()
    if ext in (".jpg", ".jpeg"):
        canvas.save(dest, quality=95)
    else:
        canvas.save(dest)

    # Content (ink) box inside the final image, exclusive right/bottom.
    content_box = (
        use_left + need_left,
        use_top + need_top,
        use_left + need_left + (x1 - x0 + 1),
        use_top + need_top + (y1 - y0 + 1),
    )
    if write_vectors:
        canvas_mask = _ink_mask(canvas, threshold=threshold)
        vectors = measure_hidden_vectors(canvas_mask, content_box)
        if vectors is not None:
            write_vectors_sidecar(dest, vectors)

    return dest, content_box


def crop_path_or_dir(
    target: str,
    margin: int = DEFAULT_MARGIN,
    threshold: int = DEFAULT_THRESHOLD,
    pattern: str = "fig_*.png",
    prefer_bottom_band: bool = True,
    write_vectors: bool = True,
) -> list[tuple[str, tuple[int, int, int, int] | None]]:
    """Crop a single image file or all matching files under a directory."""
    results: list[tuple[str, tuple[int, int, int, int] | None]] = []
    if os.path.isfile(target):
        results.append(
            crop_image_file(
                target,
                margin=margin,
                threshold=threshold,
                prefer_bottom_band=prefer_bottom_band,
                write_vectors=write_vectors,
            )
        )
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
        results.append(
            crop_image_file(
                f,
                margin=margin,
                threshold=threshold,
                prefer_bottom_band=prefer_bottom_band,
                write_vectors=write_vectors,
            )
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crop images by hidden projection vectors X (height) and Y (width)"
    )
    parser.add_argument("path", help="Image file or directory (e.g. output/<book>/images)")
    parser.add_argument(
        "--margin",
        type=int,
        default=DEFAULT_MARGIN,
        help="Padding px kept around ink bbox (default: generous, keeps labels)",
    )
    parser.add_argument(
        "--threshold",
        type=int,
        default=DEFAULT_THRESHOLD,
        help="Ink vs background difference",
    )
    parser.add_argument("--pattern", default="fig_*.png", help="Glob when path is a directory")
    parser.add_argument(
        "--no-prefer-bottom-band",
        action="store_true",
        help="Use full vertical ink span (no body-text band drop)",
    )
    parser.add_argument(
        "--no-vectors",
        action="store_true",
        help="Do not write <stem>.vectors.json sidecars",
    )
    args = parser.parse_args()

    try:
        results = crop_path_or_dir(
            args.path,
            margin=args.margin,
            threshold=args.threshold,
            pattern=args.pattern,
            prefer_bottom_band=not args.no_prefer_bottom_band,
            write_vectors=not args.no_vectors,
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
            side = vectors_sidecar_path(path)
            extra = f" + {os.path.basename(side)}" if os.path.isfile(side) else ""
            print(f"OK: {path} -> crop {box}{extra}")
    print(f"Done: {len(results)} file(s)")


if __name__ == "__main__":
    main()
