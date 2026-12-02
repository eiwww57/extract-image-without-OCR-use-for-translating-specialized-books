# Kế hoạch Cài đặt: Trích xuất Đồ thị Vector Không nhãn (`--include-unlabeled`)

**Mục tiêu:** Bổ sung tùy chọn `--include-unlabeled` cho `caption_clip_figure_extractor.py` và `book_pipeline.py figures` để trích xuất tự động các đồ thị vector trong phần bài tập không có nhãn `FIGURE N` (như `2.8 Exercises`), tận dụng bộ gom cụm 2D sẵn có.

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Modify: `.agents/skills/verify-book-output/scripts/book_pipeline.py`
- Modify: `tests/test_caption_2d_ray_probe.py`

## Các bước thực hiện
1. **Viết test thất bại (`TestUnlabeledVectors` trong `tests/test_caption_2d_ray_probe.py`):**
   - Kiểm tra trang 197 (`2.8 Exercises`) và trang 198 (`Lake Michigan`): phát hiện các cụm đồ thị vector không nhãn (`len >= 10` trên trang 197, `2` cụm trên trang 198), không chứa thanh tiêu đề trang trí, không trùng lặp với hình `FIGURE N` hay ảnh raster nhúng.
   - Kiểm tra `extract_caption_clip_figures(..., include_unlabeled=True)` xuất ra các tệp `vec_pXXXX_iNNN.png` kèm `probe: "unlabeled_vector"` trong `figures_manifest.json`.
2. **Cài đặt `_extract_unlabeled_vector_clips` và `--include-unlabeled` trong `caption_clip_figure_extractor.py`:**
   - Lọc bỏ cụm trùng với `FIGURE N`, cụm trùng với ảnh raster nhúng (`get_image_info`), và thanh ngang trang trí (`height < 20.0` hoặc `width < 32.0`).
   - Mở rộng nhãn trục (`_expand_for_labels`), tách vách chia giữa các đồ thị cạnh nhau (`sibling_arts`), và chặn 4 mép bằng `_clamp_to_obstacles`.
   - Khi `include_unlabeled=True`, xuất `vec_p{pno+1:04d}_i{idx:03d}.png`, ghi `details` với `"probe": "unlabeled_vector"`, và vẽ khung xanh lá trên `--debug-overlay`.
3. **Nối cờ `--include-unlabeled` vào `book_pipeline.py figures`.**
4. **Chạy toàn bộ unit test (`python -m unittest discover -s tests -v`) và chạy thực tế trên `2.8 p2` (trang 197–207) kèm kiểm tra ảnh trực quan.**
