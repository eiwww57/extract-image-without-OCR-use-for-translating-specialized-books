"""Extract all embedded raster images from a PDF with quality-first options.

Modes:
- render (default): render page crop by image bbox at higher zoom (prettier output)
- raw: dump original embedded image bytes from xref

Unlike caption-based scripts, this extracts *all* embedded rasters and does not
require Figure/Table labels. Vector-only drawings are still not extracted.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

import pymupdf


def extract_all_embedded_images(
    pdf_path: str,
    out_dir: str,
    page_start: int = 0,
    page_end: int | None = None,
    min_width: int = 40,
    min_height: int = 40,
    mode: str = "render",
    zoom: float = 3.0,
    pad: float = 0.0,
    dedupe_xref: bool = False,
    force: bool = True,
) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    end = page_end if page_end is not None else len(doc)
    end = min(end, len(doc))
    os.makedirs(out_dir, exist_ok=True)

    seen_xrefs: set[int] = set()
    records: list[dict] = []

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
                    clip = pymupdf.Rect(
                        max(page.rect.x0, clip.x0 - pad),
                        max(page.rect.y0, clip.y0 - pad),
                        min(page.rect.x1, clip.x1 + pad),
                        min(page.rect.y1, clip.y1 + pad),
                    )
                    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, alpha=False)
                    pix.save(out_path)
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
    parser.add_argument("--pad", type=float, default=0.0, help="Padding (pt) around bbox when --mode render")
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
        dedupe_xref=args.dedupe_xref,
        force=not args.no_force,
    )
    print(f"OK: Extracted {len(records)} embedded image(s) to '{args.out_dir}/'")
    print("OK: Wrote embedded_images_manifest.json")


if __name__ == "__main__":
    main()
