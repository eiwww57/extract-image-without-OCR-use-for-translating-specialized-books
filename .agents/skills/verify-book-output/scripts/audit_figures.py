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

from caption_clip_figure_extractor import (
    _build_page_obstacles,
    _evict_doc_cache,
    _union_drawing_bbox,
)
from extract_perf import (
    LayoutCache,
    attach_doc_layout_cache,
    get_page_context,
    get_worker_doc,
    resolve_workers,
    run_page_tasks,
)
from remap_chunk_figures import (
    chapter_key_from_chunk,
    collect_figure_captions,
    find_chapter_page_range,
)


def audit_chapter(
    doc: pymupdf.Document,
    chapter_key: str,
    page_range: tuple[int, int] | None = None,
    toc: list | None = None,
    page_caps_cache: dict[int, dict[str, pymupdf.Rect]] | None = None,
) -> list[str]:
    """Return list of failure messages for a chapter; empty list means all clips pass."""
    r = page_range if page_range is not None else find_chapter_page_range(doc, chapter_key, toc=toc)
    if not r:
        return [f"{chapter_key}: NO_TOC_MATCH"]
    caps = collect_figure_captions(doc, r[0], r[1], page_caps_cache=page_caps_cache)
    failures: list[str] = []
    obs_by_page: dict[int, dict[str, list[pymupdf.Rect]]] = {}
    for fid, (pno, cap) in sorted(caps.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 999):
        page = doc[pno]
        clip = _union_drawing_bbox(page, cap)
        if clip is None:
            # Allow raster-only figures if a raster image exists near caption
            rasters = [
                im
                for im in get_page_context(page).image_info
                if im["width"] > 60 and im["height"] > 40 and im["bbox"][3] <= cap.y0 + 40
            ]
            if not rasters:
                failures.append(f"{chapter_key} fig_{fid} (p{pno+1}): NO_CLIP")
            continue

        obs = obs_by_page.get(pno)
        if obs is None:
            obs = _build_page_obstacles(page)
            obs_by_page[pno] = obs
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


def _audit_chapter_worker(args: tuple) -> list[tuple[str, list[str] | None]]:
    pdf_path, chapter_jobs, use_cache = args
    doc = get_worker_doc(pdf_path)
    attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
    page_caps_cache: dict[int, dict[str, pymupdf.Rect]] = {}
    out: list[tuple[str, list[str] | None]] = []
    for key, page_range in chapter_jobs:
        if page_range is None:
            out.append((key, None))
        else:
            out.append((key, audit_chapter(doc, key, page_range=page_range, page_caps_cache=page_caps_cache)))
    return out


def audit_chapters_batch(
    pdf_path: str,
    keys: list[str],
    workers: int | None = None,
    use_cache: bool = True,
) -> dict[str, list[str] | None]:
    """Audit multiple chapters, returning map key -> failures list (None if NO_TOC_MATCH)."""
    doc = pymupdf.open(pdf_path)
    try:
        attach_doc_layout_cache(doc, LayoutCache(pdf_path, enabled=use_cache))
        toc = doc.get_toc() or []
        jobs: list[tuple[str, tuple[int, int] | None]] = [
            (key, find_chapter_page_range(doc, key, toc=toc)) for key in keys
        ]
        total_pages = sum((r[1] - r[0]) for _, r in jobs if r is not None)
        eff_workers = resolve_workers(total_pages, workers=workers) if len(jobs) > 1 else 1
        results: dict[str, list[str] | None] = {}
        if eff_workers <= 1:
            page_caps_cache: dict[int, dict[str, pymupdf.Rect]] = {}
            for key, r in jobs:
                if r is None:
                    results[key] = None
                else:
                    results[key] = audit_chapter(
                        doc, key, page_range=r, toc=toc, page_caps_cache=page_caps_cache
                    )
            return results

        n_chunks = min(len(jobs), eff_workers)
        base, rem = divmod(len(jobs), n_chunks)
        task_args: list[tuple] = []
        cur = 0
        for i in range(n_chunks):
            sz = base + (1 if i < rem else 0)
            task_args.append((pdf_path, jobs[cur : cur + sz], use_cache))
            cur += sz
        for batch in run_page_tasks(task_args, _audit_chapter_worker, workers=eff_workers):
            for key, fails in batch:
                results[key] = fails
        return results
    finally:
        _evict_doc_cache(doc)
        doc.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit figure clips for obstacle overlaps")
    parser.add_argument("--book", required=True)
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--chapters", nargs="*", help="Optional chapter keys to audit")
    parser.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")
    parser.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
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

    results = audit_chapters_batch(
        args.pdf,
        keys,
        workers=args.workers,
        use_cache=not args.no_cache,
    )
    all_failures: list[str] = []
    for key in keys:
        fails = results.get(key)
        if fails is None:
            print(f"WARN: {key}: NO_TOC_MATCH (skipped)")
            continue
        if fails:
            all_failures.extend(fails)
        else:
            print(f"PASS: {key}")

    if all_failures:
        for f in all_failures:
            print(f"FAIL: {f}")
        sys.exit(1)
    print(f"ALL PASS ({len(keys)} chapter(s))")


if __name__ == "__main__":
    main()
