# Tài liệu Thiết kế: Tối ưu hóa Tốc độ Bộ Script Trích xuất (Cách 3 — Kết hợp An toàn)

**Ngày:** 02/12/2026  
**Trạng thái:** Đã duyệt phương án (Cách 3 + PNG `compress_level=6`)  
**Phạm vi:** Toàn bộ các script trích xuất và hậu kiểm trong `.agents/skills/extract-book-layout/scripts/` và `.agents/skills/verify-book-output/scripts/`.

---

## 1. Mục tiêu & Ràng buộc

### Mục tiêu
- Tăng tốc toàn bộ quy trình trích xuất PDF (`figures`, `table-images`, `tables`, `embedded-images`, `text`, `callout`, `attach`, `remap`, `audit`, `book_pipeline`) cho cả 2 kịch bản sử dụng:
  1. Chạy từng chương nối tiếp nhiều lệnh trên cùng PDF (`figures` → `table-images` → `tables` → `audit`).
  2. Chạy một lượt cả cuốn sách hàng trăm–nghìn trang.
- **Bảo toàn chất lượng ảnh 100%:** Giữ nguyên `zoom`, vùng cắt `clip_bbox`, `margin`, thuật toán `crop`/`trim`, và dùng PNG `compress_level=6` (lossless hoàn toàn, dung lượng gọn).
- **Bảo toàn 100% chức năng & tương thích ngược:** Giữ nguyên toàn bộ chữ ký hàm public/internal được script khác import, mọi cờ CLI cũ và cấu trúc các tệp `*_manifest.json`.

### Ngoài phạm vi & Anti-Goals
- Không thay đổi logic nhận diện bố cục của PyMuPDF (`use_layout=False` gây nhận nhầm đồ thị thành bảng trên 12/20 trang mẫu nên **không** tắt ONNX).
- Không hạ độ phân giải, không chuyển sang JPEG/lossy, không bỏ qua bước `crop_image_file` / `trim_clipped_body_bands`.

---

## 2. Kiến trúc 3 tầng

### Tầng 1 — Module lõi dùng chung (`extract_perf.py`)
1. **`PageContext` (Cache dữ liệu trang trong bộ nhớ):**
   - Trong 1 lần xử lý trang, các lời gọi `page.get_text("dict")`, `page.get_text("words")`, `page.get_drawings()`, `page.get_image_info(xrefs=True)` và `page.find_tables()` chỉ thực hiện **tối đa 1 lần/trang** thay vì lặp lại 4–6 lần như hiện nay.
   - **Lọc nhanh trang thuần chữ:** Nếu `drawings` không chứa nét kẻ/khung nào đạt kích thước tối thiểu của bảng và trang không có từ khóa chú thích bảng, bỏ qua `find_tables()` an toàn.
2. **`LayoutCache` (Cache đĩa siêu nhẹ, tự vô hiệu hóa):**
   - Lưu tại `.cache/extract_layout/<pdf_hash>_<size>_<mtime_ns>/` (thư mục `.cache/` đã nằm sẵn trong `.gitignore`).
   - Chỉ lưu JSON kết quả `find_tables()` (tọa độ bbox + ma trận cell) và `content_page_limit`. Không lưu ảnh.
   - Có cờ `--no-cache` trên CLI (và `use_cache: bool = True` trên hàm Python) để tắt khi cần.
3. **Đa tiến trình thông minh (`run_page_tasks` / `resolve_workers`):**
   - Dưới **12 trang**: mặc định chạy 1 tiến trình (tránh ~2s độ trễ khởi động worker trên Windows).
   - Từ **12 trang trở lên**: tự động chạy `ProcessPoolExecutor` với tối đa `min(6, max(2, cpu_count // 2))` worker, khóa `OMP_NUM_THREADS=1` / `ORT_INTRA_OP_NUM_THREADS=1` để ONNX không tranh CPU.
   - Kết quả luôn được ghép **theo đúng thứ tự trang tăng dần** để bảo toàn 100% quy tắc chống trùng `fig_id`, `table_id`, `used_xrefs`.
   - Luôn cho phép ghi đè bằng cờ `--workers N`.

### Tầng 2 — Xử lý ảnh In-Memory (`vector_bbox_crop.py`, `clipped_text_repair.py`)
- Tách hàm xử lý trực tiếp trên `PIL.Image.Image` (`crop_pil_image`, `trim_clipped_body_bands_pil`).
- Luồng `_render_clip` (ở `caption_clip_figure_extractor.py`, `caption_clip_table_extractor.py`, `extract_all_embedded_images.py`):
  - `page.get_pixmap(...)` → `Image.frombytes(...)` → `crop_pil_image` → `trim_clipped_body_bands_pil` (chỉ crop lại nếu có cắt dải chữ) → **`img.save(out_path, format="PNG", compress_level=6)` duy nhất 1 lần**.
- Loại bỏ hoàn toàn 3–4 lần ghi/đọc PNG trung gian trên ổ đĩa mà vẫn giữ nguyên từng pixel ảnh.

### Tầng 3 — Tối ưu từng script & điều phối (`book_pipeline.py`, `audit_figures.py`, v.v.)
- **`caption_clip_figure_extractor.py`:** Dùng `PageContext`, chia sẻ `obstacles` & `panel_labels` cho `_extract_unlabeled_vector_clips`, tối ưu `_cluster_rects_2d` bằng sắp xếp theo `x0` + ngắt sớm (`O(n log n)`), hỗ trợ `--workers` & `--no-cache`.
- **`caption_clip_table_extractor.py` & `words_cluster_table_extractor.py`:** Dùng `PageContext` + `LayoutCache` cho `find_tables()`, hỗ trợ `--workers` & `--no-cache`.
- **`extract_all_embedded_images.py`:** In-memory render/crop/trim (`compress_level=6`), tái sử dụng `drawings`/`text_lines` theo trang, hỗ trợ `--workers`.
- **`pdf_text_extractor.py` & `callout_red_box.py`:** Hỗ trợ `--workers` cho PDF nhiều trang.
- **`audit_figures.py`:** Cache `obstacles` theo trang (tránh gọi `find_tables()` lặp lại theo từng hình trên cùng trang), hỗ trợ `--workers` & `--no-cache`.
- **`book_pipeline.py` & `verify_translation.py`:** `prepare` chạy `pdf_text_extractor` và `pdf_figure_extractor` song song; `postprocess` gọi `verify_pair()` in-process thay vì tạo hàng loạt subprocess Python mới.
