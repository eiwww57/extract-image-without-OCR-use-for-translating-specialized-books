---
name: translate-nonfiction
description: Quy trình dịch sách Kinh tế hoặc Kỹ thuật từ EPUB/Markdown/PDF sang tiếng Việt, tự động hóa trích xuất, lọc thuật ngữ tiết kiệm token, kiểm định và hợp nhất sách.
---

# Quy trình dịch sách tự động tối ưu Token

1. **Chuẩn bị đầu vào (`raw/` cho văn bản, `output/` cho hình ảnh):**
   - Chạy lệnh theo đúng định dạng tệp nguồn (**chỉ chọn 1 trong 2 nhánh** `.pdf` hoặc `.epub`, không chạy cả hai):
     - **Nếu nguồn là `.pdf`:** `book_pipeline.py prepare <file.pdf> --book <ten-sach>` (chỉ chạy bộ trích xuất PDF).
     - **Nếu nguồn là `.epub`:** `book_pipeline.py prepare <file.epub> --book <ten-sach>` (chỉ chạy bộ trích xuất EPUB).
   - Lệnh đầy đủ:
     `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py prepare <duong-dan-file> --book <ten-sach>`
   - Kiểm tra tiến độ chương đã dịch / chưa dịch:
     `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py status --book <ten-sach>`

2. **Lọc thuật ngữ theo đúng lĩnh vực & Dịch thuật:**
   - Trước khi dịch mỗi chương, truyền `--domain` để chỉ đọc đúng từ điển của lĩnh vực đó (ví dụ `AI_Coding`, `system-network`, `economics-blockchain`) và lọc ra các thuật ngữ có trong chương:
     `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py glossary raw/<ten-sach>/<chuong>.md --domain <ten-linh-vuc>`
   - Nạp bảng thuật ngữ rút gọn này vào ngữ cảnh (cho Agent chính hoặc các `subagent` với `Model="flash"` khi có nhiều chương cần dịch song song).
   - Dịch 100% nội dung, giữ nguyên cấu trúc đoạn văn, khối code (` ``` `), chú thích hình (`*Hình X-Y. ...*`) và liên kết ảnh (`![...]`), lưu kết quả vào `output/<ten-sach>/<chuong>.md`.

3. **Kiểm định & Gắn ảnh tự động:**
   - Chạy kiểm định tất cả các chương đã dịch (và tự động gắn ảnh nếu nguồn là PDF):
     `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py postprocess --book <ten-sach> [--pdf <duong-dan-file.pdf>]`
   - Nếu có file báo `FAIL`, chỉ sửa đúng vị trí lỗi được liệt kê trong log.

4. **Hợp nhất sách hoàn chỉnh (chỉ khi đã dịch 100%):**
   - Chạy lệnh:
     `python .agents/skills/translate-nonfiction/scripts/book_pipeline.py merge --book <ten-sach>`
   - `merge_book.py` sẽ tự động khóa nếu còn chương chưa dịch, và chỉ tạo tệp tổng hợp `output/<ten-sach>/<ten-sach>_VI.md` khi toàn bộ các chương đã hoàn tất.

5. **Cập nhật thuật ngữ mới:**
   - Liệt kê ngắn gọn các thuật ngữ chuyên ngành mới chưa có trong `glossaries/` ở cuối phản hồi để cân nhắc bổ sung.
