# Kế hoạch Cài đặt: Trích xuất Bảng Không nhãn (`--include-unlabeled`) cho PNG & JSON

**Mục tiêu:** Bổ sung tùy chọn `--include-unlabeled` cho cả [caption_clip_table_extractor.py](file:///c:/Users/admin/Downloads/EPUB/.agents/skills/extract-book-layout/scripts/caption_clip_table_extractor.py) (cắt ảnh PNG bảng) và [words_cluster_table_extractor.py](file:///c:/Users/admin/Downloads/EPUB/.agents/skills/extract-book-layout/scripts/words_cluster_table_extractor.py) (trích dữ liệu cell JSON + Markdown), đồng thời nối cờ này vào [book_pipeline.py](file:///c:/Users/admin/Downloads/EPUB/.agents/skills/verify-book-output/scripts/book_pipeline.py) (`table-images` và `tables`) để trích xuất đầy đủ các bảng bài tập không có nhãn `Table N` (như tr.198 bài 36, tr.199, tr.205 bài 52 & 53).

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_table_extractor.py`
- Modify: `.agents/skills/extract-book-layout/scripts/words_cluster_table_extractor.py`
- Modify: `.agents/skills/verify-book-output/scripts/book_pipeline.py`
- Create: `tests/test_unlabeled_tables.py`

---

## Phân tích kỹ thuật trên dữ liệu thực tế (mục 2.8 p2, tr.197–207)

Qua kiểm tra trực tiếp bằng `page.find_tables()` trên trang 197–207, phát hiện **4 bảng không nhãn**:
1. **Trang 198** (`[390.0, 463.8, 528.0, 585.4]` — bài 36): 2 cột `t | N(t) (thousands)`, 8 dòng dữ liệu gom bằng `\n`.
2. **Trang 199** (`[43.0, 253.0, 269.0, 290.5]`): bảng ngang 2 dòng × 6 cột (`Temperature (°C)` / `Weight gained (g)`).
3. **Trang 205 — bảng 1** (`[51.5, 192.0, 260.6, 265.6]` — bài 52): bảng 4 cột `t | P(t) | t | P(t)`, cột trái có **4 dòng** (`1950–1980`) nhưng cột phải chỉ có **3 dòng** (`1990–2010`).
4. **Trang 205 — bảng 2** (`[51.5, 387.1, 260.6, 427.7]` — bài 53): bảng ngang 2 dòng × 6 cột (`t` / `B(t)`).

**2 lỗi tiềm ẩn cần xử lý ngay khi cài đặt:**
- **Cột có độ dài `\n` không đều (bài 52 tr.205):** `normalize_find_tables_extract` hiện đòi hỏi `all(len(c) == len(cols[0]))` nên sẽ không bung được bảng 4 dòng / 3 dòng này thành từng hàng riêng. Cần sửa để bung theo `n = max(len(c) for c in cols)` và đệm `""` cho cột thiếu dòng.
- **Lỗi mã hóa dấu ngoặc trong font toán Stewart:** `Nstd`, `Pstd`, `Bstd` (ký tự `s`/`d` thay cho `(`/`)`). Cần mở rộng `cleanup_table_cells` bằng regex chuẩn hóa `([A-Za-z])s([a-z])d` → `\1(\2)`.

---

## Các Task thực hiện

### Task 1: Chuẩn hóa dữ liệu bảng không đều dòng & hỗ trợ `--include-unlabeled` trong `words_cluster_table_extractor.py`
- **Viết test thất bại** trong `tests/test_unlabeled_tables.py`:
  - `test_normalize_uneven_multiline_columns`: Xác nhận bảng bài 52 (`4 dòng` cột trái / `3 dòng` cột phải) bung thành 5 hàng (1 header + 4 dòng dữ liệu, dòng cuối cột 3–4 là `""`) và chuẩn hóa `Pstd` → `P(t)`.
  - `test_extract_unlabeled_tables_2_8_p2`: Xác nhận `extract_words_cluster_tables(..., page_start=196, page_end=207, include_unlabeled=True)` trả về đúng 4 bảng (`tbl_p0198_i001`, `tbl_p0199_i001`, `tbl_p0205_i001`, `tbl_p0205_i002`), không bị dính bảng rác hay đồ thị.
- **Cài đặt:**
  - Cập nhật `normalize_find_tables_extract` bung các cột multiline lệch độ dài bằng `max(len(c))` và đệm `""`.
  - Cập nhật `cleanup_table_cells` sửa `Nstd` → `N(t)`, `Pstd` → `P(t)`, `Bstd` → `B(t)` (tổng quát `\b([A-Za-z])s([a-z])d\b` → `\1(\2)`).
  - Thêm `include_unlabeled: bool = False` vào `extract_tables_from_page` và `extract_words_cluster_tables`: sau khi lấy các bảng có nhãn `Table N`, duyệt các bảng còn lại từ `page.find_tables()` chưa giao với bảng đã lấy (bỏ các khung callout đỏ / bảng < 2×2 ô hợp lệ), đặt mã `tbl_p{pno+1:04d}_i{idx:03d}` và gắn `"method": "A_unlabeled"` + `"bbox"`.
  - Thêm cờ CLI `--include-unlabeled` vào `main()`.

### Task 2: Cắt ảnh PNG bảng không nhãn trong `caption_clip_table_extractor.py` & nối `book_pipeline.py`
- **Viết test thất bại** trong `tests/test_unlabeled_tables.py`:
  - `test_table_images_include_unlabeled_2_8_p2`: Xác nhận `extract_caption_clip_tables(..., page_start=196, page_end=207, include_unlabeled=True)` xuất đủ 4 ảnh PNG (`tbl_p0198_i001.png`, `tbl_p0199_i001.png`, `tbl_p0205_i001.png`, `tbl_p0205_i002.png`) và ghi đầy đủ vào `tables_clip_manifest.json`.
- **Cài đặt:**
  - Thêm `include_unlabeled: bool = False` vào `extract_caption_clip_tables`: sau khi cắt các bảng có nhãn `Table N`, duyệt các bảng còn lại từ `page.find_tables()` chưa giao với bảng đã cắt (lọc bỏ khung callout đỏ và lưới không phải bảng), mở rộng padding gọn (`4 pt`), render PNG + `crop_image_file(..., prefer_bottom_band=False)` + `trim_clipped_body_bands(..., prefer_bottom_band=False)` để sạch chữ ngoài bảng, đặt tên `tbl_p{pno+1:04d}_i{idx:03d}.png`, ghi `"method": "find_tables_unlabeled"` và `"bbox"` vào manifest.
  - Thêm cờ CLI `--include-unlabeled` vào `caption_clip_table_extractor.py` và nối vào cả 2 subcommand `table-images` & `tables` trong `book_pipeline.py`.

### Task 3: Chạy kiểm thử & đối chiếu trực quan trên mục 2.8 (p2)
1. Chạy `python -m unittest discover -s tests -v` (xác nhận toàn bộ test cũ + mới PASS 100%).
2. Chạy `book_pipeline.py table-images ... --page-start 196 --page-end 207 --include-unlabeled` và `book_pipeline.py tables ... --page-start 196 --page-end 207 --include-unlabeled` vào `output/stewart-calculus-metric/images/test_2_8_p2/tables/`.
3. Mở kiểm tra trực quan 4 ảnh PNG bảng và đọc `tables.json` (xác nhận đúng bảng bài 36, tr.199, bài 52 và bài 53).
