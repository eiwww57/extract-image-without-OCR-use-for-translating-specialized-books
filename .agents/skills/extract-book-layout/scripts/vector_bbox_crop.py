"""Lightweight whitespace-trimming & uniform margin padding around figure/table ink.

Uses Pillow + NumPy. Typical flow: obstacle-clamped PDF clip → render PNG → crop_image_file.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import glob
import os
import sys

from PIL import Image
import numpy as np

DEFAULT_MARGIN = 24
DEFAULT_MARGIN_LEFT = 28
DEFAULT_THRESHOLD = 28
DEFAULT_PNG_COMPRESS_LEVEL = 6
MIN_FIGURE_BAND_HEIGHT = 48
BAND_MERGE_GAP = 24
PROSE_BAND_MAX_HEIGHT = 72
PROSE_BAND_MIN_WIDTH_FRAC = 0.55


def _ink_mask(img: Image.Image, threshold: int = DEFAULT_THRESHOLD) -> np.ndarray:
    """Boolean HxW mask: True where pixel differs from corner-estimated background."""
    rgb = img if img.mode == "RGB" else img.convert("RGB")
    arr = np.asarray(rgb)
    h, w, _ = arr.shape
    corners = np.stack(
        [arr[0, 0], arr[0, w - 1], arr[h - 1, 0], arr[h - 1, w - 1]]
    ).astype(np.int16)
    bg = np.median(corners, axis=0).astype(np.int16)
    if (
        0 < threshold <= 255
        and bg[0] == 255
        and bg[1] == 255
        and bg[2] == 255
    ):
        cutoff = 255 - threshold
        return np.any(arr <= cutoff, axis=2)
    diff = np.max(np.abs(arr.astype(np.int16) - bg), axis=2)
    return diff >= threshold


def _row_bands(rows: np.ndarray, min_gap: int = 12) -> list[tuple[int, int]]:
    """Contiguous ink row spans (inclusive), split when empty gap >= min_gap."""
    idx = np.flatnonzero(rows)
    if idx.size == 0:
        return []
    if idx.size == 1:
        v = int(idx[0])
        return [(v, v)]
    splits = np.flatnonzero(np.diff(idx) > min_gap)
    if splits.size == 0:
        return [(int(idx[0]), int(idx[-1]))]
    starts = np.empty(splits.size + 1, dtype=idx.dtype)
    ends = np.empty(splits.size + 1, dtype=idx.dtype)
    starts[0] = idx[0]
    starts[1:] = idx[splits + 1]
    ends[:-1] = idx[splits]
    ends[-1] = idx[-1]
    return list(zip(starts.tolist(), ends.tolist()))


def _band_looks_like_prose(
    mask: np.ndarray,
    y0: int,
    y1: int,
    max_height: int = PROSE_BAND_MAX_HEIGHT,
    min_width_frac: float = PROSE_BAND_MIN_WIDTH_FRAC,
) -> bool:
    """True if an ink band is a short, wide strip (typical body-prose lines)."""
    if y1 < y0 or (y1 - y0 + 1) > max_height:
        return False
    cols = np.any(mask[y0 : y1 + 1], axis=0)
    if not cols.any():
        return False
    x_idx = np.flatnonzero(cols)
    span = int(x_idx[-1]) - int(x_idx[0]) + 1
    return span >= int(mask.shape[1] * min_width_frac)


def _merge_bottom_figure_bands(
    bands: list[tuple[int, int]],
    merge_gap: int = BAND_MERGE_GAP,
    min_figure_height: int = MIN_FIGURE_BAND_HEIGHT,
    mask: np.ndarray | None = None,
) -> tuple[int, int]:
    """Keep the bottom figure group while refusing to merge a wide prose strip above."""
    y0, y1 = bands[-1]
    for i in range(len(bands) - 2, -1, -1):
        by0, by1 = bands[i]
        gap = y0 - by1 - 1
        height_so_far = y1 - y0 + 1
        if height_so_far < min_figure_height or gap <= merge_gap:
            if (
                height_so_far >= min_figure_height
                and mask is not None
                and _band_looks_like_prose(mask, by0, by1)
            ):
                break
            y0 = by0
            continue
        break
    return y0, y1


def vector_xy_bbox(
    mask: np.ndarray,
    prefer_bottom_band: bool = True,
    band_gap: int = 12,
    merge_gap: int = BAND_MERGE_GAP,
    min_figure_height: int = MIN_FIGURE_BAND_HEIGHT,
) -> tuple[int, int, int, int] | None:
    """Return inclusive (x0, y0, x1, y1) ink bbox from row/column projections."""
    rows = np.any(mask, axis=1)
    if not rows.any():
        return None

    if prefer_bottom_band:
        bands = _row_bands(rows, min_gap=band_gap)
        y0, y1 = _merge_bottom_figure_bands(
            bands,
            merge_gap=merge_gap,
            min_figure_height=min_figure_height,
            mask=mask,
        )
        cols = np.any(mask[y0 : y1 + 1], axis=0)
    else:
        y_idx = np.flatnonzero(rows)
        y0, y1 = int(y_idx[0]), int(y_idx[-1])
        cols = np.any(mask, axis=0)

    if not cols.any():
        return None

    x_idx = np.flatnonzero(cols)
    return int(x_idx[0]), int(y0), int(x_idx[-1]), int(y1)


def crop_pil_image(
    img: Image.Image,
    margin: int = DEFAULT_MARGIN,
    threshold: int = DEFAULT_THRESHOLD,
    prefer_bottom_band: bool = True,
    margin_left: int | None = None,
) -> tuple[Image.Image, tuple[int, int, int, int] | None]:
    """In-memory trim whitespace around ink and ensure uniform margin padding.

    Returns ``(result_image, content_box_xyxy_exclusive)`` or ``(img, None)`` if no ink.
    """
    mask = _ink_mask(img, threshold=threshold)
    bbox = vector_xy_bbox(mask, prefer_bottom_band=prefer_bottom_band)
    if bbox is None:
        return img, None

    x0, y0, x1, y1 = bbox
    m_left_target = DEFAULT_MARGIN_LEFT if margin_left is None else margin_left
    use_left = min(x0, m_left_target)
    use_top = min(y0, margin)
    use_right = min(img.width - (x1 + 1), margin)
    use_bottom = min(img.height - (y1 + 1), margin)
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

    content_box = (
        use_left + need_left,
        use_top + need_top,
        use_left + need_left + (x1 - x0 + 1),
        use_top + need_top + (y1 - y0 + 1),
    )
    return canvas, content_box


def save_image_lossless(
    img: Image.Image,
    dest: str,
    compress_level: int = DEFAULT_PNG_COMPRESS_LEVEL,
) -> None:
    ext = os.path.splitext(dest)[1].lower()
    if ext in (".jpg", ".jpeg"):
        img.save(dest, quality=95)
    elif ext == ".png":
        img.save(dest, format="PNG", compress_level=compress_level)
    else:
        img.save(dest)


def crop_image_file(
    path: str,
    out_path: str | None = None,
    margin: int = DEFAULT_MARGIN,
    threshold: int = DEFAULT_THRESHOLD,
    prefer_bottom_band: bool = True,
    margin_left: int | None = None,
    write_vectors: bool = False,
) -> tuple[str, tuple[int, int, int, int] | None]:
    """Trim whitespace around ink and ensure uniform margin padding.

    ``write_vectors`` is kept as a no-op parameter for caller compatibility.
    Returns (output_path, content_box_xyxy_exclusive) or (path, None) if no ink.
    """
    _ = write_vectors
    with Image.open(path) as raw_img:
        raw_img.load()
        canvas, content_box = crop_pil_image(
            raw_img,
            margin=margin,
            threshold=threshold,
            prefer_bottom_band=prefer_bottom_band,
            margin_left=margin_left,
        )
        dest = out_path or path
        if content_box is None:
            if out_path and out_path != path:
                save_image_lossless(raw_img, dest)
            return dest, None
        save_image_lossless(canvas, dest)
    return dest, content_box


def crop_path_or_dir(
    target: str,
    margin: int = DEFAULT_MARGIN,
    threshold: int = DEFAULT_THRESHOLD,
    pattern: str = "fig_*.png",
    prefer_bottom_band: bool = True,
) -> list[tuple[str, tuple[int, int, int, int] | None]]:
    """Crop a single image file or all matching files under a directory."""
    if os.path.isfile(target):
        return [
            crop_image_file(
                target,
                margin=margin,
                threshold=threshold,
                prefer_bottom_band=prefer_bottom_band,
            )
        ]
    if not os.path.isdir(target):
        raise FileNotFoundError(target)
    files = sorted(glob.glob(os.path.join(target, pattern)))
    files += sorted(glob.glob(os.path.join(target, "*", pattern)))
    seen: set[str] = set()
    unique_files: list[str] = []
    for f in files:
        if f not in seen:
            seen.add(f)
            unique_files.append(f)

    def _run_one(f: str) -> tuple[str, tuple[int, int, int, int] | None]:
        return crop_image_file(
            f,
            margin=margin,
            threshold=threshold,
            prefer_bottom_band=prefer_bottom_band,
        )

    if len(unique_files) >= 4:
        max_w = min(8, os.cpu_count() or 4, len(unique_files))
        with ThreadPoolExecutor(max_workers=max_w) as pool:
            return list(pool.map(_run_one, unique_files))
    return [_run_one(f) for f in unique_files]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Trim whitespace and pad uniform margins around figure/table ink"
    )
    parser.add_argument("path", help="Image file or directory (e.g. output/<book>/images)")
    parser.add_argument("--margin", type=int, default=DEFAULT_MARGIN)
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    parser.add_argument("--pattern", default="fig_*.png", help="Glob when path is a directory")
    parser.add_argument(
        "--no-prefer-bottom-band",
        action="store_true",
        help="Use full vertical ink span (no body-text band drop)",
    )
    args = parser.parse_args()

    try:
        results = crop_path_or_dir(
            args.path,
            margin=args.margin,
            threshold=args.threshold,
            pattern=args.pattern,
            prefer_bottom_band=not args.no_prefer_bottom_band,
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
