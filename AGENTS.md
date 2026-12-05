# Quy tắc cốt lõi dự án dịch sách Kinh tế & Kỹ thuật

Đây là bộ quy tắc chung luôn được áp dụng cho mọi tác vụ dịch thuật và biên tập sách trong workspace `EPUB`.

- **Văn phong:** Chuyên nghiệp, khách quan, logic chặt chẽ và tự nhiên như sách chuyên khảo xuất bản tại Việt Nam. Tránh dịch sát từng từ (word-by-word) làm câu bị tối nghĩa. Giữ nguyên sắc thái tác giả (hóm hỉnh, ví von đời thường hoặc giọng điệu học thuật) và nhất quán đại từ xưng hô (thường là *tôi* cho tác giả và *bạn* cho người đọc).
- **Nguyên tắc xử lý thuật ngữ:**
  - Trước khi dịch bất kỳ chương nào, **luôn đối chiếu** các tệp từ điển trong `glossaries/` (`economics-blockchain.md`, `system-network.md`).
  - Lần đầu thuật ngữ xuất hiện trong chương: Dịch sang tiếng Việt kèm thuật ngữ gốc trong ngoặc đơn — ví dụ: *chi phí biên (marginal cost)* hoặc *cân bằng tải (load balancer)*.
  - Từ lần thứ hai trở đi: Dùng nhất quán cụm từ tiếng Việt đã chốt trong tệp từ điển tương ứng thuộc thư mục `glossaries/` (hoặc giữ nguyên tiếng Anh nếu đã quy ước trong glossary).
- **Tính toàn vẹn:** Dịch đầy đủ 100% nội dung gốc (không tóm tắt, không lược bỏ), giữ nguyên cấu trúc đề mục, danh sách, bảng biểu, hình ảnh, chú thích cuối trang (footnotes), trích dẫn và các hộp thông tin (callouts).
- **Đọc hết scripts trước khi thao tác:** Trước khi thực hiện bất kỳ tác vụ xử lý, trích xuất, chỉnh sửa hay viết script mới nào, **luôn liệt kê và đọc toàn bộ các file script hiện có** trong thư mục liên quan (ví dụ `.agents/skills/translate-nonfiction/scripts/` và các thư mục `scripts/` khác nếu có) để nắm đầy đủ chức năng sẵn có, tránh bỏ sót hoặc tự viết lại công cụ đã tồn tại.

## 4. Quy Trình Thư Mục
- **Đầu vào (`raw/`):** Chứa các file chương gốc (`.md`, `.xhtml`, `.txt`). Không chỉnh sửa trực tiếp file gốc trong `raw/` trừ khi cần tách/chuẩn hóa định dạng đầu vào.
- **Đầu ra (`output/`):** Lưu các chương đã dịch hoàn chỉnh và file tổng hợp.
- **Kỹ năng chuyên biệt:** Khi dịch chương mới hoặc trích xuất thuật ngữ, kích hoạt skill `translate-nonfiction` tại `.agents/skills/translate-nonfiction/SKILL.md`.
- **Bàn giao sau khi dịch:** Khi dịch hoàn tất một phần/chương, luôn gửi liên kết các tệp `.md` đầu ra lên cho người dùng và hỏi xem có muốn tiếp tục dịch phần tiếp theo không. Khi đã dịch và dán ảnh xong toàn bộ sách, hỏi người dùng có muốn chạy skill `markdown-toc-anchors` (tùy theo ngôn ngữ của sách) để gắn liên kết mục lục và thẻ neo chuẩn EPUB không.
