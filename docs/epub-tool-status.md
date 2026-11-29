---
cursor:
  subagentId: "bc-7a67da92-86f9-58cd-896f-96c964d4596a"
---

# EPUB translation tool — status

**Date:** 2026-11-29 (Asia/Saigon)  
**Workspace:** `C:\Users\admin\Downloads\EPUB`  
**Scope:** CLI + Cursor agent workflow only.

## User decision (2026-11-29)

**Không làm app desktop/web nữa.** Tiếp tục dùng `book_pipeline.py` và skill trong Cursor như hiện tại. Các mục *Recommended next plan (desktop)* bên dưới chỉ là lưu khảo khảo — **đã hủy**.

## Verdict

What exists today is a **local Python CLI pipeline** for EPUB/PDF → Markdown chapter extract, glossary filter, verify, and merge — wired for Cursor agent workflows (`translate-nonfiction`), **not** a desktop or web app. There is **no** `package.json`, Electron, Tauri, React, or GUI code in the folder.

~~**Recommended app path**~~ *(canceled)* — user chose to stay on CLI/agents only.

## What the tool does today

Orchestrator: `.agents/skills/translate-nonfiction/scripts/book_pipeline.py`

| Command | Purpose |
|---------|---------|
| `prepare <file.epub\|.pdf> --book <slug>` | Extract chapters → `raw/<slug>/`, images → `output/<slug>/images/` |
| `status --book <slug>` | Count translated vs pending chapters |
| `glossary <raw-chapter.md> --domain <domain>` | Filter domain glossary for one chapter |
| `postprocess --book <slug> [--pdf ...]` | Verify translations; optional PDF figure insert |
| `merge --book <slug>` | Merge chapters into `output/<slug>/<slug>_VI.md` when complete |

Supporting scripts (same `scripts/` folder): `epub_extractor.py`, `pdf_text_extractor.py`, `pdf_figure_extractor.py`, `glossary_matcher.py`, `verify_translation.py`. Root helper still in use: `merge_book.py`.

**`make_toc.py` removed (2026-11-29):** was a leftover Bitcoin one-shot; TOC workflow remains skill **`markdown-toc-anchors`** (`.agents/skills/markdown-toc-anchors/SKILL.md`).

Domain rules live in `AGENTS.md`, `.agents/rules/`, glossaries under `glossaries/`, and skill docs under `.agents/skills/`.

## How to run (today)

Environment checked on this machine: **Python 3.14.10**, **pymupdf 2.2** installed. No root README / `requirements.txt` / `pyproject.toml`.

```powershell
cd C:\Users\admin\Downloads\EPUB

# Prepare from EPUB or PDF
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py prepare "book.epub" --book my-book
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py prepare "book.pdf" --book my-book

# Progress
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py status --book my-book

# Glossary for one chapter
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py glossary raw/my-book/01_chapter.md --domain AI_Coding

# Verify (+ optional PDF figures)
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py postprocess --book my-book --pdf "book.pdf"

# Merge when all chapters exist in output/
python .agents/skills/translate-nonfiction/scripts/book_pipeline.py merge --book my-book
```

Smoke check on this machine: `status --book beyond-vibe-coding` → **14/14 translated, ready to merge**.

**External dependency:** `pymupdf` (PDF path only). EPUB path uses stdlib (`zipfile`, XML, HTMLParser).

## What’s missing for a usable desktop app

1. **No GUI** — all UX is CLI + Cursor agent prompts.
2. **No packaging** — no installer, no single `.exe`, no app icon/shortcut.
3. **No project manifest** — no `requirements.txt` / `pyproject.toml`; no root README for non-agent users.
4. **Translation step is outside the scripts** — prepare/glossary/verify/merge are automated; actual EN→VI chapter translation is done by agents following `SKILL.md`, not by a local LLM/API button in the tool.
5. ~~Leftover `make_toc.py`~~ — **deleted** 2026-11-29; use skill `markdown-toc-anchors`.
6. **Workspace is mixed** — large book assets (`raw/`, `output/`, EPUBs, PDFs) sit beside the tool; a shippable app needs a clean package boundary.

## Recommended next plan (desktop, stack-aligned)

### Why not Electron / Tauri first?

| Option | Fit with current folder |
|--------|-------------------------|
| **CustomTkinter / Flet (Python GUI)** | **Best fit** — same language as `book_pipeline.py`; can call existing modules/subprocess without a rewrite. |
| Electron | Requires Node + frontend stack that **does not exist** here; only justified later if web UI reuse is needed. |
| Tauri | Requires Rust + frontend; **no** Rust/JS app tree present. |

User chose **desktop**. Prefer **Python-native GUI** matching the Antigravity/CLI stack already in `EPUB`.

### Phase 0 — Harden the CLI (small, before UI)

1. Add root `requirements.txt` (at least `pymupdf`) and a short `README.md` with the commands above.
2. Keep `book_pipeline.py` as the single backend API surface (subprocess or importable functions).
3. Optionally generalize `make_toc.py` later; do not block the app on it.

### Phase 1 — Desktop shell (MVP)

Build `app/` (or `desktop/`) with **CustomTkinter** (lightweight, Windows-friendly) **or Flet** (more modern layout):

- Pick source EPUB/PDF + book slug + domain glossary.
- Buttons: Prepare → Status refresh → Glossary for selected chapter → Postprocess → Merge.
- Live log panel streaming subprocess stdout/stderr.
- Open `raw/<book>/` and `output/<book>/` in Explorer.
- Status table: chapter name / translated Y/N.

Do **not** rewrite extractors; wrap them.

### Phase 2 — Packaging

- PyInstaller (or Briefcase) → Windows `.exe` / folder build.
- Bundle or document `pymupdf` install; pin Python version for builds.
- App data: let user choose workspace root (default: folder next to exe or last-used path).

### Phase 3 — Optional product upgrades

- In-app Markdown preview of a chapter.
- Hook for “send chapter to Cursor / external translator” (still agent-assisted unless an API key path is added).
- Calibre / EPUB export after TOC-anchors skill.
- Only then reconsider Electron/Tauri if a shared web UI is required.

## Quick notes / non-fixes this pass

- **Not rewritten** — inventory + plan only, per request.
- **No broken blocker found** for the core pipeline on this machine (`book_pipeline` help + status OK; pymupdf present).
- Gaps that look “broken” for newcomers but are packaging gaps, not runtime failures: missing root README/`requirements.txt`.
- User asked delete (2026-11-29 Asia/Saigon): removed `C:\Users\admin\Downloads\EPUB\make_toc.py`.

## Related

- Internal inventory: `internal/epub-folder-inventory.md`
- Skill entry: `C:\Users\admin\Downloads\EPUB\.agents\skills\translate-nonfiction\SKILL.md`
