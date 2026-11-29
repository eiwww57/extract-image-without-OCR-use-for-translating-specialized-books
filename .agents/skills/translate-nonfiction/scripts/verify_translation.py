import argparse
import os
import re
import sys


def get_blocks(text: str):
    return [b.strip() for b in re.split(r"\n{2,}", text.strip()) if b.strip()]


def count_code_blocks(text: str):
    return len(re.findall(r"```", text)) // 2


def get_images(text: str):
    return re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)


def find_untranslated_blocks(raw_blocks, trans_blocks):
    raw_set = {b for b in raw_blocks if len(b) > 80 and not b.startswith("```") and not b.startswith("![")}
    untranslated = []
    for idx, tb in enumerate(trans_blocks, 1):
        if tb in raw_set:
            preview = tb[:60].replace("\n", " ") + "..."
            untranslated.append(f"Block {idx}: {preview}")
    return untranslated


def main():
    parser = argparse.ArgumentParser(description="Token-efficient translation verifier")
    parser.add_argument("raw_file", help="Path to source Markdown file")
    parser.add_argument("translated_file", help="Path to translated Markdown file")
    args = parser.parse_args()

    if not os.path.exists(args.raw_file) or not os.path.exists(args.translated_file):
        print("ERROR: Missing raw or translated file.")
        sys.exit(1)

    with open(args.raw_file, "r", encoding="utf-8") as f:
        raw_text = f.read()
    with open(args.translated_file, "r", encoding="utf-8") as f:
        trans_text = f.read()

    raw_blocks = get_blocks(raw_text)
    trans_blocks = get_blocks(trans_text)

    issues = []

    # 1. Kiểm tra chênh lệch số đoạn văn (> 10%)
    diff = abs(len(raw_blocks) - len(trans_blocks))
    if diff > max(2, int(len(raw_blocks) * 0.1)):
        issues.append(f"Paragraph mismatch: raw={len(raw_blocks)}, translated={len(trans_blocks)}")

    # 2. Kiểm tra số lượng khối code (```)
    raw_code = count_code_blocks(raw_text)
    trans_code = count_code_blocks(trans_text)
    if raw_code != trans_code:
        issues.append(f"Code block mismatch: raw={raw_code}, translated={trans_code}")

    # 3. Kiểm tra đường dẫn hình ảnh
    raw_imgs = get_images(raw_text)
    trans_imgs = get_images(trans_text)
    if raw_imgs != trans_imgs:
        issues.append(f"Image mismatch: raw={len(raw_imgs)}, translated={len(trans_imgs)}")

    # 4. Kiểm tra các đoạn văn tiếng Anh dài còn sót nguyên bản
    untranslated = find_untranslated_blocks(raw_blocks, trans_blocks)
    if untranslated:
        issues.append(f"Untranslated blocks ({len(untranslated)}): " + "; ".join(untranslated[:3]))

    if not issues:
        print(f"PASS: {len(trans_blocks)}/{len(raw_blocks)} blocks | {trans_code} code | {len(trans_imgs)} imgs")
    else:
        print("FAIL:")
        for issue in issues:
            print(f"- {issue}")
        sys.exit(1)


if __name__ == "__main__":
    main()
