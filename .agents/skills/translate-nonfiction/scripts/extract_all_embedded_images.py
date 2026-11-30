"""Extract all embedded raster images from a PDF with quality-first options.

Modes:
- render (default): render page crop by image bbox at higher zoom (prettier output)
- raw: dump original embedded image bytes from xref

Unlike caption-based scripts, this extracts *all* embedded rasters and does not
require Figure/Table labels. Vector-only drawings are still not extracted.

Render mode expands the clip for nearby short labels (axis marks Ox/Oy, ticks)
and post-trims with vector_bbox_crop using a generous margin so labels are kept.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

import pymupdf


# Short figure labels near a raster (axis letters, point names) — not body prose.
_SHORT_LABEL_RE = re.compile(r"^[\w\s=()\[\]{}.+\-−–—,./^\\′″°≤≥≠≈]+$", re.UNICODE)


def _expand_clip_for_nearby_labels(
    page: pymupdf.Page,
    clip: pymupdf.Rect,
    pad: float,
) -> pymupdf.Rect:
    """Grow image bbox to include nearby short labels (Ox/Oy, tick numbers)."""
    u = pymupdf.Rect(clip)
    halo_x = max(pad, 36.0)
    halo_y = max(pad, 28.0)
    y0 = clip.y0 - halo_y
    y1 = clip.y1 + halo_y
    x0 = clip.x0 - halo_x
    x1 = clip.x1 + halo_x
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = "".join(s.get("text", "") for s in spans).strip()
            if not raw or len(raw) > 40:
                continue
            if not _SHORT_LABEL_RE.match(raw):
                continue
            for span in spans:
                r = pymupdf.Rect(span["bbox"])
                if r.width > 100 or r.height > 22:
                    continue
                if r.y1 < y0 or r.y0 > y1 or r.x1 < x0 or r.x0 > x1:
                    continue
                # Skip long body lines that only graze the halo
                if r.width > 72 and r.x0 > page.rect.width * 0.28:
                    continue
                u |= r
    return u


def extract_all_embedded_images(
    pdf_path: str,
    out_dir: str,
    page_start: int = 0,
    page_end: int | None = None,
    min_width: int = 40,
    min_height: int = 40,
    mode: str = "render",
    zoom: float = 3.0,
    pad: float = 12.0,
    trim: bool = True,
    trim_margin: int | None = None,
    dedupe_xref: bool = False,
    force: bool = True,
) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    end = page_end if page_end is not None else len(doc)
    end = min(end, len(doc))
    os.makedirs(out_dir, exist_ok=True)

    seen_xrefs: set[int] = set()
    records: list[dict] = []

    crop_image_file = None
    default_margin = 24
    if mode == "render" and trim:
        try:
            from vector_bbox_crop import DEFAULT_MARGIN, crop_image_file as _crop

            crop_image_file = _crop
            default_margin = DEFAULT_MARGIN
        except Exception:
            crop_image_file = None
    margin = default_margin if trim_margin is None else trim_margin

    for pno in range(max(0, page_start), end):
        page = doc[pno]
        infos = page.get_image_info(xrefs=True)
        for idx, im in enumerate(infos, 1):
            xref = int(im.get("xref") or 0)
            if dedupe_xref and xref in seen_xrefs:
                continue
            try:
                info = doc.extract_image(xref)
            except Exception:
                continue

            w = int(info.get("width") or 0)
            h = int(info.get("height") or 0)
            if w < min_width or h < min_height:
                continue

            seen_xrefs.add(xref)
            ext = (info.get("ext") or "bin").lower()
            bbox = im.get("bbox")
            file_ext = "png" if mode == "render" else ext
            fname = f"embed_p{pno + 1:04d}_i{idx:03d}_x{xref}.{file_ext}"
            out_path = os.path.join(out_dir, fname)
            if force or not os.path.exists(out_path):
                if mode == "render" and bbox:
                    clip = pymupdf.Rect(bbox)
                    # Pad first, then pull in nearby short labels (Ox/Oy).
                    clip = pymupdf.Rect(
                        max(page.rect.x0, clip.x0 - pad),
                        max(page.rect.y0, clip.y0 - pad),
                        min(page.rect.x1, clip.x1 + pad),
                        min(page.rect.y1, clip.y1 + pad),
                    )
                    clip = _expand_clip_for_nearby_labels(page, clip, pad)
                    clip &= page.rect
                    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, alpha=False)
                    pix.save(out_path)
                    if crop_image_file is not None:
                        try:
                            # Embedded clip rarely includes body text above; keep full ink.
                            crop_image_file(
                                out_path,
                                margin=margin,
                                prefer_bottom_band=False,
                            )
                        except Exception:
                            pass
                else:
                    with open(out_path, "wb") as f:
                        f.write(info["image"])

            records.append(
                {
                    "file": fname,
                    "page": pno + 1,
                    "index_on_page": idx,
                    "xref": xref,
                    "width": w,
                    "height": h,
                    "ext": ext,
                    "mode": mode,
                    "bbox": list(bbox) if bbox else None,
                }
            )

    doc.close()

    manifest_path = os.path.join(out_dir, "embedded_images_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(
            {"pdf": os.path.basename(pdf_path), "count": len(records), "images": records},
            f,
            indent=2,
            ensure_ascii=False,
        )
    return records


def main():
    parser = argparse.ArgumentParser(
        description="Extract all embedded raster images from a PDF (quality-first)"
    )
    parser.add_argument("pdf_path", help="Source PDF")
    parser.add_argument(
        "--out-dir",
        required=True,
        help="Output directory (e.g. output/<book>/images/embedded)",
    )
    parser.add_argument("--page-start", type=int, default=0, help="Inclusive 0-based start page")
    parser.add_argument("--page-end", type=int, help="Exclusive 0-based end page")
    parser.add_argument("--min-width", type=int, default=40, help="Skip images narrower than this")
    parser.add_argument("--min-height", type=int, default=40, help="Skip images shorter than this")
    parser.add_argument(
        "--mode",
        choices=("render", "raw"),
        default="render",
        help="render: page crop by bbox (default); raw: original embedded bytes",
    )
    parser.add_argument("--zoom", type=float, default=3.0, help="Render zoom when --mode render")
    parser.add_argument(
        "--pad",
        type=float,
        default=12.0,
        help="Padding (pt) around bbox when --mode render (keeps nearby labels)",
    )
    parser.add_argument(
        "--no-trim",
        action="store_true",
        help="Skip content-aware post-trim (vector_bbox_crop)",
    )
    parser.add_argument(
        "--trim-margin",
        type=int,
        default=None,
        help="Post-trim padding px around ink (default: vector_bbox_crop DEFAULT_MARGIN)",
    )
    parser.add_argument(
        "--dedupe-xref",
        action="store_true",
        help="Keep only first occurrence of each image xref",
    )
    parser.add_argument("--no-force", action="store_true", help="Do not overwrite existing files")
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    records = extract_all_embedded_images(
        args.pdf_path,
        args.out_dir,
        page_start=args.page_start,
        page_end=args.page_end,
        min_width=args.min_width,
        min_height=args.min_height,
        mode=args.mode,
        zoom=args.zoom,
        pad=args.pad,
        trim=not args.no_trim,
        trim_margin=args.trim_margin,
        dedupe_xref=args.dedupe_xref,
        force=not args.no_force,
    )
    print(f"OK: Extracted {len(records)} embedded image(s) to '{args.out_dir}/'")
    print("OK: Wrote embedded_images_manifest.json")


if __name__ == "__main__":
    main()
