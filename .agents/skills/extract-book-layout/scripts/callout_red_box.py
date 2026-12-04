"""Detect red-bordered callout boxes in PDF and render translated Vietnamese text inside red boxes in Markdown.

Usage:
  # 1. Detect red-bordered callout boxes in a PDF (optionally scoped by chapter/pages)
  python callout_red_box.py detect --pdf path/to/book.pdf --pages 129-141

  # 2. Wrap translated callout blockquotes (> ### Title ...) in a Markdown file into red-bordered boxes
  python callout_red_box.py apply output/book/chunks/file.md --in-place
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys

import pymupdf

from extract_perf import (
    evict_doc_context_cache,
    get_page_context,
    get_worker_doc,
    partition_pages,
    resolve_workers,
    run_page_tasks,
)


RED_BOX_START_MARKER = "<!-- red-callout-box -->"
RED_BOX_END_MARKER = "<!-- /red-callout-box -->"


def is_red_stroke(item: dict) -> bool:
    """Return True if a PyMuPDF drawing item has a red-dominant stroke color."""
    col = item.get("color")
    if not col or len(col) < 3:
        return False
    r, g, b = col[0], col[1], col[2]
    return r >= 0.65 and g <= 0.35 and b <= 0.35


def detect_red_boxes_on_page(page: pymupdf.Page) -> list[dict]:
    """Find red-bordered callout frames on a PDF page and extract text inside each."""
    boxes: list[dict] = []
    seen_rects: list[pymupdf.Rect] = []
    for item in get_page_context(page).drawings:
        if not is_red_stroke(item):
            continue
        r = item.get("rect")
        if not r:
            continue
        rr = pymupdf.Rect(r)
        if rr.width < 120 or rr.height < 30:
            continue
        # Deduplicate overlapping stroke segments of the same frame
        if any(abs(rr.x0 - s.x0) < 4 and abs(rr.y0 - s.y0) < 4 and abs(rr.x1 - s.x1) < 4 and abs(rr.y1 - s.y1) < 4 for s in seen_rects):
            continue
        seen_rects.append(rr)
        text = page.get_text("text", clip=rr).strip()
        boxes.append({
            "page": page.number + 1,
            "bbox": [round(rr.x0, 2), round(rr.y0, 2), round(rr.x1, 2), round(rr.y1, 2)],
            "text_preview": re.sub(r"\s+", " ", text)[:200],
        })
    return boxes


def _detect_red_boxes_range_worker(args: tuple) -> list[dict]:
    pdf_path, s, e = args
    doc = get_worker_doc(pdf_path)
    out: list[dict] = []
    for pno in range(s, e):
        out.extend(detect_red_boxes_on_page(doc[pno]))
    return out


def detect_red_boxes(
    pdf_path: str,
    start_page: int = 1,
    end_page: int | None = None,
    workers: int | None = None,
) -> list[dict]:
    """Scan a page range in PDF for red-bordered callout boxes."""
    doc = pymupdf.open(pdf_path)
    try:
        s = max(0, start_page - 1)
        e = min(len(doc), end_page) if end_page is not None else len(doc)
        eff_workers = resolve_workers(max(0, e - s), workers=workers)
        if eff_workers <= 1 or e - s <= 1:
            results: list[dict] = []
            for pno in range(s, e):
                results.extend(detect_red_boxes_on_page(doc[pno]))
            return results
        ranges = partition_pages(s, e, eff_workers)
        task_args = [(pdf_path, rs, re_) for rs, re_ in ranges]
        results = []
        for batch in run_page_tasks(task_args, _detect_red_boxes_range_worker, workers=eff_workers):
            results.extend(batch)
        return results
    finally:
        evict_doc_context_cache(doc)
        doc.close()


def _render_red_box_html(lines: list[str]) -> str:
    """Convert blockquote lines into a styled red-bordered callout box preserving Markdown/LaTeX."""
    cleaned: list[str] = []
    for line in lines:
        s = re.sub(r"^>\s?", "", line)
        cleaned.append(s)

    title_html = ""
    body_lines = cleaned
    if cleaned and cleaned[0].strip().startswith("### "):
        title_text = cleaned[0].strip()[4:].strip()
        title_html = f'<div style="color: #e02020; font-weight: 700; font-size: 1.05em; margin-bottom: 8px;">{html.escape(title_text)}</div>'
        body_lines = cleaned[1:]
    elif cleaned and re.match(r"^\*\*[^*]+\*\*", cleaned[0].strip()):
        m = re.match(r"^\*\*([^*]+)\*\*(.*)$", cleaned[0].strip())
        if m:
            title_text = m.group(1).strip()
            rest = m.group(2).strip()
            title_html = f'<span style="color: #e02020; font-weight: 700;">{html.escape(title_text)}</span>'
            if rest:
                body_lines = [rest] + cleaned[1:]
            else:
                body_lines = cleaned[1:]

    body_md = "\n".join(body_lines).strip()
    parts = [
        RED_BOX_START_MARKER,
        '<div class="red-callout-box" style="border: 1.5px solid #e02020; padding: 14px 18px; margin: 16px 0; border-radius: 2px;">',
    ]
    if title_html:
        parts.append(title_html)
    if body_md:
        parts.append("")
        parts.append(body_md)
        parts.append("")
    parts.append("</div>")
    parts.append(RED_BOX_END_MARKER)
    return "\n".join(parts)


def apply_red_boxes_to_markdown(md_text: str) -> tuple[str, int]:
    """Wrap translated theorem/law blockquotes (> ### ...) into red-bordered callout boxes.

    Idempotent: skips blocks already wrapped in RED_BOX_START_MARKER.
    """
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    count = 0
    in_existing_box = False

    while i < len(lines):
        line = lines[i]
        if line.strip() == RED_BOX_START_MARKER:
            in_existing_box = True
            out.append(line)
            i += 1
            continue
        if line.strip() == RED_BOX_END_MARKER:
            in_existing_box = False
            out.append(line)
            i += 1
            continue
        if in_existing_box:
            out.append(line)
            i += 1
            continue

        if line.startswith("> "):
            block: list[str] = []
            while i < len(lines) and (lines[i].startswith(">") or lines[i].strip() == ">"):
                block.append(lines[i])
                i += 1
            first = re.sub(r"^>\s?", "", block[0]).strip()
            if first.startswith("### "):
                out.append(_render_red_box_html(block))
                count += 1
            else:
                out.extend(block)
            continue

        out.append(line)
        i += 1

    result = "\n".join(out)
    if md_text.endswith("\n") and not result.endswith("\n"):
        result += "\n"
    return result, count


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect PDF red callout boxes and render translated red boxes in Markdown")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_det = sub.add_parser("detect", help="Detect red-bordered boxes in a PDF")
    p_det.add_argument("--pdf", required=True)
    p_det.add_argument("--pages", default="1-9999", help="1-based page range, e.g. 129-141")
    p_det.add_argument("--out", help="Optional JSON output path")
    p_det.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")

    p_app = sub.add_parser("apply", help="Wrap translated callout blockquotes in Markdown into red boxes")
    p_app.add_argument("md_file", help="Translated Markdown file")
    p_app.add_argument("--in-place", action="store_true", help="Overwrite md_file in place")

    args = parser.parse_args()

    if args.cmd == "detect":
        if not os.path.isfile(args.pdf):
            print(f"ERROR: PDF not found: {args.pdf}")
            sys.exit(1)
        m = re.match(r"^(\d+)-(\d+)$", args.pages.strip())
        if not m:
            print("ERROR: --pages must be START-END (e.g. 129-141)")
            sys.exit(1)
        s, e = int(m.group(1)), int(m.group(2))
        boxes = detect_red_boxes(args.pdf, s, e, workers=args.workers)
        payload = json.dumps(boxes, indent=2, ensure_ascii=False)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(payload)
            print(f"OK: {len(boxes)} red box(es) -> {args.out}")
        else:
            print(payload)

    elif args.cmd == "apply":
        if not os.path.isfile(args.md_file):
            print(f"ERROR: File not found: {args.md_file}")
            sys.exit(1)
        text = open(args.md_file, encoding="utf-8").read()
        new_text, count = apply_red_boxes_to_markdown(text)
        if args.in_place:
            with open(args.md_file, "w", encoding="utf-8") as f:
                f.write(new_text)
            print(f"OK: Wrapped {count} red box(es) in {args.md_file}")
        else:
            print(f"DRY-RUN: Would wrap {count} red box(es) in {args.md_file}")


if __name__ == "__main__":
    main()
