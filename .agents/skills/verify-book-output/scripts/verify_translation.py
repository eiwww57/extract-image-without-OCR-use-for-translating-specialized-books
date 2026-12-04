import argparse
import os
import re
import sys


def get_blocks(text: str) -> list[str]:
    return [b.strip() for b in re.split(r"\n{2,}", text.strip()) if b.strip()]


def count_code_blocks(text: str) -> int:
    return len(re.findall(r"```", text)) // 2


def get_images(text: str) -> list[str]:
    return re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)


def strip_markup_for_length(text: str) -> str:
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    s = re.sub(r"</?[a-zA-Z][^>\n]{0,120}>", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_example_numbers(text: str, pattern: str) -> set[int]:
    return {int(m.group(1)) for m in re.finditer(pattern, text)}


def find_untranslated_blocks(raw_blocks: list[str], trans_blocks: list[str], raw_full: str) -> list[str]:
    raw_set = {
        b
        for b in raw_blocks
        if len(b) > 80 and not b.startswith("```") and not b.startswith("![")
    }
    untranslated = []
    for idx, tb in enumerate(trans_blocks, 1):
        if tb.startswith("```") or tb.startswith("![") or tb.startswith("$$"):
            continue
        if tb in raw_set or (len(tb) > 140 and tb in raw_full):
            preview = tb[:60].replace("\n", " ") + "..."
            untranslated.append(f"Block {idx}: {preview}")
    return untranslated


def is_pdf_chunk_mode(raw_file: str, raw_imgs: list[str], raw_blocks: list[str]) -> bool:
    parts = os.path.normpath(raw_file).split(os.sep)
    if "chunks" in parts:
        return True
    if len(raw_imgs) == 0 and any(len(b) > 900 for b in raw_blocks):
        return True
    return False


def verify_pair(raw_file: str, translated_file: str) -> tuple[bool, list[str], str]:
    """Verify a raw/translated Markdown pair in-process.

    Returns ``(passed, issues, summary_line)``.
    """
    if not os.path.exists(raw_file) or not os.path.exists(translated_file):
        return False, ["Missing raw or translated file."], ""

    with open(raw_file, "r", encoding="utf-8") as f:
        raw_text = f.read()
    with open(translated_file, "r", encoding="utf-8") as f:
        trans_text = f.read()

    raw_blocks = get_blocks(raw_text)
    trans_blocks = get_blocks(trans_text)
    raw_imgs = get_images(raw_text)
    trans_imgs = get_images(trans_text)
    pdf_mode = is_pdf_chunk_mode(raw_file, raw_imgs, raw_blocks)

    issues: list[str] = []

    # 1. Structure & completeness check
    raw_clean_len = len(strip_markup_for_length(raw_text))
    trans_clean_len = len(strip_markup_for_length(trans_text))
    if raw_clean_len > 200 and trans_clean_len < int(raw_clean_len * 0.45):
        issues.append(
            f"Content truncated: raw_chars={raw_clean_len}, translated_chars={trans_clean_len}"
        )

    if not pdf_mode:
        # EPUB / 1-to-1 Markdown mode: check paragraph count (±20%) and image count
        diff = abs(len(raw_blocks) - len(trans_blocks))
        if diff > max(3, int(len(raw_blocks) * 0.2)):
            issues.append(f"Paragraph mismatch: raw={len(raw_blocks)}, translated={len(trans_blocks)}")
        if raw_imgs != trans_imgs:
            issues.append(f"Image mismatch: raw={len(raw_imgs)}, translated={len(trans_imgs)}")
    else:
        # PDF chunk mode: verify Example numbering coverage and check that all attached image files exist
        raw_ex = extract_example_numbers(raw_text, r"\bEXAMPLE\s+(\d+)\b")
        trans_ex = extract_example_numbers(trans_text, r"(?i)\bVÍ\s+DỤ\s+(\d+)\b")
        if raw_ex and not raw_ex.issubset(trans_ex):
            missing_ex = sorted(raw_ex - trans_ex)
            issues.append(f"Missing translated EXAMPLE(s): {missing_ex}")

        trans_dir = os.path.dirname(os.path.abspath(translated_file))
        missing_imgs = []
        for img_rel in trans_imgs:
            img_abs = os.path.normpath(os.path.join(trans_dir, img_rel))
            if not os.path.isfile(img_abs):
                missing_imgs.append(img_rel)
        if missing_imgs:
            issues.append(f"Broken image link(s) ({len(missing_imgs)}): {missing_imgs[:5]}")

    # 2. Code block count check (```)
    raw_code = count_code_blocks(raw_text)
    trans_code = count_code_blocks(trans_text)
    if raw_code != trans_code:
        issues.append(f"Code block mismatch: raw={raw_code}, translated={trans_code}")

    # 3. Untranslated English blocks check
    untranslated = find_untranslated_blocks(raw_blocks, trans_blocks, raw_text)
    if untranslated:
        issues.append(f"Untranslated blocks ({len(untranslated)}): " + "; ".join(untranslated[:3]))

    if not issues:
        summary = (
            f"PASS: {len(trans_blocks)}/{len(raw_blocks)} blocks | "
            f"chars={trans_clean_len}/{raw_clean_len} | {trans_code} code | {len(trans_imgs)} imgs"
        )
        return True, [], summary
    return False, issues, ""


def main():
    parser = argparse.ArgumentParser(description="Token-efficient translation verifier (EPUB & PDF-chunk aware)")
    parser.add_argument("raw_file", help="Path to source Markdown file")
    parser.add_argument("translated_file", help="Path to translated Markdown file")
    args = parser.parse_args()

    if not os.path.exists(args.raw_file) or not os.path.exists(args.translated_file):
        print("ERROR: Missing raw or translated file.")
        sys.exit(1)

    passed, issues, summary = verify_pair(args.raw_file, args.translated_file)
    if passed:
        print(summary)
    else:
        print("FAIL:")
        for issue in issues:
            print(f"- {issue}")
        sys.exit(1)


if __name__ == "__main__":
    main()
