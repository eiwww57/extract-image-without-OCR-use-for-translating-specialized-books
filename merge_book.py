import argparse
import glob
import os
import sys


def get_chapter_files(directory: str, exclude_name: str | None = None) -> list[str]:
    """Return sorted chapter Markdown filenames in directory."""
    files = []
    for path in sorted(glob.glob(os.path.join(directory, "*.md"))):
        name = os.path.basename(path)
        if exclude_name and name == exclude_name:
            continue
        if name.endswith("_VI.md"):
            continue
        files.append(name)
    return files


def main():
    parser = argparse.ArgumentParser(
        description="Merge translated Markdown chapters into a single book file after verifying completeness."
    )
    parser.add_argument("--raw-dir", required=True, help="Directory containing raw source chapter .md files")
    parser.add_argument("--out-dir", required=True, help="Directory containing translated chapter .md files")
    parser.add_argument("--out-file", required=True, help="Destination path for merged Markdown book")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Merge even if some raw chapters are not yet translated",
    )
    args = parser.parse_args()

    if not os.path.isdir(args.out_dir):
        print(f"ERROR: Output directory not found: {args.out_dir}")
        sys.exit(1)

    out_basename = os.path.basename(args.out_file)
    translated_names = get_chapter_files(args.out_dir, exclude_name=out_basename)

    if not args.force:
        if not os.path.isdir(args.raw_dir):
            print(f"ERROR: Raw directory not found: {args.raw_dir}")
            sys.exit(1)
        raw_names = set(get_chapter_files(args.raw_dir))
        missing = sorted(raw_names - set(translated_names))
        if missing:
            print(f"BLOCKED: Cannot merge yet. {len(missing)}/{len(raw_names)} chapter(s) still untranslated:")
            for m in missing:
                print(f"  - {m}")
            sys.exit(1)

    if not translated_names:
        print(f"ERROR: No translated chapter files found in '{args.out_dir}'.")
        sys.exit(1)

    parts = []
    for name in translated_names:
        fpath = os.path.join(args.out_dir, name)
        with open(fpath, "r", encoding="utf-8") as f:
            parts.append(f.read().strip())

    os.makedirs(os.path.dirname(args.out_file) or ".", exist_ok=True)
    merged_text = "\n\n---\n\n".join(parts) + "\n"
    with open(args.out_file, "w", encoding="utf-8") as f:
        f.write(merged_text)

    size_kb = os.path.getsize(args.out_file) / 1024
    print(f"OK: Merged {len(translated_names)} chapter(s) -> '{args.out_file}' ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
