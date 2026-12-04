# Kế hoạch triển khai: Mở rộng nhận diện chú thích hình có cấu trúc cho PDF (Kurose & sách giáo khoa tổng quát)

**Ngày:** 2026-12-03  
**Mục tiêu:** Khắc phục triệt để lỗi bỏ sót **167/272** chú thích hình khi trích xuất ảnh từ `computer-networking-a-top-down-approach-8th-edition.pdf` (Kurose & Ross, 8th ed.), đồng thời giữ nguyên 100% tương thích ngược với *Stewart Calculus* và các bộ kiểm thử hiện có.

---

## 1. Nguyên nhân gốc đã xác minh trên PDF Kurose

Kết quả khảo sát toàn bộ 775 trang (`content_page_limit = 741`) của `computer-networking-a-top-down-approach-8th-edition.pdf`:

1. **Thực tế cấu trúc chú thích hình trong Kurose (272/272 hình, không khuyết số nào ở cả 8 chương):**
   - Phân bổ theo chương: Chương 1 (`1.1–1.28`: 28), Chương 2 (`2.1–2.29`: 29), Chương 3 (`3.1–3.61`: 61), Chương 4 (`4.1–4.31`: 31), Chương 5 (`5.1–5.22`: 22), Chương 6 (`6.1–6.33`: 33), Chương 7 (`7.1–7.31`: 31), Chương 8 (`8.1–8.37`: 37). Tổng: **272 hình**, **0 trùng lặp**.
   - Định dạng dòng chú thích thật:
     - Span đầu tiên (`Figure X.Y`) dùng font **`FuturaLTPro-Bold`** (cỡ 8–10pt).
     - Theo sau số hình là ký tự phân cách **`♦`** (`ZapfDingbatsStd`) và tiêu đề mô tả bằng `FuturaLTPro-Book`, ví dụ:
       - `Figure 1.2 ♦ A human protocol and a computer network protocol` (61 ký tự)
       - `Figure 1.13 ♦  A simple circuit-switched network consisting of four switches` (76 ký tự)
     - Độ dài tối đa 1 dòng chú thích: **94 ký tự**; biên trái `x0 / page_w <= 0.288`.
   - Định dạng dòng tham chiếu trong thân bài / hộp sidebar (cần loại trừ):
     - Thân bài dùng `TimesLTPro-Roman` (hoặc `TimesLTPro-Bold`), ví dụ: `Figure 1.14 illustrates FDM and TDM...`, `Figure 1.2) or can contain data...`.
     - Hộp sidebar dùng `FuturaLTPro-Book` (không in đậm ở span đầu, không có `♦`), ví dụ trang 431: `Figure 5.17 presents a simplified view of the OpenDaylight (ODL) controller...`.

2. **Điểm nghẽn trong `find_figure_captions_on_page()` (`.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`, dòng 125–138):**
   - Điều kiện cứng `if len(rest) > 48: continue` (dòng 126) và `if not is_myriad: if len(norm) > 48: continue` (dòng 135) được viết riêng theo mẫu `FIGURE n` ngắn dùng font `Myriad` của *Stewart Calculus*.
   - Do đó, mọi chú thích hình trong Kurose có độ dài > 48 ký tự đều bị loại ngay ở bước tìm caption, chỉ còn lại **105/272** hình có tiêu đề rất ngắn.

---

## 2. Phạm vi thay đổi

### Tệp chỉnh sửa chính
- `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
  *(Lưu ý: `remap_chunk_figures.py` và các bước clip bên trong `caption_clip_figure_extractor.py` đều tái sử dụng chung `find_figure_captions_on_page()`, nên sửa tại nguồn sẽ đồng bộ toàn bộ pipeline.)*

### Chi tiết thay đổi

1. **Thêm hàm trợ giúp `_is_structured_figure_caption(spans, norm, m)`:**
   - Kiểm tra xem dòng hiện tại có phải chú thích hình có cấu trúc rõ ràng hay không:
     - Span đầu tiên (chứa `Figure X.Y` / `FIGURE X.Y`) phải dùng font nhấn mạnh/tiêu đề (`Bold`, `Semibold`, `Caption`, `Myriad`), đồng thời **loại trừ** các font serif thân bài như `Times` trừ khi đi kèm dấu phân cách chuyên biệt (`♦`, `▪`, `•`).
     - Phần ngay sau khớp số hình (`norm[m.end():]`) phải là:
       - Kết thúc dòng (chỉ có nhãn `Figure X.Y`), **hoặc**
       - Bắt đầu bằng dấu phân cách chú thích rõ ràng (`♦`, `▪`, `•`, `:`, `.`, `—`, `–`), **và không** bắt đầu bằng ký tự nối câu văn bản (như `)`, `,`, `;`) hay động từ thân bài viết thường sau khoảng trắng đơn thuần.
   - Cho phép dòng chú thích có cấu trúc dài tới **`<= 140` ký tự** (với biên trái `line["bbox"][0] <= page_w * 0.45`), thay vì bị chặn ở ngưỡng `48` ký tự.

2. **Giữ nguyên nhánh fallback cũ cho sách không có cấu trúc trên:**
   - Nếu không thỏa `_is_structured_figure_caption(...)`, giữ nguyên toàn bộ nhánh kiểm tra cũ (`len(rest) <= 48`, `is_myriad`, `is_bold`, `len(norm) <= 28`) để đảm bảo không thay đổi hành vi trên *Stewart Calculus* hay các sách khác.

3. **Cập nhật thứ tự ưu tiên trong `_caption_quality()`:**
   - Bổ sung cờ `is_structured` vào tuple điểm chất lượng (ưu tiên ngay sau/cùng mức font caption chuyên dụng) để trên các trang có cả tham chiếu nội văn lẫn chú thích thật (ví dụ trang 40 với `Figure 1.14`), dòng chú thích thật luôn được chọn.

4. **Kiểm tra hậu quả lên vùng cắt (clip) trên mẫu chú thích nhiều dòng:**
   - Xác minh trên các hình mẫu của Kurose (như `1.2`, `1.6`, `1.13`, `1.14`, `1.24`, `1.28`, `2.1`, `3.1`) rằng việc nhận diện đủ caption không làm vỡ vùng cắt hoặc dính dòng 2 của caption; nếu phát hiện hình bị cắt lệch trên mẫu thực tế sẽ xử lý bổ sung có kiểm chứng bằng test.

---

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN)

1. **Tệp test:** `tests/test_kurose_captions.py` (tách riêng để dễ bảo trì, tự skip nếu không có file PDF Kurose trên máy khác).
   - **Test 1 (Chú thích dài & chống bắt nhầm inline/sidebar prose):**
     - Trang 18 (`Figure 1.2 ♦ ...`), trang 25 (`Figure 1.6 ♦ ...`): phải nhận diện đúng `1_2`, `1_6`.
     - Trang 40 (`Figure 1.14`): có cả câu văn bản `Figure 1.14 illustrates ...` và chú thích thật `Figure 1.14 ♦ ...` → `bbox` trả về phải trùng dòng chú thích `♦` (`y ~ 305.7`), không phải dòng văn bản (`y ~ 365.0`).
     - Trang 431 (`Figure 5.17` trong hộp sidebar `FuturaLTPro-Book`): không được bắt nhầm dòng prose trong sidebar làm chú thích hình.
   - **Test 2 (Độ phủ toàn sách Kurose):**
     - Quét `find_figure_captions_on_page()` trên toàn bộ `content_page_limit` (741 trang): tổng số hình nhận diện được phải đạt **272/272** (đủ số thứ tự liên tục cho cả 8 chương).
   - **Test 3 (Hồi quy toàn bộ test cũ):**
     - Chạy `python -m unittest discover -s tests -v`: toàn bộ 39 test cũ + các test mới phải **PASS 100%**.
2. **Xác minh đầu ra thực tế:**
   - Chạy lại `python .agents/skills/verify-book-output/scripts/book_pipeline.py figures computer-networking-a-top-down-approach-8th-edition.pdf --book computer-networking-top-down-8th`.
   - Kiểm tra số lượng ảnh xuất ra trong `output/computer-networking-top-down-8th/images/figures_manifest.json` và mở xem trực quan vài ảnh mẫu mới trích được (`fig_1_2.png`, `fig_1_6.png`, `fig_1_14.png`, `fig_1_28.png`, `fig_2_1.png`).
