import argparse
import glob
import os
import re
import sys

import pymupdf


_FIG_BLOCK_RE = re.compile(r"^\s*Figure\s+((?:\d+|I+)-\d+)\.")


def extract_pdf_figures(pdf_path: str, images_dir: str) -> dict[str, str]:
    """Extract embedded raster figures from a PDF matched to 'Figure X-Y.' captions."""
    doc = pymupdf.open(pdf_path)
    try:
        os.makedirs(images_dir, exist_ok=True)
        extracted: dict[str, str] = {}

        for page in doc:
            caps = []
            for block in page.get_text("blocks"):
                match = _FIG_BLOCK_RE.match(block[4].strip())
                if match:
                    caps.append((match.group(1), block[:4]))

            if not caps:
                continue

            imgs = [
                im
                for im in page.get_image_info(xrefs=True)
                if im["width"] > 80 and im["height"] > 50
            ]
            used_xrefs: set[int] = set()

            for fig_id, cb in sorted(caps, key=lambda item: item[1][1]):
                cands = [
                    im
                    for im in imgs
                    if im["bbox"][3] <= cb[3] + 20 and im["xref"] not in used_xrefs
                ]
                if not cands:
                    cands = [im for im in imgs if im["bbox"][3] <= cb[3] + 20]
                if not cands:
                    continue

                best = min(cands, key=lambda im: abs(cb[1] - im["bbox"][3]))
                used_xrefs.add(best["xref"])
                info = doc.extract_image(best["xref"])
                fid_clean = fig_id.replace("-", "_")
                fname = f"fig_{fid_clean}.{info['ext']}"
                with open(os.path.join(images_dir, fname), "wb") as f:
                    f.write(info["image"])
                extracted[fig_id] = fname

        return extracted
    finally:
        doc.close()


def insert_figures_into_md(md_dir: str, extracted: dict[str, str]) -> tuple[int, list[str]]:
    """Insert extracted figure links above matching 'Hình X-Y' caption lines in Markdown files."""
    pat = re.compile(r"^[\s>*\[\]\(_]*Hình\s+((?:\d+|I+)-\d+)[\]\*_]*[\.\:\s]")
    inserted: set[str] = set()

    for md_path in sorted(glob.glob(os.path.join(md_dir, "*.md"))):
        with open(md_path, "r", encoding="utf-8") as f:
            txt = f.read()

        lines = txt.splitlines()
        new_lines = []
        changed = False

        for line in lines:
            match = pat.match(line)
            if match:
                fid = match.group(1)
                if fid in extracted and fid not in inserted:
                    img_file = extracted[fid]
                    if f"images/{img_file}" not in txt:
                        new_lines.append(f"![Hình {fid}](images/{img_file})")
                        new_lines.append("")
                        changed = True
                    inserted.add(fid)
            new_lines.append(line)

        if changed:
            with open(md_path, "w", encoding="utf-8") as f:
                f.write("\n".join(new_lines) + "\n")

    not_inserted = sorted(set(extracted) - inserted)
    return len(inserted), not_inserted


def main():
    parser = argparse.ArgumentParser(
        description="Extract figure images from PDF using pre-installed PyMuPDF and insert into translated Markdown."
    )
    parser.add_argument("pdf_path", help="Path to source .pdf file")
    parser.add_argument(
        "--out-dir",
        help="Directory to save extracted images (default: <md-dir>/images or ./images)",
    )
    parser.add_argument(
        "--md-dir",
        help="Optional directory of translated .md files to auto-insert figure links above captions",
    )
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    images_dir = args.out_dir or (
        os.path.join(args.md_dir, "images") if args.md_dir else "images"
    )
    extracted = extract_pdf_figures(args.pdf_path, images_dir)
    print(f"OK: Extracted {len(extracted)} figure(s) to '{images_dir}/'")

    if args.md_dir:
        inserted_count, not_inserted = insert_figures_into_md(args.md_dir, extracted)
        print(f"OK: Matched/inserted {inserted_count}/{len(extracted)} figure(s) in '{args.md_dir}/'")
        if not_inserted:
            print(f"WARN: Not auto-matched in Markdown ({len(not_inserted)}): {not_inserted}")


if __name__ == "__main__":
    main()
