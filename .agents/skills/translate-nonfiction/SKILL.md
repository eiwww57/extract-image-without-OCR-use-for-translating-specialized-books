---
name: translate-nonfiction
description: Dịch chương hoặc chunk sách Kinh tế/Kỹ thuật sang tiếng Việt, lọc thuật ngữ theo lĩnh vực và chuẩn hóa công thức toán. Use when translating raw/*.md into output/*.md. Do NOT use for PDF/EPUB extraction, image/table cropping (use extract-book-layout), or final QA/merging (use verify-book-output).
---

# Dịch thuật Sách Chuyên khảo Tối ưu Token

## 1. Lọc thuật ngữ trước khi dịch
- Chỉ đọc từ điển đúng lĩnh vực qua `glossary_matcher.py` để tránh nạp toàn bộ `glossaries/`:
  `python .agents/skills/translate-nonfiction/scripts/glossary_matcher.py raw/<ten-sach>/<chuong>.md --domain <ten-linh-vuc>`
  *(hoặc `book_pipeline.py glossary <raw_file> --domain <ten-linh-vuc>`)*.
- Dùng bảng thuật ngữ rút gọn này làm ngữ cảnh cho Agent chính hoặc subagent (`Model="flash"`, tối đa 2 subagent song song).

## 2. Quy tắc dịch & Lưu kết quả
- Dịch 100% nội dung, không tóm tắt hoặc lược bỏ.
- Lần đầu thuật ngữ xuất hiện trong chương: `Tiếng Việt (English term)`. Từ lần thứ hai: dùng nhất quán thuật ngữ tiếng Việt trong glossary.
- Giữ nguyên cấu trúc đoạn văn, tiêu đề, bảng, khối code (` ``` ` — chỉ dịch comment), liên kết ảnh (`![...]`) và chú thích hình (`*Hình X-Y. ...*`).
- Lưu bản dịch vào `output/<ten-sach>/<chuong>.md` (hoặc `output/<ten-sach>/chunks/<chunk>.md`).

## 3. Chuẩn hóa công thức toán (khi cần)
- Chạy `convert_inline_math_delimiters.py` trong `.agents/skills/translate-nonfiction/scripts/` nếu cần chuyển đổi dấu phân cách công thức inline.

## 4. Thuật ngữ mới
- Liệt kê ngắn gọn các thuật ngữ chuyên ngành mới chưa có trong `glossaries/` ở cuối phản hồi.
