"""Automated audit for PDF figure clips against page obstacles (prose, captions, tables, callouts)."""

from __future__ import annotations

import argparse
import glob
import os
import sys
from pathlib import Path

import pymupdf

_EXTRACT_SCRIPTS = Path(__file__).resolve().parents[2] / "extract-book-layout" / "scripts"
if str(_EXTRACT_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_EXTRACT_SCRIPTS))

from caption_clip_figure_extractor import _build_page_obstacles, _union_drawing_bbox
from remap_chunk_figures import (
    chapter_key_from_chunk,
    collect_figure_captions,
    find_chapter_page_range,
)


def audit_chapter(doc: pymupdf.Document, chapter_key: str) -> list[str]:
    """Return list of failure messages for a chapter; empty list means all clips pass."""
    r = find_chapter_page_range(doc, chapter_key)
    if not r:
        return [f"{chapter_key}: NO_TOC_MATCH"]
    caps = collect_figure_captions(doc, r[0], r[1])
    failures: list[str] = []
    for fid, (pno, cap) in sorted(caps.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 999):
        page = doc[pno]
        clip = _union_drawing_bbox(page, cap)
        if clip is None:
            # Allow raster-only figures if a raster image exists near caption
            rasters = [
                im
                for im in page.get_image_info(xrefs=True)
                if im["width"] > 60 and im["height"] > 40 and im["bbox"][3] <= cap.y0 + 40
            ]
            if not rasters:
                failures.append(f"{chapter_key} fig_{fid} (p{pno+1}): NO_CLIP")
            continue

        obs = _build_page_obstacles(page)
        for kind in ("captions", "prose", "tables", "callouts"):
            for rect in obs[kind]:
                if clip.intersects(rect):
                    inter = clip & rect
                    if inter.width > 1.0 and inter.height > 1.0:
                        failures.append(
                            f"{chapter_key} fig_{fid} (p{pno+1}): OVERLAPS_{kind.upper()} {rect}"
                        )
                        break
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit figure clips for obstacle overlaps")
    parser.add_argument("--book", required=True)
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--chapters", nargs="*", help="Optional chapter keys to audit")
    args = parser.parse_args()

    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(scripts_dir, "..", "..", "..", ".."))
    chunks_dir = os.path.join(repo_root, "output", args.book, "chunks")

    if args.chapters:
        keys = args.chapters
    else:
        seen: set[str] = set()
        keys = []
        for path in sorted(glob.glob(os.path.join(chunks_dir, "*.md"))):
            k = chapter_key_from_chunk(os.path.basename(path))
            if k not in seen:
                seen.add(k)
                keys.append(k)

    doc = pymupdf.open(args.pdf)
    all_failures: list[str] = []
    for key in keys:
        r = find_chapter_page_range(doc, key)
        if not r:
            print(f"WARN: {key}: NO_TOC_MATCH (skipped)")
            continue
        fails = audit_chapter(doc, key)
        if fails:
            all_failures.extend(fails)
        else:
            print(f"PASS: {key}")
    doc.close()

    if all_failures:
        for f in all_failures:
            print(f"FAIL: {f}")
        sys.exit(1)
    print(f"ALL PASS ({len(keys)} chapter(s))")


if __name__ == "__main__":
    main()
