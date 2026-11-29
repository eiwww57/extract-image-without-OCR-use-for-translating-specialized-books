import argparse
import glob
import json
import os
import re
import sys


def strip_md_formatting(text: str) -> str:
    return re.sub(r"[*_`]+", "", text).strip()


def expand_search_variants(raw_term: str) -> list[str]:
    """Generate searchable English variants from a glossary term cell."""
    clean = strip_md_formatting(raw_term)
    variants: list[str] = []

    for part in re.split(r"\s*/\s*", clean):
        part = part.strip()
        if not part:
            continue
        # Extract parenthetical acronyms or aliases, e.g., "Large language model (LLM)"
        paren_matches = re.findall(r"\(([^)]+)\)", part)
        base = re.sub(r"\s*\([^)]+\)", "", part).strip()
        if base:
            variants.append(base)
        for pm in paren_matches:
            pm = pm.strip()
            if pm:
                variants.append(pm)

    # Deduplicate preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for v in variants:
        if v not in seen and len(v) >= 2:
            seen.add(v)
            unique.append(v)
    return unique


def resolve_glossary_files(glossary_dir: str, domain: str | None = None) -> list[str]:
    """Resolve target glossary .md files by domain (folder or file name) without scanning unrelated folders."""
    if not domain:
        return sorted(glob.glob(os.path.join(glossary_dir, "**", "*.md"), recursive=True))

    candidate_dir = os.path.join(glossary_dir, domain)
    if os.path.isdir(candidate_dir):
        return sorted(glob.glob(os.path.join(candidate_dir, "**", "*.md"), recursive=True))

    candidate_file = os.path.join(glossary_dir, domain if domain.endswith(".md") else f"{domain}.md")
    if os.path.isfile(candidate_file):
        return [candidate_file]

    print(f"ERROR: Domain '{domain}' not found in '{glossary_dir}/'.")
    sys.exit(1)


def load_glossaries(glossary_dir: str, domain: str | None = None) -> list[dict]:
    """Load Markdown glossary tables from the specified domain (or all if omitted)."""
    entries: list[dict] = []
    for path in resolve_glossary_files(glossary_dir, domain):
        rel_path = os.path.relpath(path, glossary_dir)
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s.startswith("|"):
                    continue
                cells = [c.strip() for c in s.strip("|").split("|")]
                if len(cells) < 2:
                    continue
                first = strip_md_formatting(cells[0])
                if not first or first.startswith(":---") or first.startswith("---") or first.lower() == "thuật ngữ gốc":
                    continue
                entries.append(
                    {
                        "source": rel_path,
                        "term": first,
                        "standard": strip_md_formatting(cells[1]),
                        "note": strip_md_formatting(cells[2]) if len(cells) > 2 else "",
                        "variants": expand_search_variants(cells[0]),
                    }
                )
    return entries


def term_matches_text(variant: str, text: str) -> bool:
    """Match a term variant in text using word boundaries; case-sensitive for pure uppercase acronyms."""
    escaped = re.escape(variant)
    is_acronym = variant.isupper() and len(variant) <= 6 and variant.isalpha()
    flags = 0 if is_acronym else re.IGNORECASE
    return bool(re.search(rf"\b{escaped}\b", text, flags=flags))


def match_glossary_for_file(raw_file: str, glossary_dir: str, domain: str | None = None) -> list[dict]:
    """Return only glossary entries whose terms appear in raw_file."""
    with open(raw_file, "r", encoding="utf-8") as f:
        text = f.read()

    all_entries = load_glossaries(glossary_dir, domain=domain)
    matched: list[dict] = []
    for entry in all_entries:
        if any(term_matches_text(v, text) for v in entry["variants"]):
            matched.append(entry)
    return matched


def main():
    parser = argparse.ArgumentParser(
        description="Filter domain glossary to only terms appearing in a target raw chapter."
    )
    parser.add_argument("raw_file", help="Path to source chapter .md file")
    parser.add_argument("--glossary-dir", default="glossaries", help="Glossary directory (default: glossaries)")
    parser.add_argument(
        "--domain",
        help="Target domain folder or file in glossaries/ (e.g. AI_Coding, system-network, economics-blockchain)",
    )
    parser.add_argument("--format", choices=("md", "json"), default="md", help="Output format")
    parser.add_argument("--out-file", help="Optional path to save filtered glossary")
    args = parser.parse_args()

    if not os.path.exists(args.raw_file):
        print(f"ERROR: File not found: {args.raw_file}")
        sys.exit(1)

    matched = match_glossary_for_file(args.raw_file, args.glossary_dir, domain=args.domain)

    if args.format == "json":
        payload = [
            {"term": m["term"], "standard": m["standard"], "note": m["note"], "source": m["source"]}
            for m in matched
        ]
        output = json.dumps(payload, ensure_ascii=False, indent=2)
    else:
        lines = [
            f"# Thuật ngữ đối chiếu cho `{os.path.basename(args.raw_file)}` ({len(matched)} mục)",
            "",
            "| Thuật ngữ gốc | Cách xử lý chuẩn | Ghi chú |",
            "| :--- | :--- | :--- |",
        ]
        for m in matched:
            lines.append(f"| **{m['term']}** | {m['standard']} | {m['note']} |")
        output = "\n".join(lines) + "\n"

    if args.out_file:
        os.makedirs(os.path.dirname(args.out_file) or ".", exist_ok=True)
        with open(args.out_file, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"OK: Matched {len(matched)} glossary term(s) -> '{args.out_file}'")
    else:
        print(output)


if __name__ == "__main__":
    main()
