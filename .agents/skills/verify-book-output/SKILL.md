---
name: verify-book-output
description: Kiểm tra tiến độ dịch, chạy hậu kiểm (verify_translation, audit_figures), gắn ảnh postprocess và hợp nhất sách hoàn chỉnh. Use after translating chapters/chunks to validate output, audit PDF figures, or merge the final book. Do NOT use for initial PDF/EPUB extraction or translating text.
---

# Hậu kiểm, Kiểm định & Hợp nhất Sách

## 1. Kiểm tra tiến độ
- Xem số chương/chunk đã dịch và còn thiếu:
  `python .agents/skills/verify-book-output/scripts/book_pipeline.py status --book <ten-sach>`

## 2. Hậu kiểm & Kiểm định chất lượng
- Chạy kiểm định toàn bộ file đã dịch (thêm `--pdf` để tự động gắn ảnh, trích bảng và audit hình PDF):
  `python .agents/skills/verify-book-output/scripts/book_pipeline.py postprocess --book <ten-sach> [--pdf <duong-dan-file.pdf>]`
- Nếu có file báo `FAIL`, chỉ đọc và sửa đúng vị trí lỗi trong log.
- Chạy riêng kiểm định hình PDF (khi cần):
  `python .agents/skills/verify-book-output/scripts/book_pipeline.py audit-figures --book <ten-sach> --pdf <duong-dan-file.pdf>`
- Kiểm định lẻ 1 cặp file bằng `verify_translation.py`:
  `python .agents/skills/verify-book-output/scripts/verify_translation.py <raw_file.md> <output_file.md>`

## 3. Hợp nhất sách hoàn chỉnh & Gắn mục lục (tùy chọn)
- Chỉ chạy khi đã dịch 100% chương/chunk (`merge_book.py` sẽ tự khóa nếu còn thiếu):
  `python .agents/skills/verify-book-output/scripts/book_pipeline.py merge --book <ten-sach>`
- Kết quả tạo tại `output/<ten-sach>/<ten-sach>_VI.md`.
- **Hỏi gắn mục lục (`markdown-toc-anchors`):** Sau khi đã dịch, dán ảnh (`postprocess`) và hợp nhất xong, **luôn hỏi người dùng** xem có muốn chạy skill `markdown-toc-anchors` (`.agents/skills/markdown-toc-anchors/SKILL.md`) để gắn liên kết nội bộ và thẻ neo `<a id="..."></a>` theo đúng ngôn ngữ của sách trước khi chuyển EPUB không.
