"""Remap chunk Markdown image links to unique per-chapter figure files.

Stewart (and similar) books restart FIGURE numbering each section, so a single
global fig_1.png cannot serve all chapters. This script:

1. For each output/.../chunks/*.md, derive a chapter key from the filename.
2. Locate the matching raw chapter / PDF page range via TOC titles when possible.
3. For each local Hình N / fig_N reference, find FIGURE N on those pages and
   either copy the nearest embedded raster or render a caption-clip vector.
4. Write images to output/<book>/images/<chapter_key>/fig_N.ext
5. Rewrite Markdown links to ../images/<chapter_key>/fig_N.ext

Usage:
  python remap_chunk_figures.py --book stewart-calculus-metric --pdf path/to.pdf
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import sys

import pymupdf

# Reuse caption-clip helpers when embedded raster is missing (vector figures).
from caption_clip_figure_extractor import (
    _evict_doc_cache,
    _pick_caption,
    _caption_rects,
    _union_drawing_bbox,
    _render_clip,
    _extract_raster_near_caption,
    content_page_limit,
    find_figure_captions_on_page,
    fig_id as make_fig_id,
)
from extract_perf import (
    DEFAULT_PNG_COMPRESS_LEVEL,
    LayoutCache,
    attach_doc_layout_cache,
    polish_raster_bytes_and_save,
)

# Accept both ../images/fig_N.ext and ../images/<chapter_key>/fig_N.ext
IMG_LINK_RE = re.compile(
    r"!\[([^\]]*)\]\((\.\./images/)(?:([^/]+)/)?(fig_(\d+(?:_\d+)?)\.(?:png|jpe?g|jp[egx]|gif|webp))\)",
    re.IGNORECASE,
)
CAPTION_RE = re.compile(
    r"(?i)\b(?:FIGURE|Figure)\s+(\d+(?:\.\d+)?)(?:-(\d+))?(?:\s*[\.:])?",
)


def chapter_key_from_chunk(fname: str) -> str:
    """09_11_Four_Ways...__p01.md -> 09_11_Four_Ways..."""
    base = os.path.splitext(fname)[0]
    return re.sub(r"__p\d+$", "", base)


def slug_tokens(key: str) -> list[str]:
    # Drop leading index numbers for fuzzy title match
    parts = key.split("_")
    while parts and parts[0].isdigit():
        parts = parts[1:]
    return [p.lower() for p in parts if p]


def find_chapter_page_range(
    doc: pymupdf.Document,
    key: str,
    toc: list | None = None,
) -> tuple[int, int] | None:
    """Best-effort TOC match: return (start, end) 0-based exclusive end."""
    toc = (doc.get_toc() or []) if toc is None else toc
    tokens = slug_tokens(key)
    if not tokens:
        return None

    def score(title: str) -> int:
        t = re.sub(r"[^a-z0-9]+", " ", title.lower())
        words = t.split()
        joined = "".join(words)
        return sum(
            1
            for tok in tokens
            if tok in words or any(tok in w for w in words) or (tok.isdigit() and tok in joined)
        )

    best = None
    best_score = 0
    best_idx = -1
    for i, (lvl, title, page) in enumerate(toc):
        if lvl > 2:
            continue
        sc = score(title)
        # Prefer section-like entries that share several tokens
        min_req = 2 if len(tokens) > 2 else max(1, len(tokens))
        if sc > best_score and sc >= min(4, max(min_req, len(tokens) // 3)):
            best_score = sc
            best = (title, max(0, page - 1))
            best_idx = i

    if best is None:
        return None

    start = best[1]
    end = len(doc)
    for j in range(best_idx + 1, len(toc)):
        lvl, title, page = toc[j]
        if lvl <= toc[best_idx][0]:
            end = max(start + 1, page - 1)
            break
    # Pad a little for captions that spill
    end = min(len(doc), end + 2)
    return start, end


def collect_figure_captions(
    doc: pymupdf.Document,
    start: int,
    end: int,
    page_caps_cache: dict[int, dict[str, pymupdf.Rect]] | None = None,
) -> dict[str, tuple[int, pymupdf.Rect]]:
    """Map local figure id string -> (page_index, caption_rect), first occurrence.

    Uses Stewart-safe caption detection (MyriadPro-Bold FIGURE \\x03N), not inline
    body-text 'as in Figure N' matches.
    """
    found: dict[str, tuple[int, pymupdf.Rect]] = {}
    for pno in range(start, end):
        if page_caps_cache is not None and pno in page_caps_cache:
            page_caps = page_caps_cache[pno]
        else:
            page_caps = find_figure_captions_on_page(doc[pno])
            if page_caps_cache is not None:
                page_caps_cache[pno] = page_caps
        for fid, cap in page_caps.items():
            local = fid.replace(".", "_")
            if local in found:
                continue
            found[local] = (pno, cap)
    return found


def save_figure_for_caption(
    doc: pymupdf.Document,
    pno: int,
    caption: pymupdf.Rect,
    out_path: str,
    used_xrefs: set[int],
    zoom: float = 2.5,
) -> str:
    """Write figure image; return extension used."""
    page = doc[pno]
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # Prefer vector clip (textbook diagrams)
    clip = _union_drawing_bbox(page, caption)
    if clip is not None:
        png_path = os.path.splitext(out_path)[0] + ".png"
        _render_clip(page, clip, png_path, zoom=zoom)
        return png_path

    raster = _extract_raster_near_caption(doc, page, caption, used_xrefs)
    if raster is not None:
        data, ext, xref = raster
        used_xrefs.add(xref)
        path = os.path.splitext(out_path)[0] + f".{ext}"
        polish_raster_bytes_and_save(
            data,
            path,
            margin=10,
            prefer_bottom_band=True,
            compress_level=DEFAULT_PNG_COMPRESS_LEVEL,
        )
        return path

    # Band fallback (generous; vector_bbox_crop trims via _render_clip)
    band = pymupdf.Rect(
        max(page.rect.x0 + 10, caption.x0 - 80),
        max(page.rect.y0 + 20, caption.y0 - 220),
        min(page.rect.x1 - 10, caption.x1 + 280),
        caption.y1 + 2,
    )
    png_path = os.path.splitext(out_path)[0] + ".png"
    _render_clip(page, band, png_path, zoom=zoom)
    return png_path


def rewrite_md_links(text: str, chapter_key: str, available: dict[str, str]) -> tuple[str, int]:
    """Replace ../images/fig_N.ext with ../images/<chapter_key>/fig_N.ext when available."""

    def repl(m: re.Match) -> str:
        alt, prefix, num = m.group(1), m.group(2), m.group(5)
        # available keys are fig numbers like "1", "10"
        new_rel = available.get(num)
        if not new_rel:
            return m.group(0)
        return f"![{alt}]({prefix}{chapter_key}/{os.path.basename(new_rel)})"

    new_text, n = IMG_LINK_RE.subn(repl, text)
    return new_text, n


def process_book(
    book: str,
    pdf_path: str,
    repo_root: str,
    dry_run: bool = False,
    use_cache: bool = True,
) -> None:
    chunks_dir = os.path.join(repo_root, "output", book, "chunks")
    images_root = os.path.join(repo_root, "output", book, "images")
    if not os.path.isdir(chunks_dir):
        print(f"ERROR: Missing {chunks_dir}")
        sys.exit(1)

    doc = pymupdf.open(pdf_path)
    try:
        attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
        page_limit = content_page_limit(doc, use_cache=use_cache)
        toc = doc.get_toc() or []
        page_caps_cache: dict[int, dict[str, pymupdf.Rect]] = {}

        md_files = sorted(glob.glob(os.path.join(chunks_dir, "*.md")))
        mapping_log: dict[str, dict] = {}
        total_links = 0
        total_written = 0

        # Group by chapter key so p01/p02 share the same figure folder
        by_key: dict[str, list[str]] = {}
        for path in md_files:
            key = chapter_key_from_chunk(os.path.basename(path))
            by_key.setdefault(key, []).append(path)

        for key, paths in by_key.items():
            # Collect needed fig numbers from all parts
            needed: set[str] = set()
            texts: dict[str, str] = {}
            for path in paths:
                with open(path, encoding="utf-8") as fh:
                    text = fh.read()
                texts[path] = text
                for m in IMG_LINK_RE.finditer(text):
                    needed.add(m.group(5))

            if not needed:
                continue

            page_range = find_chapter_page_range(doc, key, toc=toc)
            if page_range is None:
                print(f"WARN: No TOC match for '{key}', skip figure extract (links unchanged)")
                mapping_log[key] = {"error": "no_toc_match", "needed": sorted(needed)}
                continue

            start, end = page_range
            end = min(end, page_limit)
            caps = collect_figure_captions(doc, start, end, page_caps_cache=page_caps_cache)
            used_xrefs: set[int] = set()
            available: dict[str, str] = {}  # fig num -> relative file under images/

            out_dir = os.path.join(images_root, key)
            if not dry_run:
                os.makedirs(out_dir, exist_ok=True)

            for num in sorted(needed, key=lambda x: int(x.split("_")[0]) if x.split("_")[0].isdigit() else 0):
                # Match caption: prefer exact, then plain digit
                hit = caps.get(num) or caps.get(num.replace("_", "."))
                if hit is None and num.isdigit():
                    # try leading zeros stripped already
                    hit = caps.get(str(int(num)))
                if hit is None:
                    print(f"WARN: {key}: FIGURE {num} not found on pages {start+1}-{end}")
                    continue
                pno, cap = hit
                dest_base = os.path.join(out_dir, f"fig_{num}")
                if dry_run:
                    available[num] = f"{key}/fig_{num}.png"
                    continue
                written = save_figure_for_caption(doc, pno, cap, dest_base, used_xrefs)
                rel = f"{key}/{os.path.basename(written)}"
                available[num] = rel
                total_written += 1

            for path in paths:
                new_text, n = rewrite_md_links(texts[path], key, available)
                total_links += n
                if not dry_run and new_text != texts[path]:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(new_text)

            mapping_log[key] = {
                "pages": [start + 1, end],
                "needed": sorted(needed),
                "mapped": available,
            }
            print(f"OK: {key}: mapped {len(available)}/{len(needed)} figure(s) (pages {start+1}-{end})")
    finally:
        _evict_doc_cache(doc)
        doc.close()

    manifest = os.path.join(images_root, "figure_remap_manifest.json")
    if not dry_run:
        with open(manifest, "w", encoding="utf-8") as f:
            json.dump(mapping_log, f, indent=2, ensure_ascii=False)

    print(f"OK: Rewrote ~{total_links} link(s); wrote {total_written} image file(s)")
    print(f"OK: Manifest -> {manifest}")


def main():
    parser = argparse.ArgumentParser(description="Remap chunk fig_* links to per-chapter extracted figures")
    parser.add_argument("--book", required=True)
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    args = parser.parse_args()

    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(scripts_dir, "..", "..", "..", ".."))
    if not os.path.exists(args.pdf):
        print(f"ERROR: PDF not found: {args.pdf}")
        sys.exit(1)

    process_book(args.book, args.pdf, repo_root, dry_run=args.dry_run, use_cache=not args.no_cache)


if __name__ == "__main__":
    main()
