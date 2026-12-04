# Kế hoạch Tích hợp Tự động Hậu kiểm Cắt Chữ Dính (`clipped_text_repair`)

**Mục tiêu:** Tự động chạy `trim_clipped_body_bands` bên trong quá trình render của `caption_clip_figure_extractor.py` (`_render_clip`) và `extract_all_embedded_images.py`, giúp người dùng clone repo chỉ cần chạy 1 lệnh trích xuất là ảnh đã sạch viền chữ dính.

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/clipped_text_repair.py`
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Modify: `.agents/skills/extract-book-layout/scripts/extract_all_embedded_images.py`
- Modify: `tests/test_caption_2d_ray_probe.py`

## Các bước thực hiện
1. **Thêm tham số `prefer_bottom_band: bool = True` vào `trim_clipped_body_bands` trong `clipped_text_repair.py`** và truyền xuống `crop_image_file(..., prefer_bottom_band=prefer_bottom_band)` (mặc định giữ nguyên `True` cho CLI, nhưng cho phép caller như `_render_clip` truyền `False` để không làm rớt hàng trên của hình multi-panel).
2. **Viết test kiểm chứng (`TestAutoClippedTextRepair` trong `tests/test_caption_2d_ray_probe.py`):**
   - Kiểm tra chạy `extract_caption_clip_figures` trên trang 198 (`--include-unlabeled`, không chạy tay `clipped_text_repair.py` bên ngoài): ảnh `vec_p0198_i001.png` tự động sạch chữ `"on gas?"` ở mép trên (chiều cao gọn, không có dải chữ rời ở top).
   - Kiểm tra chạy `extract_all_embedded_images` trên trang 287: ảnh `embed_p0287_i001_x2958.png` tự động sạch chữ ở mép.
3. **Tích hợp vào `_render_clip` (`caption_clip_figure_extractor.py`) và nhánh `mode == "render"` (`extract_all_embedded_images.py`):**
   - Gọi `crop_image_file(out_path, margin=..., prefer_bottom_band=False)` rồi gọi `trim_clipped_body_bands(out_path, margin=..., prefer_bottom_band=False)` (bọc `try...except` an toàn).
4. **Chạy toàn bộ unit test (`python -m unittest discover -s tests -v`) để xác nhận PASS 100%.**
