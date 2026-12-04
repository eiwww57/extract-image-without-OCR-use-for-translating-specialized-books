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
from concurrent.futures import ThreadPoolExecutor
import glob
import json
import os
import sys

import numpy as np
from PIL import Image

from vector_bbox_crop import (
    DEFAULT_MARGIN,
    DEFAULT_THRESHOLD,
    _ink_mask,
    crop_image_file,
    crop_pil_image,
    save_image_lossless,
)


def _spans_1d(flags: np.ndarray, min_gap: int = 1) -> list[tuple[int, int]]:
    idx = np.flatnonzero(flags)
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


def _row_bands(ink: np.ndarray) -> list[tuple[int, int]]:
    return _spans_1d(np.any(ink, axis=1), min_gap=1)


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


def find_top_heading_band_trim(
    ink: np.ndarray,
    *,
    max_heading_height: int = 64,
    max_band_top: int = 64,
    min_gap: int = 10,
    white_pad: int = 8,
) -> int | None:
    """Return new crop_top (inclusive y) for selective trimming of a top heading/sliver block.

    Groups consecutive thin top bands separated by small gaps (< min_gap), such as a 2px
    clipped glyph sliver above a bold heading line, and trims them when clearly separated
    from a substantially taller main artwork below.
    """
    bands = _row_bands(ink)
    if len(bands) < 2:
        return None
    if bands[0][0] > max_band_top:
        return None

    k = 0
    while k + 1 < len(bands):
        gap = bands[k + 1][0] - bands[k][1] - 1
        if gap >= min_gap:
            break
        merged_h = bands[k + 1][1] - bands[0][0] + 1
        if merged_h > max_heading_height:
            return None
        k += 1

    if k + 1 >= len(bands):
        return None

    heading_h = bands[k][1] - bands[0][0] + 1
    b_next = bands[k + 1]
    gap = b_next[0] - bands[k][1] - 1
    body_h = bands[-1][1] - b_next[0] + 1
    if (
        heading_h <= max_heading_height
        and gap >= min_gap
        and body_h >= max(48, heading_h * 2)
    ):
        return max(0, b_next[0] - white_pad)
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
    return _spans_1d(np.any(ink, axis=0), min_gap=min_gap)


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
        new_right = min(w, b_keep[1] + 1 + white_pad)
        # Safety: never trim away a wider main graphic leaving only a thin margin bar
        if new_right < 48 or (w - new_right) > new_right:
            return None
        return new_right
    return None


def find_left_body_band_trim(
    ink: np.ndarray,
    *,
    min_gap: int = 48,
    max_line_height: int = 42,
    white_pad: int = 8,
) -> int | None:
    """Return inclusive crop_left if a detached prose column sits on the left side."""
    w = ink.shape[1]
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
        new_left = max(0, b_keep[0] - white_pad)
        if (w - new_left) < 48 or new_left > (w - new_left):
            return None
        return new_left
    return None


def trim_clipped_body_bands_pil(
    img: Image.Image,
    image_name: str = "image.png",
    *,
    threshold: int = DEFAULT_THRESHOLD,
    margin: int = DEFAULT_MARGIN,
    prefer_bottom_band: bool = True,
    trim_top_heading: bool = False,
    max_heading_height: int = 64,
) -> tuple[Image.Image, dict]:
    """In-memory trim of short edge body-text bands; re-polishes with crop_pil_image."""
    rgb = img if img.mode == "RGB" else img.convert("RGB")
    mask = _ink_mask(rgb, threshold=threshold)
    top = find_top_body_band_trim(mask)
    if trim_top_heading:
        heading_top = find_top_heading_band_trim(
            mask, max_heading_height=max_heading_height
        )
        if heading_top is not None:
            top = heading_top if top is None else max(top, heading_top)
    bottom = find_bottom_body_band_trim(mask)
    left_trim = find_left_body_band_trim(mask)
    right_trim = find_right_body_band_trim(mask)
    report: dict = {
        "image": image_name,
        "action": "none",
        "top_trim": top,
        "bottom_trim": bottom,
        "left_trim": left_trim,
        "right_trim": right_trim,
    }
    if top is None and bottom is None and left_trim is None and right_trim is None:
        report["resolved"] = False
        return rgb, report

    left, upper, right, lower = 0, 0, rgb.width, rgb.height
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
        return rgb, report

    cropped = rgb.crop((left, upper, right, lower))
    polished, _ = crop_pil_image(
        cropped,
        margin=margin,
        threshold=threshold,
        prefer_bottom_band=prefer_bottom_band,
    )
    report["action"] = "A_trim"
    report["resolved"] = True
    report["crop_box_xyxy"] = [left, upper, right, lower]
    return polished, report


def write_clip_issues_sidecar(path: str, report: dict) -> str:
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
    return side


def trim_clipped_body_bands(
    path: str,
    *,
    threshold: int = DEFAULT_THRESHOLD,
    margin: int = DEFAULT_MARGIN,
    write_vectors: bool = True,
    prefer_bottom_band: bool = True,
    trim_top_heading: bool = False,
    max_heading_height: int = 64,
    dry_run: bool = False,
) -> dict:
    """Trim short edge body-text bands (top/bottom/left/right); re-polish with vector_bbox_crop."""
    _ = write_vectors
    with Image.open(path) as raw:
        img = raw.convert("RGB")
    polished, report = trim_clipped_body_bands_pil(
        img,
        image_name=os.path.basename(path),
        threshold=threshold,
        margin=margin,
        prefer_bottom_band=prefer_bottom_band,
        trim_top_heading=trim_top_heading,
        max_heading_height=max_heading_height,
    )
    if not report.get("resolved"):
        return report

    if not dry_run:
        save_image_lossless(polished, path)
        report["sidecar"] = write_clip_issues_sidecar(path, report)
    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Trim clipped body-text bands from figure PNGs (option A)"
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="One or more image files or directories",
    )
    parser.add_argument(
        "--files-from",
        default=None,
        help="Text file listing one PNG path per line to selectively re-crop",
    )
    parser.add_argument("--pattern", default="fig_*.png", help="Glob when path is a directory")
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    parser.add_argument("--margin", type=int, default=DEFAULT_MARGIN)
    parser.add_argument(
        "--trim-top-heading",
        action="store_true",
        help="Selective mode: also trim multi-band bold heading blocks at top of image",
    )
    parser.add_argument(
        "--max-heading-height",
        type=int,
        default=64,
        help="Max combined height (px) of top heading block in --trim-top-heading mode",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report detected trim boxes without overwriting PNGs",
    )
    args = parser.parse_args()

    raw_inputs = list(args.paths)
    if args.files_from:
        if not os.path.isfile(args.files_from):
            print(f"ERROR: Not found: {args.files_from}")
            sys.exit(1)
        with open(args.files_from, encoding="utf-8") as fh:
            for line in fh:
                s = line.strip()
                if s and not s.startswith("#"):
                    raw_inputs.append(s)

    if not raw_inputs:
        parser.error("Provide at least one path or --files-from")

    files: list[str] = []
    seen: set[str] = set()
    for p in raw_inputs:
        if os.path.isfile(p):
            norm = os.path.normpath(p)
            if norm not in seen:
                seen.add(norm)
                files.append(p)
        elif os.path.isdir(p):
            matched = sorted(glob.glob(os.path.join(p, args.pattern)))
            matched += sorted(glob.glob(os.path.join(p, "*", args.pattern)))
            for m in matched:
                norm = os.path.normpath(m)
                if norm not in seen:
                    seen.add(norm)
                    files.append(m)
        else:
            print(f"ERROR: Not found: {p}")
            sys.exit(1)

    if not files:
        print("WARN: No matching files")
        sys.exit(0)

    def _run_one(f: str) -> tuple[str, dict]:
        return f, trim_clipped_body_bands(
            f,
            threshold=args.threshold,
            margin=args.margin,
            trim_top_heading=args.trim_top_heading,
            max_heading_height=args.max_heading_height,
            dry_run=args.dry_run,
        )

    if len(files) >= 4:
        max_w = min(8, os.cpu_count() or 4, len(files))
        with ThreadPoolExecutor(max_workers=max_w) as pool:
            pairs = list(pool.map(_run_one, files))
    else:
        pairs = [_run_one(f) for f in files]

    n_ok = 0
    for f, rep in pairs:
        if rep.get("resolved"):
            n_ok += 1
            print(f"TRIM: {f} -> {rep.get('crop_box_xyxy')}")
        else:
            print(f"SKIP: {f} ({rep.get('action')})")
    print(f"Done: trimmed {n_ok}/{len(files)}")


if __name__ == "__main__":
    main()
