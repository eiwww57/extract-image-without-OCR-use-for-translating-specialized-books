# Kế hoạch triển khai: Chuyển hình hộp thuần văn bản (`text_only_framed_figures`) sang khối Blockquote Markdown (`>`) để AI dịch trực tiếp

**Ngày:** 2026-12-03  
**Mục tiêu:** Tự động nhận diện các "hình" bản chất là hộp đóng khung chứa toàn văn bản thân bài (như `Figure 3.24` và `Figure 3.25` trên trang 233 *Kurose*), bỏ qua việc cắt ảnh PNG lỗi ở bộ trích xuất hình, đồng thời tách sạch nội dung hộp thành khối **Blockquote Markdown (`>`)** ngay trong `raw/*.md` và lưu siêu dữ liệu vào `figures_manifest.json["text_figures"]` để các AI dịch dễ dàng dịch sang tiếng Việt (hoặc ngôn ngữ khác).

---

## 1. Hiện trạng & Vấn đề cần giải quyết

1. **Trong `raw/computer-networking-top-down-8th/24_34_Principles_of_Reliable_Data_Transfer.md` (dòng 463–469):**
   - `pdf_text_extractor.py` gom text theo thứ tự PDF block thô (block thân bài ở cuối trang `y=543..603` đứng trước hộp `Figure 3.24` ở đầu trang `y=92..272`), nên không tạo ngắt đoạn → câu văn `...propagating from` bị **dính liền đuôi** với `1. Data received from above.`.
   - Cả 2 hộp `Figure 3.24` và `Figure 3.25` bị gom thành đoạn chữ phẳng, không có dấu phân biệt hộp/mục rõ ràng.
2. **Trong `output/computer-networking-top-down-8th/images/`:**
   - `caption_clip_figure_extractor.py` vẫn xuất 2 ảnh cắt méo (`fig_3_24.png` `99x514`, `fig_3_25.png` `99x1068`) và ghi chúng vào `figures_manifest.json["figures"]`, khiến các bước gắn ảnh (`attach_figures_to_chunks.py`) có thể chèn nhầm ảnh lỗi vào bản dịch.
3. **Kết quả quét toàn bộ 775 trang *Kurose*:**
   - Bộ lọc khung viền không tô màu nằm ngay trên `Figure` caption chứa `>= 2` dòng `prose` và `0` đồ họa/ảnh bên trong bắt chính xác **2/2 hình** (`3_24`, `3_25`), **0 bắt nhầm** trên toàn sách.

---

## 2. Thiết kế & Phạm vi thay đổi

### Phần A — Nhận diện & định dạng dùng chung trong `caption_clip_figure_extractor.py`
**Tệp:** `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`

1. **Thêm hàm `detect_text_only_framed_figures(page: pymupdf.Page) -> dict[str, dict]`:**
   - Quét nhanh `ctx.drawings`: chỉ xét khung viền không tô (`not fill`, `is_rect_like`, `width >= 120`, `height >= 40`). Nếu trang không có khung ứng viên → trả về `{}` ngay lập tức (không tốn thời gian).
   - Với mỗi `fid, fc` trong `find_figure_captions_on_page(page)`:
     - Kiểm tra khung `rr` nằm gọn ngay trên `fc` (`rr.y1 <= fc.y0 + 4.0`, `0.0 <= fc.y0 - rr.y1 <= 28.0`, giao ngang `>= 0.50 * min(rr.width, fc.width)`).
     - Xác minh `_is_tinted_prose_box(rr, obs["prose"])` là `True` (chứa văn bản thân bài thực sự).
     - Xác minh **không có ảnh nhúng** giao với `rr` và **không có nét vẽ/hộp đồ họa nội bộ** (`w >= 8` hoặc `h >= 8`) bên trong `rr` (trừ chính khung viền ngoài và nền trắng thuần cùng kích thước `rr`).
   - Khi khớp, gọi `_format_text_figure_blockquote(page, fid, rr, fc)` để bóc toàn bộ dòng văn bản bên trong `rr` (sắp xếp theo `y0`, nối từ bị gạch nối `-` cuối dòng, tự tách riêng từng mục đánh số `1. `, `2. `, `3. ` và giữ in đậm phần tiêu đề ngắn đầu mục nếu span đầu của mục đó có kiểu chữ đậm/nghiêng hoặc dừng ở dấu `.` đầu tiên `<= 60` ký tự) và trả về khối **Cách 2 (Blockquote `>`)**:
     ```markdown
     <!-- text-figure: 3_24 -->
     > **Figure 3.24 ♦ SR sender events and actions**
     >
     > 1. **Data received from above.** When data is received from above, ...
     > 2. **Timeout.** Timers are again used to protect against lost packets. ...
     > 3. **ACK received.** If an ACK is received, ...
     ```
2. **Tích hợp vào `extract_caption_clip_figures()` và `_process_figure_page_batch()`:**
   - Gọi `text_only_figs = detect_text_only_framed_figures(page)` trên các trang có caption.
   - Với `fid in text_only_figs`:
     - **Bỏ qua cắt ảnh PNG** (nếu `force=True` và tệp `fig_{fid}.png` cũ đang tồn tại trên đĩa thì xóa tệp đó cùng sidecar `.clip_issues.json` nếu có).
     - **Không đưa vào `extracted` (`figures`)**, mà ghi nhận vào `text_figures_out[key]` để `write_manifest()` xuất thêm trường `"text_figures"` trong `figures_manifest.json` (chỉ thêm trường này khi có ít nhất 1 `text_only_figure`, bảo đảm tương thích ngược 100% với các test manifest cũ).

### Phần B — Tách hộp thuần chữ sang Blockquote trong `pdf_text_extractor.py`
**Tệp:** `.agents/skills/extract-book-layout/scripts/pdf_text_extractor.py`

1. **Tích hợp vào `extract_page_raw_text(page)`:**
   - Kiểm tra nhanh xem trang có khung viền lớn `not fill, w >= 120, h >= 40` hay không; chỉ khi có mới gọi `detect_text_only_framed_figures(page)` (giữ nguyên 100% tốc độ trên các trang thường).
   - Khi trang có `text_only_figs`:
     - Loại bỏ toàn bộ các dòng nằm bên trong `frame_bbox` và chính dòng `caption_bbox` của các hộp đó khỏi `raw_items` thân bài (giải quyết dứt điểm lỗi dính đuôi `...propagating from 1. Data received from above...`).
     - Render phần thân bài còn lại bằng `clean_page_text()` như bình thường, rồi chèn các khối Blockquote (`<!-- text-figure: ... -->` + `> ...`) theo đúng thứ tự tọa độ `y0` (nhóm hộp đầu trang xếp tách bạch thành khối riêng biệt ngăn cách bởi dòng trống, không bao giờ ghép dính vào câu thân bài).
   - Cập nhật `clean_page_text()` đảm bảo các dòng bắt đầu bằng `>` hoặc `<!-- text-figure:` luôn được giữ nguyên cấu trúc khối (nếu gọi trực tiếp).

---

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN → Verify)

1. **Bổ sung unit tests vào `tests/test_kurose_captions.py`:**
   - `test_detect_text_only_framed_figures_p233_and_skip_png`:
     - Kiểm tra `detect_text_only_framed_figures(doc[232])` trả về đúng 2 key `{"3_24", "3_25"}`, mỗi khối `markdown` chứa `<!-- text-figure: 3_24 -->`, dòng `> **Figure 3.24`, và đủ 3 mục `> 1.`, `> 2.`, `> 3.`.
     - Kiểm tra trên trang sơ đồ có khung như `fig_7_20` (p580) và `fig_2_27` (p166): `detect_text_only_framed_figures()` trả về `{}` (không bắt nhầm sơ đồ).
     - Chạy `extract_caption_clip_figures(..., page_start=232, page_end=233)` vào thư mục tạm: xác nhận **không tạo** `fig_3_24.png` / `fig_3_25.png`, `extracted` không chứa `"3_24"` / `"3_25"`, và `text_figures_out` chứa đủ `"3_24"` và `"3_25"`.
   - `test_pdf_text_extractor_emits_clean_blockquote_on_p233`:
     - Gọi `extract_page_raw_text(doc[232])` từ `pdf_text_extractor.py`: xác nhận đầu ra chứa `<!-- text-figure: 3_24 -->`, `<!-- text-figure: 3_25 -->`, các mục `> 1.`, `> 2.`, `> 3.`, và đoạn văn thân bài `...propagating from` **không còn dính** với `1. Data received from above.`.
2. **Hồi quy toàn bộ:**
   - Chạy `python -m unittest discover -s tests -v`: toàn bộ **53/53 tests** (gồm cả `test_pdf_text_extractor_workers_equivalence` và 39 tests *Stewart*) phải PASS 100%.
3. **Xác minh thực tế trên sách *Kurose*:**
   - Chạy lại `book_pipeline.py figures` → kiểm tra `figures_manifest.json` có **270 ảnh PNG** sạch trong `"figures"`, **2 mục** (`3_24`, `3_25`) trong `"text_figures"`, và 2 file ảnh méo `fig_3_24.png` / `fig_3_25.png` đã được dọn sạch khỏi thư mục `images/`.
   - Chạy lại `pdf_text_extractor.py` cho `raw/computer-networking-top-down-8th/` (hoặc kiểm tra trực tiếp `24_34_Principles_of_Reliable_Data_Transfer.md`) để xác nhận 2 hộp hiển thị đẹp đúng chuẩn Blockquote `>`.
