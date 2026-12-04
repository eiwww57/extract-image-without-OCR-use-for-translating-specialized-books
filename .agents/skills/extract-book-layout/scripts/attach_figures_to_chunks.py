"""Re-extract chapter figures and attach Markdown image blocks near first prose mention.

Idempotent: strips all existing ![fig] blocks and standalone *Hình N...* caption lines
before re-inserting exactly one image+caption per figure number per file.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

import pymupdf

from caption_clip_figure_extractor import _evict_doc_cache, content_page_limit
from extract_perf import LayoutCache, attach_doc_layout_cache
from remap_chunk_figures import (
    chapter_key_from_chunk,
    find_chapter_page_range,
    collect_figure_captions,
    save_figure_for_caption,
)

IMG_LINE_RE = re.compile(
    r"^!\[[^\]]*\]\((?:\.\./images/[^)]+|[^/)]+-figures)/fig_\d+(?:_\d+)?\.[^)]+\)\s*$",
    re.IGNORECASE,
)
CAPTION_ONLY_RE = re.compile(
    r"^\*Hình\s+(\d+(?:_\d+)?)(?:\.[^*]*)?\*\s*$",
    re.IGNORECASE,
)
PROSE_MENTION_RE = re.compile(
    r"(?:\*Hình\s+(\d+(?:_\d+)?)\*|Hình\s+(\d+(?:_\d+)?))\b",
    re.IGNORECASE,
)


def extract_existing_captions(text: str) -> dict[str, str]:
    """Preserve non-empty *Hình N. <subtitle>* captions already present in Markdown."""
    caps: dict[str, str] = {}
    for line in text.splitlines():
        m = CAPTION_ONLY_RE.match(line.strip())
        if m:
            full = line.strip()
            num = m.group(1)
            if full != f"*Hình {num}.*":
                caps[num] = full
    return caps


def strip_all_figure_artifacts(text: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    for line in lines:
        s = line.strip()
        if IMG_LINE_RE.match(s):
            continue
        if CAPTION_ONLY_RE.match(s):
            continue
        kept.append(line)
    cleaned = "\n".join(kept)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip() + "\n"
    return cleaned


def prose_fig_nums(text: str) -> list[str]:
    """Ordered unique figure numbers mentioned in prose (first-seen order)."""
    cleaned = strip_all_figure_artifacts(text)
    ordered: list[str] = []
    seen: set[str] = set()
    for m in PROSE_MENTION_RE.finditer(cleaned):
        n = m.group(1) or m.group(2)
        if n and n not in seen:
            seen.add(n)
            ordered.append(n)
    return ordered


def split_paras(text: str) -> list[str]:
    return [p for p in re.split(r"\n{2,}", text.strip()) if p.strip()]


def first_mention_index(paras: list[str], num: str) -> int | None:
    rx = re.compile(rf"(?:\*Hình\s+{re.escape(num)}\*|Hình\s+{re.escape(num)})\b", re.I)
    for i, p in enumerate(paras):
        if rx.search(p):
            return i
    return None


def insert_figures(
    text: str,
    chapter_key: str,
    fig_files: dict[str, str],
    nums: list[str],
    existing_captions: dict[str, str] | None = None,
) -> str:
    paras = split_paras(text)
    if not paras:
        return text

    after: dict[int, list[str]] = {}
    for num in nums:
        if num not in fig_files:
            continue
        idx = first_mention_index(paras, num)
        if idx is None:
            idx = len(paras) - 1
        after.setdefault(idx, []).append(num)

    out: list[str] = []
    inserted: set[str] = set()
    caps = existing_captions or {}
    for i, p in enumerate(paras):
        out.append(p)
        for num in after.get(i, []):
            if num in inserted:
                continue
            fname = os.path.basename(fig_files[num])
            path = f"../images/{chapter_key}/{fname}"
            cap_line = caps.get(num, f"*Hình {num}.*")
            out.append(f"![Hình {num}]({path})\n\n{cap_line}")
            inserted.add(num)
    return "\n\n".join(out).rstrip() + "\n"


def process_book(
    book: str,
    pdf_path: str,
    repo_root: str,
    chapters: set[str] | None = None,
    use_cache: bool = True,
) -> None:
    chunks_dir = os.path.join(repo_root, "output", book, "chunks")
    images_root = os.path.join(repo_root, "output", book, "images")
    doc = pymupdf.open(pdf_path)
    try:
        attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
        page_limit = content_page_limit(doc, use_cache=use_cache)
        toc = doc.get_toc() or []
        page_caps_cache: dict[int, dict[str, pymupdf.Rect]] = {}

        md_files = sorted(glob.glob(os.path.join(chunks_dir, "*.md")))
        by_key: dict[str, list[str]] = {}
        for path in md_files:
            key = chapter_key_from_chunk(os.path.basename(path))
            if chapters and key not in chapters:
                continue
            by_key.setdefault(key, []).append(path)

        manifest = os.path.join(images_root, "figure_attach_manifest.json")
        if chapters and os.path.isfile(manifest):
            with open(manifest, encoding="utf-8") as fh:
                log: dict[str, dict] = json.load(fh)
        else:
            log = {}

        for key, paths in by_key.items():
            texts: dict[str, str] = {}
            for p in paths:
                with open(p, encoding="utf-8") as fh:
                    texts[p] = fh.read()
            needed_ordered: list[str] = []
            seen: set[str] = set()
            for p in paths:
                for n in prose_fig_nums(texts[p]):
                    if n not in seen:
                        seen.add(n)
                        needed_ordered.append(n)
            if not needed_ordered:
                continue

            page_range = find_chapter_page_range(doc, key, toc=toc)
            if page_range is None:
                print(f"WARN: No TOC match for {key}; skip")
                log[key] = {"error": "no_toc_match", "needed": needed_ordered}
                continue

            start, end = page_range
            end = min(end, page_limit)
            caps = collect_figure_captions(doc, start, end, page_caps_cache=page_caps_cache)
            missing_in_caps = any(
                (n not in caps) and not (n.isdigit() and str(int(n)) in caps)
                for n in needed_ordered
            )
            wider = (
                collect_figure_captions(
                    doc,
                    max(0, start - 3),
                    min(page_limit, end + 5),
                    page_caps_cache=page_caps_cache,
                )
                if missing_in_caps
                else {}
            )
            used: set[int] = set()
            out_dir = os.path.join(images_root, key)
            os.makedirs(out_dir, exist_ok=True)

            fig_files: dict[str, str] = {}
            for num in needed_ordered:
                existing = None
                for ext in ("png", "jpeg", "jpg", "jpx"):
                    cand = os.path.join(out_dir, f"fig_{num}.{ext}")
                    if os.path.isfile(cand):
                        existing = cand
                        break

                hit = caps.get(num) or wider.get(num)
                if hit is None and num.isdigit():
                    hit = caps.get(str(int(num))) or wider.get(str(int(num)))
                if hit is None:
                    if existing:
                        fig_files[num] = existing
                        print(f"WARN: {key}: FIGURE {num} reuse {os.path.basename(existing)}")
                    else:
                        print(f"WARN: {key}: FIGURE {num} not found (pages {start+1}-{end})")
                    continue
                pno, cap = hit
                written = save_figure_for_caption(
                    doc, pno, cap, os.path.join(out_dir, f"fig_{num}"), used
                )
                fig_files[num] = written

            for path in paths:
                local_nums = prose_fig_nums(texts[path])
                existing_caps = extract_existing_captions(texts[path])
                cleaned = strip_all_figure_artifacts(texts[path])
                local_files = {n: fig_files[n] for n in local_nums if n in fig_files}
                new_text = insert_figures(cleaned, key, local_files, local_nums, existing_caps)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new_text)
                print(
                    f"OK: {os.path.basename(path)} -> {len(local_files)}/{len(local_nums)} "
                    f"figure(s) [{', '.join(local_nums[:12])}{'…' if len(local_nums) > 12 else ''}]"
                )

            log[key] = {
                "pages": [start + 1, end],
                "needed": needed_ordered,
                "attached": {n: os.path.basename(p) for n, p in fig_files.items()},
            }
    finally:
        _evict_doc_cache(doc)
        doc.close()

    manifest = os.path.join(images_root, "figure_attach_manifest.json")
    with open(manifest, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)
    print(f"OK: Manifest -> {manifest}")


def main():
    parser = argparse.ArgumentParser(description="Attach figures into translated chunks near first mention")
    parser.add_argument("--book", required=True)
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--chapters", nargs="*", help="Optional chapter keys to process")
    parser.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    args = parser.parse_args()

    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(scripts_dir, "..", "..", "..", ".."))
    if not os.path.exists(args.pdf):
        print(f"ERROR: PDF not found: {args.pdf}")
        sys.exit(1)
    process_book(
        args.book,
        args.pdf,
        repo_root,
        set(args.chapters) if args.chapters else None,
        use_cache=not args.no_cache,
    )


if __name__ == "__main__":
    main()
