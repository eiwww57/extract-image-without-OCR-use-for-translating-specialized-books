import argparse
import glob
import json
import os
import subprocess
import sys
from pathlib import Path

VERIFY_SCRIPTS = Path(__file__).resolve().parent
SKILLS_ROOT = Path(__file__).resolve().parents[2]
EXTRACT_SCRIPTS = SKILLS_ROOT / "extract-book-layout" / "scripts"
TRANSLATE_SCRIPTS = SKILLS_ROOT / "translate-nonfiction" / "scripts"
REPO_ROOT = str(Path(__file__).resolve().parents[4])


def run_step(cmd: list[str], allow_fail: bool = False) -> int:
    """Run a child script with current Python interpreter."""
    result = subprocess.run(cmd, cwd=REPO_ROOT)
    if result.returncode != 0 and not allow_fail:
        sys.exit(result.returncode)
    return result.returncode


def list_md_names(directory: str) -> list[str]:
    if not os.path.isdir(directory):
        return []
    return [
        os.path.basename(p)
        for p in sorted(glob.glob(os.path.join(directory, "*.md")))
        if not os.path.basename(p).endswith("_VI.md")
    ]


def chunks_manifest_path(book: str) -> str:
    return os.path.join(REPO_ROOT, "raw", book, "chunks_manifest.json")


def load_chunks_manifest(book: str) -> dict | None:
    path = chunks_manifest_path(book)
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def chunk_output_dir(book: str) -> str:
    return os.path.join(REPO_ROOT, "output", book, "chunks")


def run_steps_parallel(cmds: list[list[str]]) -> None:
    """Run independent child scripts concurrently and exit on first non-zero returncode."""
    procs = [subprocess.Popen(cmd, cwd=REPO_ROOT) for cmd in cmds]
    codes = [p.wait() for p in procs]
    for code in codes:
        if code != 0:
            sys.exit(code)


def _verify_in_process(raw_path: str, out_path: str) -> int:
    """Verify raw/translated pair in-process to avoid spawning Python per chunk."""
    if str(VERIFY_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(VERIFY_SCRIPTS))
    import verify_translation

    passed, issues, summary = verify_translation.verify_pair(raw_path, out_path)
    if passed:
        print(summary)
        return 0
    print("FAIL:")
    for issue in issues:
        print(f"- {issue}")
    return 1


def _append_perf_flags(cmd: list[str], args, allow_cache: bool = True) -> None:
    if getattr(args, "workers", None) is not None:
        cmd.extend(["--workers", str(args.workers)])
    if allow_cache and getattr(args, "no_cache", False):
        cmd.append("--no-cache")


def cmd_prepare(args):
    src = args.source
    if not os.path.exists(src):
        print(f"ERROR: Source file not found: {src}")
        sys.exit(1)

    raw_dir = os.path.join("raw", args.book)
    images_dir = os.path.join("output", args.book, "images")
    ext = os.path.splitext(src)[1].lower()

    if ext == ".epub":
        run_step([
            sys.executable,
            str(EXTRACT_SCRIPTS / "epub_extractor.py"),
            src,
            "--out-dir",
            raw_dir,
            "--images-dir",
            images_dir,
        ])
    elif ext == ".pdf":
        pdf_cmd = [
            sys.executable,
            str(EXTRACT_SCRIPTS / "pdf_text_extractor.py"),
            src,
            "--out-dir",
            raw_dir,
        ]
        if args.include_front_matter:
            pdf_cmd.append("--include-front-matter")
        if getattr(args, "toc_level", "auto") != "auto":
            pdf_cmd.extend(["--toc-level", args.toc_level])
        _append_perf_flags(pdf_cmd, args, allow_cache=False)
        run_step(pdf_cmd)
    else:
        print(f"ERROR: Unsupported file format '{ext}'. Expected .epub or .pdf.")
        sys.exit(1)


def cmd_status(args):
    manifest = load_chunks_manifest(args.book)
    if manifest and manifest.get("chunks"):
        out_chunks = chunk_output_dir(args.book)
        names = [c["chunk_file"] for c in manifest["chunks"]]
        if os.path.isdir(out_chunks):
            done = [n for n in names if os.path.isfile(os.path.join(out_chunks, n))]
        else:
            done = []
        pending = [n for n in names if n not in done]
        print(
            f"Book: {args.book} | Chunks translated: {len(done)}/{len(names)} "
            f"(from {manifest['chunk_count']} chunk(s), max_chars={manifest.get('max_chars')})"
        )
        if pending:
            print("Next pending chunk(s):")
            for f in pending[:15]:
                print(f"  - raw/{args.book}/chunks/{f}")
            if len(pending) > 15:
                print(f"  ... +{len(pending) - 15} more")
        else:
            print("All chunks translated! Run postprocess / merge when ready.")
        return

    raw_dir = os.path.join(REPO_ROOT, "raw", args.book)
    out_dir = os.path.join(REPO_ROOT, "output", args.book)

    raw_files = list_md_names(raw_dir)
    out_files = set(list_md_names(out_dir))

    if not raw_files:
        print(f"WARN: No raw chapters found in 'raw/{args.book}/'.")
        return

    done = [f for f in raw_files if f in out_files]
    pending = [f for f in raw_files if f not in out_files]

    print(f"Book: {args.book} | Translated: {len(done)}/{len(raw_files)}")
    if pending:
        print("Pending chapters:")
        for f in pending:
            print(f"  - raw/{args.book}/{f}")
    else:
        print("All chapters translated! Ready to run 'merge'.")


def cmd_glossary(args):
    cmd = [
        sys.executable,
        str(TRANSLATE_SCRIPTS / "glossary_matcher.py"),
        args.raw_file,
        "--glossary-dir",
        args.glossary_dir,
        "--format",
        args.format,
    ]
    if args.domain:
        cmd.extend(["--domain", args.domain])
    if args.out_file:
        cmd.extend(["--out-file", args.out_file])
    run_step(cmd)


def cmd_postprocess(args):
    manifest = load_chunks_manifest(args.book)
    out_chunks = chunk_output_dir(args.book)
    chapter_filter = set(args.chapters) if getattr(args, "chapters", None) else None
    failed = []

    # 1. Attach figures & extract tables first when PDF is provided so verify_translation sees attached images
    if args.pdf:
        if manifest and os.path.isdir(out_chunks):
            attach_cmd = [
                sys.executable,
                str(EXTRACT_SCRIPTS / "attach_figures_to_chunks.py"),
                "--book",
                args.book,
                "--pdf",
                args.pdf,
            ]
            if args.chapters:
                attach_cmd.extend(["--chapters", *args.chapters])
            if getattr(args, "no_cache", False):
                attach_cmd.append("--no-cache")
            run_step(attach_cmd)
            if not chapter_filter:
                tab_cmd = [
                    sys.executable,
                    str(EXTRACT_SCRIPTS / "caption_clip_table_extractor.py"),
                    args.pdf,
                    "--out-dir",
                    os.path.join("output", args.book, "images", "tables"),
                ]
                _append_perf_flags(tab_cmd, args, allow_cache=True)
                run_step(tab_cmd)
        else:
            fig_cmd = [
                sys.executable,
                str(EXTRACT_SCRIPTS / "caption_clip_figure_extractor.py"),
                args.pdf,
                "--out-dir",
                os.path.join("output", args.book, "images"),
                "--layout",
                "auto",
            ]
            raw_dir_path = os.path.join(REPO_ROOT, "raw", args.book)
            if os.path.isdir(raw_dir_path):
                fig_cmd.extend(["--raw-dir", os.path.join("raw", args.book)])
            _append_perf_flags(fig_cmd, args, allow_cache=True)
            run_step(fig_cmd)
            tab_cmd = [
                sys.executable,
                str(EXTRACT_SCRIPTS / "caption_clip_table_extractor.py"),
                args.pdf,
                "--out-dir",
                os.path.join("output", args.book, "images", "tables"),
            ]
            _append_perf_flags(tab_cmd, args, allow_cache=True)
            run_step(tab_cmd)

    # 2. Verify translations (in-process — avoids spawning Python per chunk)
    if manifest and os.path.isdir(out_chunks):
        raw_chunks = os.path.join(REPO_ROOT, "raw", args.book, "chunks")
        for entry in manifest["chunks"]:
            fname = entry["chunk_file"]
            if chapter_filter and fname.split("__p")[0] not in chapter_filter:
                continue
            out_path = os.path.join(out_chunks, fname)
            if not os.path.isfile(out_path):
                continue
            print(f"Verifying {fname}...")
            rc = _verify_in_process(os.path.join(raw_chunks, fname), out_path)
            if rc != 0:
                failed.append(fname)
    else:
        raw_dir = os.path.join(REPO_ROOT, "raw", args.book)
        out_dir = os.path.join(REPO_ROOT, "output", args.book)

        raw_files = set(list_md_names(raw_dir))
        out_files = list_md_names(out_dir)

        if not out_files:
            print(f"WARN: No translated files found in 'output/{args.book}/'.")
            return

        for fname in out_files:
            if fname not in raw_files:
                continue
            print(f"Verifying {fname}...")
            rc = _verify_in_process(
                os.path.join(raw_dir, fname),
                os.path.join(out_dir, fname),
            )
            if rc != 0:
                failed.append(fname)

    # 3. Audit PDF figure clips against page obstacles
    if args.pdf and manifest and os.path.isdir(out_chunks):
        audit_cmd = [
            sys.executable,
            str(VERIFY_SCRIPTS / "audit_figures.py"),
            "--book",
            args.book,
            "--pdf",
            args.pdf,
        ]
        if args.chapters:
            audit_cmd.extend(["--chapters", *args.chapters])
        _append_perf_flags(audit_cmd, args, allow_cache=True)
        rc_audit = run_step(audit_cmd, allow_fail=True)
        if rc_audit != 0:
            failed.append("audit_figures")

    if failed:
        print(f"FAIL: {len(failed)} file(s) failed verification: {failed}")
        sys.exit(1)
    print(f"OK: Post-processed '{args.book}' successfully.")


def cmd_audit_figures(args):
    cmd = [
        sys.executable,
        str(VERIFY_SCRIPTS / "audit_figures.py"),
        "--book",
        args.book,
        "--pdf",
        args.pdf,
    ]
    if args.chapters:
        cmd.extend(["--chapters", *args.chapters])
    _append_perf_flags(cmd, args, allow_cache=True)
    run_step(cmd)


def cmd_figures(args):
    images_dir = os.path.join("output", args.book, "images")
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPTS / "caption_clip_figure_extractor.py"),
        args.pdf,
        "--out-dir",
        images_dir,
        "--layout",
        getattr(args, "layout", "auto"),
        "--embedded-fallback",
        getattr(args, "embedded_fallback", "auto"),
    ]
    raw_dir = os.path.join(REPO_ROOT, "raw", args.book)
    if os.path.isdir(raw_dir):
        cmd.extend(["--raw-dir", os.path.join("raw", args.book)])
    if args.page_start is not None:
        cmd.extend(["--page-start", str(args.page_start)])
    if args.page_end is not None:
        cmd.extend(["--page-end", str(args.page_end)])
    if getattr(args, "include_unlabeled", False):
        cmd.append("--include-unlabeled")
    if getattr(args, "debug_overlay", False):
        cmd.append("--debug-overlay")
    _append_perf_flags(cmd, args, allow_cache=True)
    run_step(cmd)


def cmd_table_images(args):
    """Caption-clip table PNGs (mirrors cmd_figures)."""
    images_dir = args.out_dir or os.path.join("output", args.book, "images", "tables")
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPTS / "caption_clip_table_extractor.py"),
        args.pdf,
        "--out-dir",
        images_dir,
    ]
    if args.page_start is not None:
        cmd.extend(["--page-start", str(args.page_start)])
    if args.page_end is not None:
        cmd.extend(["--page-end", str(args.page_end)])
    if args.ids:
        cmd.extend(["--ids", *args.ids])
    if args.no_caption:
        cmd.append("--no-caption")
    if args.zoom is not None:
        cmd.extend(["--zoom", str(args.zoom)])
    if getattr(args, "include_unlabeled", False):
        cmd.append("--include-unlabeled")
    _append_perf_flags(cmd, args, allow_cache=True)
    run_step(cmd)


def cmd_tables(args):
    out_file = args.out_file or os.path.join("output", args.book, "images", "tables.json")
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPTS / "words_cluster_table_extractor.py"),
        args.pdf,
        "--out-file",
        out_file,
    ]
    if args.page_start is not None:
        cmd.extend(["--page-start", str(args.page_start)])
    if args.page_end is not None:
        cmd.extend(["--page-end", str(args.page_end)])
    if args.ids:
        cmd.extend(["--ids", *args.ids])
    if getattr(args, "include_unlabeled", False):
        cmd.append("--include-unlabeled")
    _append_perf_flags(cmd, args, allow_cache=True)
    run_step(cmd)


def cmd_embedded_images(args):
    images_dir = args.out_dir or os.path.join("output", args.book, "images", "embedded")
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPTS / "extract_all_embedded_images.py"),
        args.pdf,
        "--out-dir",
        images_dir,
        "--min-width",
        str(args.min_width),
        "--min-height",
        str(args.min_height),
        "--mode",
        args.mode,
        "--zoom",
        str(args.zoom),
        "--pad",
        str(args.pad),
    ]
    if args.page_start is not None:
        cmd.extend(["--page-start", str(args.page_start)])
    if args.page_end is not None:
        cmd.extend(["--page-end", str(args.page_end)])
    if args.dedupe_xref:
        cmd.append("--dedupe-xref")
    _append_perf_flags(cmd, args, allow_cache=False)
    run_step(cmd)


def cmd_split(args):
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPTS / "split_raw_chunks.py"),
        "--book",
        args.book,
        "--max-chars",
        str(args.max_chars),
    ]
    if args.skip:
        cmd.extend(["--skip", *args.skip])
    run_step(cmd)


def cmd_merge(args):
    raw_dir = os.path.join("raw", args.book)
    out_dir = os.path.join("output", args.book)
    out_file = args.out_file or os.path.join("output", args.book, f"{args.book}_VI.md")

    cmd = [
        sys.executable,
        os.path.join(REPO_ROOT, "merge_book.py"),
        "--raw-dir",
        raw_dir,
        "--out-dir",
        out_dir,
        "--out-file",
        out_file,
    ]
    if args.force:
        cmd.append("--force")
    run_step(cmd)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Automated book translation pipeline orchestrator.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_prep = subparsers.add_parser(
        "prepare",
        help="Extract text to raw/<book>/ (for .epub also images; for .pdf run 'figures')",
    )
    p_prep.add_argument("source", help="Path to .epub or .pdf file")
    p_prep.add_argument("--book", required=True, help="Book folder slug (e.g. beyond-vibe-coding)")
    p_prep.add_argument("--include-front-matter", action="store_true", help="Include Cover/Copyright/TOC in PDF extraction")
    p_prep.add_argument(
        "--toc-level",
        choices=("auto", "1", "2"),
        default="auto",
        help="TOC split level for PDFs: auto (default), 1 (legacy level-1 only), or 2 (split by level-2)",
    )
    p_prep.add_argument("--workers", type=int, help="Parallel worker processes for PDF text extraction")
    p_prep.set_defaults(func=cmd_prepare)

    p_stat = subparsers.add_parser("status", help="Show translated vs pending chapters")
    p_stat.add_argument("--book", required=True, help="Book folder slug")
    p_stat.set_defaults(func=cmd_status)

    p_glos = subparsers.add_parser("glossary", help="Filter domain glossary for a single raw chapter")
    p_glos.add_argument("raw_file", help="Path to raw chapter .md file")
    p_glos.add_argument("--glossary-dir", default="glossaries", help="Glossary directory")
    p_glos.add_argument("--domain", help="Target domain folder or file in glossaries/ (e.g. AI_Coding)")
    p_glos.add_argument("--format", choices=("md", "json"), default="md")
    p_glos.add_argument("--out-file", help="Optional output file")
    p_glos.set_defaults(func=cmd_glossary)

    p_post = subparsers.add_parser(
        "postprocess",
        help="Verify translations; with --pdf also attach figures, extract tables, and audit figures",
    )
    p_post.add_argument("--book", required=True, help="Book folder slug")
    p_post.add_argument(
        "--pdf",
        help="Optional source .pdf: run figure attachment, table extraction, and figure audit",
    )
    p_post.add_argument("--chapters", nargs="*", help="Optional chapter keys for audit_figures")
    p_post.add_argument("--workers", type=int, help="Parallel worker processes for PDF steps")
    p_post.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    p_post.set_defaults(func=cmd_postprocess)

    p_aud = subparsers.add_parser(
        "audit-figures",
        help="Audit figure clips against PDF page obstacles (prose, captions, tables, callouts)",
    )
    p_aud.add_argument("--book", required=True, help="Book folder slug")
    p_aud.add_argument("--pdf", required=True, help="Path to source .pdf")
    p_aud.add_argument("--chapters", nargs="*", help="Optional chapter keys to audit")
    p_aud.add_argument("--workers", type=int, help="Parallel worker processes")
    p_aud.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    p_aud.set_defaults(func=cmd_audit_figures)

    p_fig = subparsers.add_parser(
        "figures",
        help="Extract PDF figures via caption-clip (FIGURE near artwork) to output/<book>/images/",
    )
    p_fig.add_argument("pdf", help="Path to source .pdf")
    p_fig.add_argument("--book", required=True, help="Book folder slug")
    p_fig.add_argument("--page-start", type=int, help="Inclusive start page index (0-based)")
    p_fig.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    p_fig.add_argument(
        "--include-unlabeled",
        action="store_true",
        help="Also extract unlabeled vector graphs (e.g. exercise plots without FIGURE captions)",
    )
    p_fig.add_argument(
        "--debug-overlay",
        action="store_true",
        help="Write debug_pXXXX.png overlays with caption/clip boxes",
    )
    p_fig.add_argument(
        "--layout",
        choices=("auto", "flat", "per-section"),
        default="auto",
        help="Output layout: auto-detect section-reset numbering, flat, or per-section",
    )
    p_fig.add_argument(
        "--embedded-fallback",
        choices=("auto", "off"),
        default="auto",
        help="Auto-extract embedded rasters when a PDF has 0 Figure captions (default: auto; off for legacy 0-figure behavior)",
    )
    p_fig.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")
    p_fig.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    p_fig.set_defaults(func=cmd_figures)

    p_tab_img = subparsers.add_parser(
        "table-images",
        help=(
            "Extract PDF table PNGs via caption-clip (TABLE/Table/Bảng near grid) "
            "to output/<book>/images/tables/"
        ),
    )
    p_tab_img.add_argument("pdf", help="Path to source .pdf")
    p_tab_img.add_argument("--book", required=True, help="Book folder slug")
    p_tab_img.add_argument(
        "--out-dir",
        help="Output dir (default: output/<book>/images/tables)",
    )
    p_tab_img.add_argument("--page-start", type=int, help="Inclusive start page index (0-based)")
    p_tab_img.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    p_tab_img.add_argument("--ids", nargs="*", help="Only extract these table ids")
    p_tab_img.add_argument(
        "--no-caption",
        action="store_true",
        help="Crop grid only (exclude Table N title line)",
    )
    p_tab_img.add_argument("--zoom", type=float, help="Render zoom (default: extractor 2.5)")
    p_tab_img.add_argument(
        "--include-unlabeled",
        action="store_true",
        help="Also extract unlabeled grid tables (e.g. exercise tables without Table N)",
    )
    p_tab_img.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")
    p_tab_img.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    p_tab_img.set_defaults(func=cmd_table_images)

    p_tab = subparsers.add_parser(
        "tables",
        help="Extract PDF table cell text near Table N captions → JSON (find_tables + words-cluster)",
    )
    p_tab.add_argument("pdf", help="Path to source .pdf")
    p_tab.add_argument("--book", required=True, help="Book folder slug")
    p_tab.add_argument("--page-start", type=int, default=0)
    p_tab.add_argument("--page-end", type=int, help="Exclusive end page index (0-based)")
    p_tab.add_argument("--ids", nargs="*", help="Only keep these table ids")
    p_tab.add_argument("--out-file", help="JSON output path (default: output/<book>/images/tables.json)")
    p_tab.add_argument(
        "--include-unlabeled",
        action="store_true",
        help="Also extract unlabeled grid tables (e.g. exercise tables without Table N)",
    )
    p_tab.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")
    p_tab.add_argument("--no-cache", action="store_true", help="Disable disk layout cache")
    p_tab.set_defaults(func=cmd_tables)

    p_emb = subparsers.add_parser(
        "embedded-images",
        help="Dump all unique embedded raster images from PDF (no caption matching)",
    )
    p_emb.add_argument("pdf", help="Path to source .pdf")
    p_emb.add_argument("--book", required=True, help="Book folder slug")
    p_emb.add_argument(
        "--out-dir",
        help="Output dir (default: output/<book>/images/embedded)",
    )
    p_emb.add_argument("--page-start", type=int, help="Inclusive 0-based start page")
    p_emb.add_argument("--page-end", type=int, help="Exclusive 0-based end page")
    p_emb.add_argument("--min-width", type=int, default=40)
    p_emb.add_argument("--min-height", type=int, default=40)
    p_emb.add_argument("--mode", choices=("render", "raw"), default="render")
    p_emb.add_argument("--zoom", type=float, default=3.0)
    p_emb.add_argument(
        "--pad",
        type=float,
        default=12.0,
        help="Padding (pt) around embedded image bbox when rendering",
    )
    p_emb.add_argument("--dedupe-xref", action="store_true")
    p_emb.add_argument("--workers", type=int, help="Parallel worker processes (default: auto)")
    p_emb.set_defaults(func=cmd_embedded_images)

    p_split = subparsers.add_parser("split", help="Split long raw chapters into raw/<book>/chunks/")
    p_split.add_argument("--book", required=True, help="Book folder slug")
    p_split.add_argument("--max-chars", type=int, default=20000, help="Max characters per chunk")
    p_split.add_argument(
        "--skip",
        nargs="*",
        default=["141_Index.md"],
        help="Raw .md basenames to skip",
    )
    p_split.set_defaults(func=cmd_split)

    p_merge = subparsers.add_parser("merge", help="Merge translated chapters only when all chapters are translated")
    p_merge.add_argument("--book", required=True, help="Book folder slug")
    p_merge.add_argument("--out-file", help="Optional merged file path")
    p_merge.add_argument("--force", action="store_true", help="Force merge even if incomplete")
    p_merge.set_defaults(func=cmd_merge)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
