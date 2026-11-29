---
cursor:
  subagentId: "bc-7a67da92-86f9-58cd-896f-96c964d4596a"
---

# EPUB folder inventory (short)

**Root:** `C:\Users\admin\Downloads\EPUB`  
**Inventoried:** 2026-11-29 Asia/Saigon  
**User decision:** không làm app (desktop/web); giữ CLI + agent workflow.

## Top-level

| Name | Role |
|------|------|
| `.agents/` | Skills + rules; **tool code** under `skills/translate-nonfiction/scripts/` |
| `glossaries/` | Domain term banks (`economics-blockchain.md`, `system-network.md`, `AI_Coding/`) |
| `raw/` | Extracted source chapters (books: Basic_of_BitCoins, beyond-vibe-coding, ddia, ddia_chapters) |
| `output/` | Translated chapters + images (beyond-vibe-coding, ddia, The Basics of Bitcoin) |
| `image/` | Loose image assets (~150) |
| `AGENTS.md` | Project translation rules |
| `merge_book.py` | Merge CLI (stdlib) |
| ~~`make_toc.py`~~ | **Deleted** 2026-11-29 — was leftover; TOC = skill `markdown-toc-anchors` |
| `*.epub` / `*.pdf` / unzipped book copies | Source materials, not app code |

## Manifests / frameworks

- **None:** no `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, Electron, Tauri, or GUI entry.
- Stack present: **Python 3.14 + argparse CLIs**; PDF via **pymupdf**.

## Entry points

1. `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py {prepare,status,glossary,postprocess,merge}`
2. `python merge_book.py --raw-dir ... --out-dir ... --out-file ...`
3. Skill docs: `.agents/skills/translate-nonfiction/SKILL.md`, `markdown-toc-anchors/SKILL.md` (TOC/anchors — **not** `make_toc.py`)

## Recent “Antigravity-era” tool files (≈ 2026-11-28)

- `book_pipeline.py`, `epub_extractor.py`, `glossary_matcher.py`, `pdf_text_extractor.py`, `merge_book.py`, `glossaries/AI_Coding/ai-coding.md`, Beyond Vibe Coding PDF + raw/output for that book.

## App

**Canceled** 2026-11-29 — không triển khai GUI/packaging; xem `docs/epub-tool-status.md`.
