# -*- coding: utf-8 -*-
"""Build Vietnamese index from cleaned English sections (MyMemory + glossary fixes)."""
from __future__ import annotations

import re
import time
from pathlib import Path

from deep_translator import MyMemoryTranslator

ROOT = Path(r"C:\Users\admin\Downloads\EPUB")
SEC_DIR = ROOT / "docs/agent-notes/76_index_sections"
OUT = ROOT / "output/computer-networking-top-down-8th/76_Index.md"

TRANSLATOR = MyMemoryTranslator(source="en-US", target="vi-VN")

# Light post-fixes (preserve acronyms; fix index cross-refs)
TERM_FIXES: list[tuple[str, str]] = [
    (r"\bXem also\b", "Xem thêm"),
    (r"\bSee also\b", "Xem thêm"),
    (r"\bso với\b", "so với"),  # noop anchor
    (r"\bversus\b", "so với"),
    (r"\bđược định nghĩa\b", "được định nghĩa"),
    (r"\bdefined\b", "được định nghĩa"),
]

CHUNK = 420


def translate_text(text: str) -> str:
    """Translate English index blob in chunks with retries."""
    if not text.strip():
        return ""
    parts: list[str] = []
    start = 0
    n = len(text)
    while start < n:
        end = min(start + CHUNK, n)
        if end < n:
            # break at comma or semicolon near end
            m = max(text.rfind(", ", start, end), text.rfind("; ", start, end))
            if m > start + 80:
                end = m + 1
        piece = text[start:end].strip()
        if piece:
            for attempt in range(5):
                try:
                    parts.append(TRANSLATOR.translate(piece))
                    break
                except Exception:
                    time.sleep(1.5 * (attempt + 1))
            else:
                parts.append(piece)
            time.sleep(0.35)
        start = end
    return " ".join(parts)


def apply_fixes(text: str) -> str:
    for pat, repl in TERM_FIXES:
        text = re.sub(pat, repl, text, flags=re.IGNORECASE)
    return text


def main() -> None:
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lines = ["# Chỉ mục", ""]
    for L in letters:
        sec_path = SEC_DIR / f"{L}.txt"
        if not sec_path.exists():
            continue
        raw = sec_path.read_text(encoding="utf-8").strip()
        if raw.startswith(f"{L} "):
            raw = raw[2:].strip()
        print(f"Translating {L} ({len(raw)} chars)...", flush=True)
        vi = translate_text(raw)
        vi = apply_fixes(vi)
        lines.append(f"## {L}")
        lines.append("")
        lines.append(vi)
        lines.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()