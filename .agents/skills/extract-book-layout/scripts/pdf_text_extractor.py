import argparse
import os
import re
import sys

import pymupdf


def slugify(title: str, max_len: int = 48) -> str:
    """Convert chapter title into a safe ASCII filename slug."""
    cleaned = re.sub(r"[^\w\s-]", "", title, flags=re.ASCII)
    cleaned = re.sub(r"[-\s]+", "_", cleaned.strip())
    return cleaned[:max_len].strip("_") or "Section"


def is_running_header_or_footer(line: str) -> bool:
    """Detect common O'Reilly / Stewart / technical book running headers and footers (edge lines only)."""
    s = line.strip()
    if not s:
        return False
    if re.match(r"^(?:\d+|[ivxlcdm]+)$", s, re.IGNORECASE):
        return True
    if re.match(r"^(?:\d+|[ivxlcdm]+)\s*\|\s*.+$", s, re.IGNORECASE):
        return True
    if re.match(r"^.+?\s*\|\s*(?:\d+|[ivxlcdm]+)$", s, re.IGNORECASE):
        return True
    if re.match(r"^(?:\d+\s+)?(?:CHAPTER\s+\d+|SECTION\s+\d+(?:\.\d+)?)\b.*$", s):
        return True
    return False


def extract_page_raw_text(page: pymupdf.Page) -> str:
    """Extract text from a PDF page using coordinates so mid-page numbers/symbols are never dropped."""
    page_h = max(1.0, float(page.rect.height))
    top_limit = page_h * 0.075
    bot_limit = page_h * 0.935

    data = page.get_text("dict")
    raw_items: list[tuple[float, float, float, float, str, float]] = []
    for block in data.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            if not spans:
                continue
            txt = "".join(sp.get("text", "") for sp in spans)
            stripped = txt.strip()
            if not stripped:
                continue
            x0, y0, x1, y1 = line["bbox"]
            max_size = max(float(sp.get("size", 10.0)) for sp in spans)
            # Only apply header/footer filter in top/bottom page margins (and small/normal font size)
            is_edge = (y1 <= top_limit or y0 >= bot_limit) and max_size <= 12.0
            if is_edge and is_running_header_or_footer(stripped):
                continue
            raw_items.append((x0, y0, x1, y1, stripped, max_size))

    if not raw_items:
        return ""

    # Group horizontally aligned short cells on the same row (e.g. horizontal/margin tables)
    out_lines: list[str] = []
    i = 0
    n = len(raw_items)
    while i < n:
        x0, y0, x1, y1, txt, sz = raw_items[i]
        row = [(x0, x1, txt)]
        j = i + 1
        while j < n:
            nx0, ny0, nx1, ny1, ntxt, _ = raw_items[j]
            if abs(ny0 - y0) <= 2.8 and len(txt) <= 24 and len(ntxt) <= 24:
                row.append((nx0, nx1, ntxt))
                j += 1
            else:
                break
        if len(row) >= 3:
            row.sort(key=lambda item: item[0])
            out_lines.append(" | ".join(c[2] for c in row))
            i = j
        else:
            out_lines.append(txt)
            i += 1
        # Insert paragraph break on vertical gaps
        if i < n and raw_items[i][1] - y1 > max(6.5, sz * 0.65):
            out_lines.append("")

    return clean_page_text("\n".join(out_lines), filter_headers=False)


def clean_page_text(raw_text: str, filter_headers: bool = True) -> str:
    """Clean hyphenation, running headers/footers (at page edges only), and normalize paragraphs."""
    lines = raw_text.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    if filter_headers and lines:
        non_empty_idxs = [idx for idx, ln in enumerate(lines) if ln.strip()]
        edge_idxs = set(non_empty_idxs[:3] + non_empty_idxs[-2:])
        filtered = [
            ln
            for idx, ln in enumerate(lines)
            if not (idx in edge_idxs and is_running_header_or_footer(ln))
        ]
    else:
        filtered = lines

    merged_lines: list[str] = []
    for ln in filtered:
        s = ln.rstrip()
        if not s:
            merged_lines.append("")
            continue

        # Join soft/hard hyphenated words split across lines
        if merged_lines and merged_lines[-1] and (
            merged_lines[-1].endswith("\u2010")
            or (
                merged_lines[-1].endswith("-")
                and len(merged_lines[-1]) >= 2
                and merged_lines[-1][-2].isalpha()
                and s[0].islower()
            )
        ):
            merged_lines[-1] = merged_lines[-1][:-1] + s.lstrip()
        else:
            merged_lines.append(s)

    paragraphs: list[str] = []
    buf: list[str] = []

    def flush_buf():
        if buf:
            text = " ".join(buf)
            text = re.sub(r"\s{2,}", " ", text).strip()
            if text:
                if re.match(r"^Figure\s+(?:\d+|I+)-\d+\.", text):
                    text = f"*{text}*"
                paragraphs.append(text)
            buf.clear()

    for ln in merged_lines:
        stripped = ln.strip()
        if not stripped:
            flush_buf()
            continue
        if stripped.startswith("•") or stripped.startswith("☐"):
            flush_buf()
            item = re.sub(r"^[•☐]\s*", "- ", stripped)
            buf.append(item)
            continue
        if re.match(r"^(?:CHAPTER\s+\d+|PART\s+[IVX]+|Preface|Index)\b", stripped):
            flush_buf()
            paragraphs.append(f"# {stripped}")
            continue
        buf.append(stripped)

    flush_buf()
    return "\n\n".join(paragraphs)


def get_chapter_ranges_from_toc(doc: pymupdf.Document) -> list[tuple[str, int, int]]:
    """Build (title, start_page_0idx, end_page_0idx_excl) ranges from level-1/2 TOC."""
    toc = doc.get_toc()
    if not toc:
        return []

    # Prefer level-1 entries; include level-2 if level-1 has only Parts
    top_entries = [(lvl, title.strip(), max(0, page - 1)) for lvl, title, page in toc if lvl == 1]
    chapters_lvl2 = [(lvl, title.strip(), max(0, page - 1)) for lvl, title, page in toc if lvl == 2]

    # If level-1 entries are mostly Parts (e.g., Part I, Part II) and level-2 has chapters, merge them
    if len(chapters_lvl2) > len(top_entries) and any(
        re.match(r"^(?:Part\s+[IVX]+|Chapter\s+\d+|\d+\.)", t, re.IGNORECASE) for _, t, _ in chapters_lvl2
    ):
        entries = sorted(
            [(t, p) for _, t, p in top_entries if not re.match(r"^Part\s+[IVX]+\b", t, re.IGNORECASE)]
            + [(t, p) for _, t, p in chapters_lvl2 if re.match(r"^(?:Chapter\s+\d+|\d+\.)", t, re.IGNORECASE)],
            key=lambda x: x[1],
        )
    else:
        entries = [(t, p) for _, t, p in top_entries]

    # Deduplicate same start page
    deduped: list[tuple[str, int]] = []
    seen_pages: set[int] = set()
    for title, start_p in entries:
        if start_p not in seen_pages:
            deduped.append((title, start_p))
            seen_pages.add(start_p)

    ranges: list[tuple[str, int, int]] = []
    total_pages = len(doc)
    for i, (title, start_p) in enumerate(deduped):
        end_p = deduped[i + 1][1] if i + 1 < len(deduped) else total_pages
        if end_p > start_p:
            ranges.append((title, start_p, end_p))
    return ranges


def get_chapter_ranges_fallback(doc: pymupdf.Document) -> list[tuple[str, int, int]]:
    """Fallback chapter splitter by scanning page text for Chapter/Preface headings."""
    markers: list[tuple[str, int]] = []
    for pno in range(len(doc)):
        text = doc[pno].get_text("text")
        for ln in text.splitlines()[:8]:
            s = ln.strip()
            if re.match(r"^(?:Preface|CHAPTER\s+\d+|Chapter\s+\d+|Index)\b", s):
                markers.append((s, pno))
                break

    if not markers:
        return [("Full_Book", 0, len(doc))]

    ranges: list[tuple[str, int, int]] = []
    for i, (title, start_p) in enumerate(markers):
        end_p = markers[i + 1][1] if i + 1 < len(markers) else len(doc)
        if end_p > start_p:
            ranges.append((title, start_p, end_p))
    return ranges


def extract_pdf_text(pdf_path: str, out_dir: str, skip_front_matter: bool = True) -> list[str]:
    """Extract PDF chapters to Markdown files in out_dir and return created file paths."""
    doc = pymupdf.open(pdf_path)
    os.makedirs(out_dir, exist_ok=True)

    ranges = get_chapter_ranges_from_toc(doc)
    if not ranges:
        ranges = get_chapter_ranges_fallback(doc)

    created_files: list[str] = []
    idx = 0
    for title, start_p, end_p in ranges:
        lower_t = title.lower()
        if skip_front_matter and any(
            k in lower_t for k in ("cover", "copyright", "table of contents", "colophon")
        ):
            continue

        page_chunks = []
        for pno in range(start_p, end_p):
            cleaned = extract_page_raw_text(doc[pno])
            if cleaned:
                page_chunks.append(cleaned)

        body = "\n\n".join(page_chunks).strip()
        if len(body) < 80:
            continue

        fname = f"{idx:02d}_{slugify(title)}.md"
        out_path = os.path.join(out_dir, fname)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(f"# {title}\n\n{body}\n")
        created_files.append(out_path)
        idx += 1

    return created_files


def main():
    parser = argparse.ArgumentParser(description="Extract PDF book chapters into Markdown files.")
    parser.add_argument("pdf_path", help="Path to source .pdf file")
    parser.add_argument("--out-dir", default="raw", help="Output directory for raw Markdown chapters")
    parser.add_argument(
        "--include-front-matter",
        action="store_true",
        help="Include Cover, Copyright, Table of Contents, and Colophon sections",
    )
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"ERROR: File not found: {args.pdf_path}")
        sys.exit(1)

    files = extract_pdf_text(
        args.pdf_path,
        args.out_dir,
        skip_front_matter=not args.include_front_matter,
    )
    print(f"OK: Extracted {len(files)} chapter file(s) to '{args.out_dir}/'")


if __name__ == "__main__":
    main()
