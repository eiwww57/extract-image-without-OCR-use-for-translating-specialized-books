[huong_dan_dich_sach_cho_nguoi_clone.md](https://github.com/user-attachments/files/35866611/huong_dan_dich_sach_cho_nguoi_clone.md)
# translating-specialized-books-to-VI
dịch sách chuyên nghành dành cho tiếng việt 
# Hướng dẫn Dịch sách Chuyên ngành bằng cách Nhắn tin với AI (Không cần gõ Command Line)

Repo này đã được cấu hình sẵn toàn bộ **quy tắc (`AGENTS.md`, `.agents/rules/`)** và **kỹ năng tự động (`.agents/skills/`)**. Khi người khác `git clone` repo về và mở bằng AI Agent (như **Antigravity**, **Cursor**, **Claude Code**...), họ chỉ cần **nhắn tin tiếng Việt bình thường** — AI sẽ tự biết gọi đúng công cụ, đúng từ điển và đúng quy trình.

---

## 1. Chuẩn bị nhanh (Chỉ làm 1 lần sau khi clone)

1. Mở thư mục repo vừa clone bằng công cụ AI của bạn.
2. Đặt tệp sách cần dịch (`.pdf` hoặc `.epub`) vào thẳng thư mục gốc của repo (nếu muốn dịch cuốn mới), hoặc dùng luôn các cuốn đã bóc sẵn trong thư mục `raw/`.
3. Nhắn câu đầu tiên để AI tự kiểm tra thư viện Python trên máy:
   > *"Kiểm tra giúp tôi môi trường Python và cài các thư viện cần thiết để chạy pipeline bóc tách sách trong repo này nhé."*

---

## 2. Quy trình 4 bước — Chỉ cần copy mẫu tin nhắn

```mermaid
flowchart LR
    B1["1. Nhắn bóc tách sách<br/>(nếu là sách mới)"] --> B2["2. Nhắn kiểm tra tiến độ"]
    B2 --> B3["3. Nhắn dịch từng phần<br/>hoặc dịch hàng loạt"]
    B3 --> B4["4. Nhắn hậu kiểm,<br/>gắn ảnh & ghép thành sách"]
```

### Bước 1: Bóc tách sách mới (Bỏ qua nếu sách đã có sẵn trong `raw/`)
Khi bạn vừa bỏ một file `.pdf` hoặc `.epub` mới vào thư mục gốc, chỉ cần gắn thẻ `@tên-file` (hoặc gõ tên file) và nhắn:

- **Mẫu tin nhắn chuẩn:**
  > *"Hãy bóc tách văn bản, chia chunk và trích xuất toàn bộ hình ảnh (kèm bảng biểu nếu có) cho cuốn `@ten-file.pdf`, đặt tên thư mục sách là `ten-sach`."*
- **Nếu muốn chọn cách tách mục lục hoặc cách xếp ảnh (tùy chọn):**
  > *"Tách cuốn `@ten-file.pdf` theo mục lục cấp 2, ảnh để phẳng (hoặc chia theo từng bài học) giúp tôi nhé."*

*(AI sẽ tự động xử lý các sách dạng LaTeX, O'Reilly, giáo trình Toán nhiều hình vẽ, hoặc sách Educative/Word không có chữ `Figure` — không cần GPU, chỉ dùng CPU nên rất nhanh).*

---

### Bước 2: Xem sách đã dịch đến đâu
Bất cứ lúc nào muốn biết cuốn sách còn bao nhiêu phần chưa dịch, bạn chỉ cần nhắn:
> *"Kiểm tra giúp tôi tiến độ dịch của cuốn `ten-sach` xem còn những phần nào chưa dịch."*

AI sẽ trả về danh sách các phần (chunk) đang chờ dịch tiếp theo.

---

### Bước 3: Nhắn để AI dịch sách
Bạn có thể chọn **dịch từng phần** (để dễ đọc kiểm tra từng khúc) hoặc **nhờ AI dịch liên tục nhiều phần**.

- **Dịch 1 phần tiếp theo (Khuyên dùng khi muốn kiểm soát kỹ):**
  > *"Dịch giúp tôi phần tiếp theo của cuốn `ten-sach` theo đúng từ điển chuyên ngành trong `glossaries/` và lưu vào `output/`."*
- **Dịch một chương hoặc một bài cụ thể:**
  > *"Dịch giúp tôi toàn bộ bài `01_Designing_a_URL_Shortening_service_like_TinyURL` của cuốn `grokking-system-design`."*
- **Dịch hàng loạt nhiều phần cùng lúc:**
  > *"Dịch giúp tôi 5 phần tiếp theo của cuốn `ten-sach` (chạy song song cho nhanh nhé)."*
- **Bổ sung / góp ý thuật ngữ khi thấy AI dịch chưa ưng:**
  > *"Trong cuốn này, từ `sharding` bạn dịch là `phân mảnh dữ liệu` xuyên suốt và cập nhật vào từ điển giúp tôi nhé."*

> [!NOTE]
> Bạn **không cần nhắc lại** việc giữ nguyên code, giữ nguyên công thức toán `$...$` hay không được tóm tắt — AI đã tự đọc các quy tắc này trong `AGENTS.md` và `.agents/rules/`.

---

### Bước 4: Gắn ảnh, kiểm tra lỗi & Ghép thành cuốn sách hoàn chỉnh

- **Khi dịch xong một vài chương (muốn gắn ảnh vào bản dịch và kiểm tra xem có bị mất chữ/vỡ công thức không):**
  > *"Chạy hậu kiểm, tự động gắn hình ảnh vào bản dịch và kiểm tra lỗi cho cuốn `ten-sach` (nguồn PDF là `@ten-file.pdf`)."*
- **Khi đã dịch xong 100% cả cuốn (muốn ghép thành 1 file duy nhất):**
  > *"Kiểm tra lại toàn bộ cuốn `ten-sach` xem đủ 100% chưa rồi ghép thành một file hoàn chỉnh giúp tôi."*
  *(Kết quả sẽ nằm ở `output/ten-sach/ten-sach_VI.md`).*
- **Nếu muốn xuất sang EPUB đọc trên Kindle/iPad (tạo mục lục bấm nhảy trang):**
  > *"Tạo thẻ neo mục lục bấm nhảy trang được cho file `output/ten-sach/ten-sach_VI.md` để tôi chuyển sang EPUB bằng Calibre nhé."*

---

## 3. Một số tình huống hay gặp & Cách nhắn xử lý

| Tình huống | Bạn chỉ cần nhắn cho AI |
| :--- | :--- |
| Ảnh cắt ra bị dính chữ hoặc lẹm viền | *"Kiểm tra ảnh ở trang X (hoặc hình `fig_X_Y`) của cuốn `ten-sach` bị dính chữ/mất nét, bạn sửa lại phần cắt ảnh giúp tôi."* |
| Văn bản bóc từ PDF bị dính số trang hoặc lỗi ký tự lạ | *"Trang X trong file `raw/ten-sach/...` bị dính số trang/ký tự lạ, bạn kiểm tra và làm sạch lại giúp tôi."* |
| Cuộc chat quá dài, AI bắt đầu chậm hoặc hay quên | Gõ lệnh `/compact` (hoặc mở cuộc hội thoại mới rồi nhắn *"Kiểm tra tiến độ cuốn `ten-sach` và dịch tiếp phần còn lại"*). |
| Muốn AI làm cẩn thận, không bỏ sót khi chạy lâu | Dùng `/goal` kèm yêu cầu dịch hoặc sửa lỗi toàn bộ cuốn sách. |
