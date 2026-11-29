"""Convert inline LaTeX delimiters from $...$ to \\(...\\) in Markdown files.

Keeps block math ($$...$$) unchanged.
Skips fenced code blocks.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\$)([^\n$]+?)(?<!\\)\$(?!\$)")


def convert_text(text: str) -> tuple[str, int]:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    in_code_fence = False
    in_block_math = False
    converted = 0

    for line in lines:
        if line.lstrip().startswith("```"):
            in_code_fence = not in_code_fence
            out.append(line)
            continue

        if in_code_fence:
            out.append(line)
            continue

        # Toggle block-math state on standalone $$ delimiters.
        if re.match(r"^\s*\$\$\s*$", line):
            in_block_math = not in_block_math
            out.append(line)
            continue

        if in_block_math:
            out.append(line)
            continue

        def repl(match: re.Match[str]) -> str:
            nonlocal converted
            converted += 1
            return r"\(" + match.group(1) + r"\)"

        out.append(INLINE_MATH_RE.sub(repl, line))

    return "".join(out), converted


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert inline $...$ math to \\(...\\) in Markdown files.")
    parser.add_argument("glob_pattern", help="Glob pattern, e.g. output/book/chunks/*.md")
    args = parser.parse_args()

    base = Path(__file__).resolve().parents[4]
    files = sorted(base.glob(args.glob_pattern))

    files_changed = 0
    total_converted = 0
    for path in files:
        if path.suffix.lower() != ".md":
            continue
        original = path.read_text(encoding="utf-8")
        updated, count = convert_text(original)
        if count > 0 and updated != original:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            total_converted += count

    print(f"OK: files_changed={files_changed}, inline_converted={total_converted}")


if __name__ == "__main__":
    main()
