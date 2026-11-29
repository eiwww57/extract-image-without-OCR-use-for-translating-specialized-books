---
name: markdown-toc-anchors
description: >-
  Cập nhật toàn bộ tiêu đề mục lục trong file sách Markdown thành liên kết nội bộ
  và chèn thẻ neo `<a id="..."></a>` dạng ASCII vào các tiêu đề đích, tương thích
  với cả Markdown Preview và chuyển đổi EPUB qua Calibre. Sử dụng khi người dùng
  muốn làm mục lục bấm nhảy trang được hoặc chuẩn bị file `.md` cho Calibre.
---

# Quy trình gắn liên kết Mục lục & thẻ neo EPUB

1. **Đối chiếu Mục lục với thân bài (không in lớn ra terminal):**
   - Dùng script đọc phần Mục lục và quét các tiêu đề/đoạn ngắn trong thân bài, ghi kết quả đối chiếu ra file `.md` tạm (trong thư mục scratch) để kiểm tra, tuyệt đối không `print()` danh sách dài ra `stdout`.
   - Xử lý chính xác các tiêu đề trùng tên (như *Kết luận*, *Giao dịch*, *Tóm tắt*...) theo đúng thứ tự chương.
2. **Chuẩn hóa tiêu đề đích:**
   - Nếu dòng tiêu đề đích trong thân bài đang là văn bản thường (chưa có `#`), thêm `### ` ở đầu dòng.
3. **Tạo ID neo ASCII duy nhất & chèn vào bên trong heading:**
   - Chuyển tên tiêu đề thành slug ASCII không dấu (`đ` -> `d`, bỏ dấu tiếng Việt, giữ `[a-z0-9-]`); nếu trùng thì thêm hậu tố `-2`, `-3`...
   - Chèn `<a id="<slug>"></a>` **ngay bên trong** dòng heading đích (ví dụ: `### <a id="tien-vat-ly-va-tien-ky-thuat-so"></a>Tiền vật lý và Tiền kỹ thuật số`). Không đặt `<a id="..."></a>` tách rời ở dòng trên để tránh bị Calibre cắt nhầm sang trang XHTML trước khi chia chương EPUB.
4. **Gắn liên kết cho toàn bộ Mục lục:**
   - Đổi từng dòng mục lục thành `[Tiêu đề](#<slug>)` (giữ nguyên cấp `#`/`##` nếu dòng mục lục là heading, ví dụ `## [TIỀN TỆ](#<slug>)`).
5. **Kiểm tra lại:**
   - Đọc lại một đoạn Mục lục và một đoạn thân bài để xác nhận cú pháp sạch, mọi `#<slug>` trong mục lục đều khớp đúng một `<a id="<slug>"></a>` trong thân bài.
