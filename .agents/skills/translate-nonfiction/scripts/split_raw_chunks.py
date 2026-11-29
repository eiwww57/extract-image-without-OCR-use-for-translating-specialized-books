"""Split long raw Markdown chapters into translation-sized chunks with manifest."""

import argparse
import json
import os
import re
import sys

DEFAULT_MAX_CHARS = 20_000
SKIP_NAMES = {"manifest.json"}

PREFER_BREAK = re.compile(
    r"(?m)^(?:#\s|SECTION\s+\d|Chapter\s+\d|■\s|EXAMPLE\s+\d|■Exercises)",
)


def split_body(body: str, max_chars: int) -> list[str]:
    if len(body) <= max_chars:
        return [body]

    paras = re.split(r"\n\n+", body.strip())
    parts: list[str] = []
    buf: list[str] = []
    buf_len = 0

    def flush():
        nonlocal buf, buf_len
        if buf:
            parts.append("\n\n".join(buf).strip())
            buf = []
            buf_len = 0

    for p in paras:
        plen = len(p) + (2 if buf else 0)
        if buf_len + plen > max_chars and buf:
            flush()
        if len(p) > max_chars:
            flush()
            # hard split long paragraph
            for i in range(0, len(p), max_chars):
                parts.append(p[i : i + max_chars])
            continue
        buf.append(p)
        buf_len += plen

    flush()

    if len(parts) <= 1:
        return parts

    # merge tiny tail
    if len(parts) >= 2 and len(parts[-1]) < max_chars // 4:
        parts[-2] = parts[-2] + "\n\n" + parts[-1]
        parts.pop()
    return parts


def process_file(src_path: str, chunks_dir: str, max_chars: int) -> list[dict]:
    with open(src_path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    base = os.path.splitext(os.path.basename(src_path))[0]
    records: list[dict] = []

    if len(text) <= max_chars:
        part_name = f"{base}__p01.md"
        part_path = os.path.join(chunks_dir, part_name)
        with open(part_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        records.append(
            {
                "source": os.path.basename(src_path),
                "part": 1,
                "chunk_file": part_name,
                "chars": len(text),
            }
        )
        return records

    lines = text.splitlines()
    heading = lines[0] if lines and lines[0].startswith("#") else f"# {base}"
    body = "\n".join(lines[1:] if lines and lines[0].startswith("#") else lines)
    segments = split_body(body, max_chars)

    for i, seg in enumerate(segments, 1):
        part_name = f"{base}__p{i:02d}.md"
        content = heading + "\n\n" + seg.strip() + "\n"
        part_path = os.path.join(chunks_dir, part_name)
        with open(part_path, "w", encoding="utf-8") as f:
            f.write(content)
        records.append(
            {
                "source": os.path.basename(src_path),
                "part": i,
                "chunk_file": part_name,
                "chars": len(content),
            }
        )
    return records


def main():
    parser = argparse.ArgumentParser(description="Split raw/<book>/*.md into raw/<book>/chunks/")
    parser.add_argument("--book", required=True, help="Book slug")
    parser.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS)
    parser.add_argument("--skip", nargs="*", default=[], help="Basenames to skip (e.g. 141_Index.md)")
    args = parser.parse_args()

    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
    raw_dir = os.path.join(repo, "raw", args.book)
    chunks_dir = os.path.join(raw_dir, "chunks")
    os.makedirs(chunks_dir, exist_ok=True)

    skip = set(args.skip)
    all_chunks: list[dict] = []

    for name in sorted(os.listdir(raw_dir)):
        if not name.endswith(".md") or name in skip:
            continue
        records = process_file(os.path.join(raw_dir, name), chunks_dir, args.max_chars)
        all_chunks.extend(records)

    manifest = {
        "book": args.book,
        "max_chars": args.max_chars,
        "chunk_count": len(all_chunks),
        "chunks": all_chunks,
    }
    manifest_path = os.path.join(raw_dir, "chunks_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    multi = sum(1 for c in all_chunks if c["part"] > 1 or True)
    sources = {c["source"] for c in all_chunks}
    split_sources = [s for s in sources if sum(1 for c in all_chunks if c["source"] == s) > 1]
    print(f"OK: {len(all_chunks)} chunk(s) from {len(sources)} source file(s) in raw/{args.book}/chunks/")
    print(f"OK: Split {len(split_sources)} file(s) into multiple parts")
    print(f"OK: Manifest -> raw/{args.book}/chunks_manifest.json")


if __name__ == "__main__":
    main()