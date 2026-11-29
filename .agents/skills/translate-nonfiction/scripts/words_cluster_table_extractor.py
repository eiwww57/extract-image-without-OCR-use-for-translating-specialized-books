"""Extract PDF tables near 'Table N' captions (words-cluster + find_tables fallback).

Method B: cluster words below a Table caption into a grid (good for narrow margin tables).
Method A: PyMuPDF find_tables when it yields a clean grid.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

import pymupdf

from caption_clip_figure_extractor import content_page_limit

TABLE_CAPTION_RE = re.compile(r"(?i)\bTable\s+(\d+)\b")


def _cluster_rows(words: list[tuple], y_tol: float = 4.0) -> list[list[tuple]]:
    if not words:
        return []
    ordered = sorted(words, key=lambda w: (w[1], w[0]))
    rows: list[list[tuple]] = [[ordered[0]]]
    for w in ordered[1:]:
        if abs(w[1] - rows[-1][0][1]) <= y_tol:
            rows[-1].append(w)
        else:
            rows.append([w])
    for row in rows:
        row.sort(key=lambda w: w[0])
    return rows


def _rows_to_matrix(rows: list[list[tuple]], x_gap: float = 18.0) -> list[list[str]]:
    matrix: list[list[str]] = []
    for row in rows:
        cols: list[list[str]] = [[row[0][4]]]
        prev_x1 = row[0][2]
        for w in row[1:]:
            if w[0] - prev_x1 > x_gap:
                cols.append([w[4]])
            else:
                cols[-1].append(w[4])
            prev_x1 = w[2]
        matrix.append([" ".join(c).replace("\u2002", " ").strip() for c in cols])
    return matrix


def _looks_like_prose(cell: str) -> bool:
    cell = cell.strip()
    if len(cell) > 28:
        return True
    letters = sum(ch.isalpha() for ch in cell)
    spaces = cell.count(" ")
    return letters >= 8 and spaces >= 2


def _drop_prose_columns(matrix: list[list[str]]) -> list[list[str]]:
    if not matrix:
        return matrix
    width = max(len(r) for r in matrix)
    rows = [r + [""] * (width - len(r)) for r in matrix]
    keep: list[int] = []
    for c in range(width):
        col = [rows[r][c] for r in range(len(rows))]
        prose_hits = sum(1 for cell in col if _looks_like_prose(cell))
        if prose_hits <= max(1, len(col) // 4):
            keep.append(c)
    if not keep:
        return matrix
    return [[row[c] for c in keep] for row in rows]


def _merge_multiline_header(matrix: list[list[str]]) -> list[list[str]]:
    """Merge a 2-line header when first data-looking row is still textual."""
    if len(matrix) < 3:
        return matrix
    r0, r1 = matrix[0], matrix[1]
    if len(r0) != len(r1):
        return matrix

    def numericish(cell: str) -> bool:
        s = cell.replace(",", "").replace(".", "").replace(" ", "")
        s = s.replace(",", "").replace("<", "").replace(">", "").replace("∙", "")
        return bool(s) and (s.replace("-", "").isdigit() or s in {"…", "..."})

    if any(numericish(c) for c in r1):
        return matrix
    if not any(numericish(c) for c in matrix[2]):
        return matrix
    merged = [(" ".join(x for x in (a, b) if x)).strip() for a, b in zip(r0, r1)]
    return [merged] + matrix[2:]


def extract_table_words_near_caption(
    page: pymupdf.Page, caption_rect: pymupdf.Rect, max_height: float = 280.0
) -> list[list[str]] | None:
    """Method B: cluster words below a Table N caption into a grid."""
    words = page.get_text("words") or []
    y0 = caption_rect.y1
    y1 = min(page.rect.y1, y0 + max_height)
    # Narrow margin tables are typically ~110–140 pt wide
    x0 = max(0, caption_rect.x0 - 12)
    x1 = min(page.rect.x1, caption_rect.x0 + 140)

    region = [
        w
        for w in words
        if w[1] >= y0 - 2 and w[3] <= y1 and w[0] >= x0 - 2 and w[2] <= x1 + 8
    ]
    region = [w for w in region if w[1] > caption_rect.y1 + 2]
    if len(region) < 4:
        return None

    rows = _cluster_rows(region)
    matrix = _rows_to_matrix(rows, x_gap=14.0)
    matrix = [r for r in matrix if len(r) >= 1]
    matrix = _drop_prose_columns(matrix)
    matrix = [r for r in matrix if any(c.strip() for c in r)]
    matrix = _merge_multiline_header(matrix)
    matrix = [r for r in matrix if len(r) >= 2 or (len(r) == 1 and len(matrix[0]) == 1)]
    # Require at least header + one data row with 2 columns
    if len(matrix) < 2 or max(len(r) for r in matrix) < 2:
        return None
    return matrix


def normalize_find_tables_extract(raw: list[list[str | None]]) -> list[list[str]] | None:
    """Method A fallback: expand cells that contain newline-joined columns."""
    if not raw:
        return None

    if len(raw) == 2 and raw[0] and raw[1]:
        headers = [((c or "").replace("\n", " ")).strip() for c in raw[0]]
        cols = [(c or "").split("\n") for c in raw[1]]
        if len(cols) >= 2 and all(len(c) == len(cols[0]) for c in cols):
            n = len(cols[0])
            out = [headers[: len(cols)]]
            for i in range(n):
                row = [cols[j][i].strip() for j in range(len(cols))]
                if all(cell in {"", "∙", ".", "…", "..."} for cell in row):
                    continue
                out.append(row)
            if len(out) >= 2:
                return out

    cleaned = [[((c or "").replace("\n", " ")).strip() for c in row] for row in raw]
    if len(cleaned) >= 2 and all(len(r) >= 2 for r in cleaned[: min(3, len(cleaned))]):
        return cleaned
    return None


def _best_find_table(page: pymupdf.Page, caption_rect: pymupdf.Rect):
    try:
        tabs = page.find_tables()
    except Exception:
        return None
    if not tabs or not tabs.tables:
        return None
    best = None
    best_dist = 1e9
    for tab in tabs.tables:
        bb = tab.bbox
        if bb[1] < caption_rect.y0 - 10:
            continue
        dist = abs(bb[1] - caption_rect.y1)
        if dist < best_dist:
            best_dist = dist
            best = tab
    return best


def extract_tables_from_page(page: pymupdf.Page) -> dict[str, tuple[list[list[str]], str]]:
    """Return map table_id -> (matrix, method)."""
    text = page.get_text("text") or ""
    found: dict[str, tuple[list[list[str]], str]] = {}
    seen_ids: set[str] = set()

    for m in TABLE_CAPTION_RE.finditer(text):
        tid = m.group(1)
        if tid in seen_ids:
            continue
        seen_ids.add(tid)
        rects = page.search_for(m.group(0)) or page.search_for(f"Table {tid}")
        if not rects:
            continue
        caption_rect = min(rects, key=lambda r: r.y0)

        # Prefer A when find_tables yields a clean grid; else B (tight margin cluster).
        matrix = None
        method = "?"
        tab = _best_find_table(page, caption_rect)
        if tab is not None:
            matrix = normalize_find_tables_extract(tab.extract())
            if matrix is not None:
                method = "A"
        if matrix is None:
            matrix = extract_table_words_near_caption(page, caption_rect)
            if matrix is not None:
                method = "B"

        if matrix:
            found[tid] = (cleanup_table_cells(matrix), method)

    return found


def cleanup_table_cells(matrix: list[list[str]]) -> list[list[str]]:
    """Fix common PDF quirks: inequality glyphs often extract as commas."""
    out: list[list[str]] = []
    for row in matrix:
        new_row = []
        for cell in row:
            c = cell.replace("Cswd", "C(w)").replace("Cs wd", "C(w)")
            # "0 , w , 25" / "0 < w < 25" variants from some PDF encodings
            c = re.sub(
                r"^(\d+(?:\.\d+)?)\s*[,<>]\s*([A-Za-z])\s*[,<>]\s*(\d+(?:\.\d+)?)$",
                r"\1 < \2 < \3",
                c.strip(),
            )
            new_row.append(c)
        out.append(new_row)
    return out


def matrix_to_markdown(matrix: list[list[str]], align: str = ":---") -> str:
    if not matrix:
        return ""
    width = max(len(r) for r in matrix)
    rows = [r + [""] * (width - len(r)) for r in matrix]
    header = rows[0]
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join([align] * width) + " |",
    ]
    for r in rows[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def extract_words_cluster_tables(
    pdf_path: str, page_end: int | None = None, page_start: int = 0
) -> dict[str, dict]:
    doc = pymupdf.open(pdf_path)
    end = page_end if page_end is not None else content_page_limit(doc)
    tables: dict[str, dict] = {}

    for pno in range(page_start, end):
        page = doc[pno]
        for tid, (matrix, method) in extract_tables_from_page(page).items():
            if tid in tables:
                continue
            tables[tid] = {
                "page": pno + 1,
                "method": method,
                "matrix": matrix,
                "markdown": matrix_to_markdown(matrix),
            }

    doc.close()
    return tables


def main():
    parser = argparse.ArgumentParser(
        description="Extract PDF tables near Table N captions (words-cluster + find_tables)"
    )
    parser.add_argument("pdf_path", help="Source PDF")
    parser.add_argument("--out-file", help="Write JSON result")
    parser.add_argument("--page-start", type=int, default=0)
    parser.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    parser.add_argument("--ids", nargs="*", help="Only keep these table ids")
    args = parser.parse_args()

    tables = extract_words_cluster_tables(args.pdf_path, args.page_end, args.page_start)
    if args.ids:
        tables = {k: v for k, v in tables.items() if k in args.ids}

    print(f"OK: Extracted {len(tables)} table(s)")
    for tid, info in sorted(tables.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 0):
        print(f"  Table {tid} (page {info['page']}, method {info['method']}): {len(info['matrix'])} rows")
        print(info["markdown"])
        print()

    if args.out_file:
        parent = os.path.dirname(os.path.abspath(args.out_file))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(args.out_file, "w", encoding="utf-8") as f:
            json.dump(tables, f, indent=2, ensure_ascii=False)
        print(f"Wrote {args.out_file}")


if __name__ == "__main__":
    main()
