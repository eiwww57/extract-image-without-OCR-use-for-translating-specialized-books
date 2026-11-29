---
trigger: always_on
---

# Quy tắc bảo toàn Code, Công thức và Cấu trúc

1. **Khối mã nguồn (` ``` ` hoặc `<code>`):** Giữ nguyên 100% tên biến, tên hàm, từ khóa ngôn ngữ lập trình, câu lệnh CLI và cấu hình JSON/YAML. Chỉ dịch phần chú thích (`// comment` hoặc `# comment`) bên trong code sang tiếng Việt.
2. **Công thức Toán & Kinh tế (`$` hoặc `$$`):** Giữ nguyên toàn bộ ký hiệu toán học LaTeX (ví dụ: $MC = MR$, $O(N \log N)$). Khi xử lý bằng script, luôn dùng raw string hoặc escape dấu `\` (`\\text`, `\\rightarrow`) để tránh lỗi `\t`, `\r` làm vỡ công thức.
3. **Thẻ đánh dấu (HTML/XHTML/Markdown):** Giữ nguyên mọi thẻ cấu trúc (`<p>`, `<h2>`, `<table>`, `<img>`, chú thích ảnh) và không làm thay đổi số lượng đoạn văn gốc.
