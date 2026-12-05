"""Detect duplicate Markdown headings within chapter files and across a book."""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
SEC_NUM_RE = re.compile(r"^(?:Chương\s+)?(\d+(?:\.\d+)*)\.?\b", re.IGNORECASE)


def normalize_heading(text: str) -> str:
    """Normalize heading text for comparison."""
    s = re.sub(r"[*_`~]+", "", text).strip().lower()
    s = re.sub(r"[\s:.\-–—]+", " ", s).strip()
    return s


def extract_section_num(text: str) -> str | None:
    """Extract leading section number like '1.1' or '2.3.1' if present."""
    clean = re.sub(r"^[#*_`\s]+", "", text)
    m = SEC_NUM_RE.match(clean)
    return m.group(1) if m else None


def extract_headings(path: str) -> list[tuple[int, int, str]]:
    """Return list of (line_no, level, title) ignoring fenced code blocks."""
    headings: list[tuple[int, int, str]] = []
    in_code = False
    with open(path, "r", encoding="utf-8") as fh:
        for idx, raw_line in enumerate(fh, 1):
            stripped = raw_line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            m = HEADING_RE.match(stripped)
            if m:
                headings.append((idx, len(m.group(1)), m.group(2)))
    return headings


def scan_file(path: str) -> list[dict]:
    """Find duplicate headings (by section number or normalized title) in one file."""
    headings = extract_headings(path)
    by_norm: dict[str, list[tuple[int, int, str]]] = {}
    by_sec: dict[str, list[tuple[int, int, str]]] = {}

    for item in headings:
        _, _, title = item
        norm = normalize_heading(title)
        by_norm.setdefault(norm, []).append(item)
        sec = extract_section_num(title)
        if sec:
            by_sec.setdefault(sec, []).append(item)

    seen_lines: set[tuple[int, ...]] = set()
    issues: list[dict] = []

    for sec, occs in by_sec.items():
        if len(occs) > 1:
            key = tuple(o[0] for o in occs)
            seen_lines.add(key)
            issues.append({"kind": "section_num", "key": sec, "occurrences": occs})

    for norm, occs in by_norm.items():
        if len(occs) > 1:
            key = tuple(o[0] for o in occs)
            if key in seen_lines:
                continue
            issues.append({"kind": "title", "key": norm, "occurrences": occs})

    return issues


def scan_book(book: str, repo_root: str) -> tuple[list[str], dict[str, list[dict]], list[dict]]:
    """Scan all chapter files in output/<book>/ (or output/<book>/chunks/)."""
    out_dir = os.path.join(repo_root, "output", book)
    chunks_dir = os.path.join(out_dir, "chunks")
    target_dir = chunks_dir if os.path.isdir(chunks_dir) else out_dir

    files = [
        p
        for p in sorted(glob.glob(os.path.join(target_dir, "*.md")))
        if not os.path.basename(p).endswith("_VI.md")
    ]

    per_file: dict[str, list[dict]] = {}
    global_sec: dict[str, list[tuple[str, int, int, str]]] = {}

    for path in files:
        fname = os.path.basename(path)
        issues = scan_file(path)
        if issues:
            per_file[fname] = issues
        for line_no, lvl, title in extract_headings(path):
            sec = extract_section_num(title)
            if sec:
                global_sec.setdefault(sec, []).append((fname, line_no, lvl, title))

    cross_file: list[dict] = []
    for sec, occs in sorted(global_sec.items(), key=lambda kv: [int(x) for x in kv[0].split(".")]):
        distinct_files = {o[0] for o in occs}
        if len(distinct_files) > 1:
            cross_file.append({"section": sec, "occurrences": occs})

    return files, per_file, cross_file


def fix_toc_split_duplicates(path: str, issues: list[dict]) -> bool:
    """Safely remove synthetic TOC L1 heading when matched by an early L2 heading with same section_num."""
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.readlines()

    first_non_empty = next((i for i, l in enumerate(lines) if l.strip()), None)
    if first_non_empty is None:
        return False

    changed = False
    for issue in issues:
        if issue["kind"] != "section_num":
            continue
        occs = issue["occurrences"]
        if len(occs) != 2:
            continue
        (ln1, lvl1, _), (ln2, lvl2, title2) = occs
        if ln1 == first_non_empty + 1 and lvl1 == 1 and lvl2 == 2 and ln2 <= 30:
            # Promote second heading from ## to #
            newline = "\n" if lines[ln2 - 1].endswith("\n") else ""
            lines[ln2 - 1] = f"# {title2}{newline}"
            # Remove first heading and any immediate blank lines after it
            del_end = ln1
            while del_end < len(lines) and not lines[del_end].strip():
                del_end += 1
            del lines[ln1 - 1 : del_end]
            changed = True
            break

    if changed:
        with open(path, "w", encoding="utf-8") as fh:
            fh.writelines(lines)
    return changed


def format_report(
    book: str,
    files: list[str],
    per_file: dict[str, list[dict]],
    cross_file: list[dict],
) -> str:
    lines = [
        f"# Báo cáo kiểm tra lặp tiêu đề: `{book}`",
        "",
        f"- Tổng số file đã quét: **{len(files)}**",
        f"- Số file bị lặp tiêu đề nội bộ: **{len(per_file)}**",
        f"- Số mã mục bị lặp giữa nhiều file: **{len(cross_file)}**",
        "",
    ]
    if per_file:
        lines.append("## 1. Lặp tiêu đề trong từng file")
        for fname, issues in per_file.items():
            lines.append(f"### `{fname}`")
            for issue in issues:
                occs_str = "; ".join(
                    f"L{ln}: `{'#' * lvl} {title}`" for ln, lvl, title in issue["occurrences"]
                )
                lines.append(f"- [{issue['kind']}: `{issue['key']}`] {occs_str}")
            lines.append("")
    if cross_file:
        lines.append("## 2. Lặp mã mục giữa các file khác nhau")
        for item in cross_file:
            occs_str = "; ".join(
                f"`{fn}` L{ln}: `{'#' * lvl} {title}`"
                for fn, ln, lvl, title in item["occurrences"]
            )
            lines.append(f"- Mục `{item['section']}`: {occs_str}")
        lines.append("")
    if not per_file and not cross_file:
        lines.append("Không phát hiện tiêu đề mục nào bị lặp.")
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Check duplicate Markdown headings in a translated book")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--book", help="Book slug under output/<book>")
    group.add_argument("--file", help="Single Markdown file to check")
    parser.add_argument("--out-report", help="Optional path to write Markdown report")
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Safely remove synthetic L1 TOC duplicate headings and promote L2 body headings",
    )
    args = parser.parse_args()

    repo_root = str(Path(__file__).resolve().parents[4])

    if args.file:
        issues = scan_file(args.file)
        if args.fix and issues:
            if fix_toc_split_duplicates(args.file, issues):
                print(f"FIXED: {os.path.basename(args.file)}")
                issues = scan_file(args.file)
        report = format_report(
            os.path.basename(args.file),
            [args.file],
            {os.path.basename(args.file): issues} if issues else {},
            [],
        )
        has_dup = bool(issues)
    else:
        files, per_file, cross_file = scan_book(args.book, repo_root)
        if args.fix and per_file:
            target_dir = os.path.dirname(files[0])
            fixed_count = 0
            for fname, issues in list(per_file.items()):
                fpath = os.path.join(target_dir, fname)
                if fix_toc_split_duplicates(fpath, issues):
                    print(f"FIXED: {fname}")
                    fixed_count += 1
            if fixed_count:
                files, per_file, cross_file = scan_book(args.book, repo_root)
        report = format_report(args.book, files, per_file, cross_file)
        has_dup = bool(per_file or cross_file)

    if args.out_report:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_report)), exist_ok=True)
        with open(args.out_report, "w", encoding="utf-8") as fh:
            fh.write(report)

    print(
        f"Scanned {1 if args.file else len(files)} file(s) | "
        f"in-file duplicates: {1 if (args.file and has_dup) else (0 if args.file else len(per_file))} file(s) | "
        f"cross-file section duplicates: {0 if args.file else len(cross_file)}"
    )
    if args.out_report:
        print(f"Report written to: {args.out_report}")
    sys.exit(1 if has_dup else 0)


if __name__ == "__main__":
    main()
