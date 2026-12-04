# Kế hoạch triển khai: Xử lý 2 hình trang 233 (`3_24`, `3_25`) và 3 nhóm lỗi mép trên/dưới (`fig_3_33`, `fig_6_10`, `fig_7_9`, `fig_8_22`, `fig_8_30`)

**Ngày:** 2026-12-03  
**Mục tiêu:** Đưa tỷ lệ hình *Kurose* qua hệ 2D ray-probe lên **272/272 (100%, 0 fallback)** và khắc phục triệt để 3 lỗi cắt mép trên/dưới đã quan sát trực quan, đồng thời giữ nguyên 100% toàn bộ 48 unit tests hiện có.

---

## 1. Root Cause đã xác minh bằng đo đạc trực tiếp trên PDF

| # | Hình bị ảnh hưởng | Nguyên nhân gốc xác minh chính xác | Vị trí mã nguồn |
|---|---|---|---|
| **1** | **`3_24`**, **`3_25`** (trang 233) | Cả hai đều là **hình dạng hộp đóng khung viền đen (`fill=None, ops=['re']`)** chứa danh sách các bước giao thức (`TimesLTPro`) nằm gọn **ngay phía trên** nhãn `Figure 3.24` (`rr.y1=277.1 <= cap.y0=284.8`) và `Figure 3.25` (`rr.y1=498.7 <= cap.y0=506.5`). Ở vòng sửa trước cho `fig_7_20` (khung sidebar trang 580 **bao trùm luôn cả caption**), nhánh `else:` trong `_is_non_diagram_box_or_bar()` đã lọc *mọi* khung viền chứa `prose` mà không kiểm tra xem khung đó có nằm gọn ngay trên một `Figure` caption hay không → xóa mất cả 2 hộp `3_24`, `3_25`. | `_is_non_diagram_box_or_bar()` & `_collect_artwork_primitives()` (`caption_clip_figure_extractor.py`) |
| **2** | **`fig_3_33`** (p250), **`fig_8_22`** (p654) | Đo `clip_2d` cho thấy **`clip_2d` ĐÃ ÔM TRỌN 100% dòng đầu tiên** (`/* Assume sender...` tại `y=265.2` nằm trong `clip.y0=251.2`; `-----BEGIN PGP SIGNED MESSAGE-----` tại `y=471.0` nằm trong `clip.y0=459.6`). Dòng đầu bị mất ở bước hậu xử lý ảnh: `_render_clip()` luôn gọi `render_and_polish_png(..., run_trim_repair=True)`, nên `trim_clipped_body_bands_pil()` tưởng nhầm dòng code đầu tiên (cách dòng tiếp theo một khoảng trống dòng) là dải chữ thân bài dính lạc trên đồ thị vector và tự động cắt bỏ. | `_render_clip()` & `_compute_page_figure_clips()` (`caption_clip_figure_extractor.py`) |
| **3** | **`fig_6_10`** (p478), **`fig_7_9`** (p558) | Vùng giữa đáy hình `art.y1` và dòng `caption.y0` hoàn toàn sạch (0 `prose` obstacle), nhưng dòng chú thích cuối nằm xa hơn giới hạn cứng `art.y1 + 52..56pt` của `_expand_for_labels()`: ở `fig_6_10`, `'E = Empty slot'` ở `dy=64.0pt` và `'S = Successful slot'` ở `dy=73.5pt` (`cap` ở `dy=87.5pt`); ở `fig_7_9`, `'Selected AP to H1'` ở `dy=62.3pt` (`cap` ở `dy=77.3pt`). | `_expand_for_labels()` dòng 1500–1501 (`caption_clip_figure_extractor.py`) |
| **4** | **`fig_8_30`** (p671), **`fig_8_31`** (p673) | Nhãn tiêu đề phía trên sơ đồ có 2–3 dòng (`'AP:\naccess point'`, `'AS:\nauthentication\nserver'`), dòng trên cùng `'AP:'` / `'AS:'` nằm ở `dy = 26.9pt` phía trên `art.y0` (`y=86.1` vs `art.y0=113.0`), vượt quá ngưỡng cứng `art.y0 - 16` trong `_expand_for_labels()` nên `clip.y0 = 92.1` cắt ngang nửa chữ `'AP:'` / `'AS:'`. | `_expand_for_labels()` dòng 1547–1548 & 1581–1583 (`caption_clip_figure_extractor.py`) |

---

## 2. Chi tiết thay đổi dự kiến

**Tệp sửa mã nguồn duy nhất:** `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`  
*(Không cần sửa `clipped_text_repair.py` hay `extract_perf.py`.)*

### Sửa 1 — *(Đã bỏ theo yêu cầu người dùng)*
- Không cắt hình cho `3_24`, `3_25`: các hộp khung đen bên trong toàn chữ tiếng Anh cần giữ dạng văn bản để dịch sang tiếng Việt, không nên xuất thành PNG. Giữ nguyên hành vi lọc khung viền chứa `prose` hiện tại.

### Sửa 2 — Không chạy `run_trim_repair` trên ảnh thuần mã nguồn/PGP (`fig_3_33`, `fig_8_22`, `fig_8_23`)
- Khi `_compute_page_figure_clips()` gán một `fid` bằng `_find_code_block_art_above_caption()`, ghi nhận `fid` đó vào tập `ctx.get_extra("code_fig_ids")` (set các ID hình thuần code trên trang).
- Thêm tham số mặc định `run_trim_repair: bool = True` cho `_render_clip(page, clip, out_path, zoom=2.5, run_trim_repair=True)`.
- Tại hai chỗ gọi `_render_clip` (trong `_process_figure_page_batch` và vòng tuần tự của `extract_caption_clip_figures`), truyền `run_trim_repair=(fid not in code_fig_ids)`.
- **An toàn:** Mọi đồ thị vector, ảnh hỗn hợp và ảnh unlabeled (`vec_pXXXX`) vẫn giữ `run_trim_repair=True` 100%.

### Sửa 3 — Mở rộng vùng gom chú thích sạch dưới đáy hình (`fig_6_10`, `fig_7_9`)
- Trong `_expand_for_labels()`: khi `art_above_caption` là `True`:
  - Nới `y1` và `ox_y_hi` từ `min(caption.y0 - 2, art.y1 + 52..56)` lên **`min(caption.y0 - 2, art.y1 + 110)`** (với điều kiện không có `prose_obstacle` nằm giữa `art.y1` và dòng chú thích đó — sử dụng `prose_obstacles` để chặn `max_clean_y1` ngay trên `prose` đầu tiên nếu có!).
  - Nhờ đó các khối `Key:` 3–4 dòng (`fig_6_10`) và danh sách bước 1–4 (`fig_7_9`) nằm giữa đáy hình và `caption.y0` đều được ôm trọn vẹn.

### Sửa 4 — Mở rộng vùng gom nhãn tiêu đề 2–3 dòng phía trên hình có caption (`fig_8_30`, `fig_8_31`)
- Thêm tham số `max_above_gap: float = 16.0` cho `_expand_for_labels(...)` (giữ mặc định `16.0` cho nhánh `mode == "unlabeled"` để bảo toàn 100% các test unlabeled *Stewart* như trang 198 và trang 212).
- Trong `_finalize_clip_from_art()`: khi `mode != "unlabeled"` (hình có nhãn `Figure`), truyền `max_above_gap=32.0` (đồng thời nới `y0 = art.y0 - max(28.0, max_above_gap + 6.0)` và `in_art_x` dung sai `art.x0 - 16 .. art.x1 + 24`), kèm kiểm tra **không có `prose_obstacle` nào chặn trong hành lang dọc** giữa `line_r.y1` và `art.y0`.
- Nhờ đó các nhãn tiêu đề 2–3 dòng ngay đỉnh sơ đồ như `'AP:\naccess point'` và `'AS:\nauthentication\nserver'` (`dy=26.9pt`) được ôm trọn vẹn không cắt chữ, trong khi văn bản thân bài phía trên vẫn bị chặn tuyệt đối.

---

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN → Visual Verify)

1. **Bổ sung 3 test vào `tests/test_kurose_captions.py`:**
   - `test_fig_6_10_and_7_9_include_full_bottom_annotations`: xác nhận `fig_6_10` có `clip.y1 >= 264.0` (ôm trọn `'S = Successful slot'`) và `fig_7_9` có `clip.y1 >= 288.0` (ôm trọn `'Selected AP to H1'`).
   - `test_fig_8_30_includes_top_ap_as_labels`: xác nhận `fig_8_30` có `clip.y0 <= 85.0` (ôm trọn `'AP:'` và `'AS:'` tại `y0=86.1`) và `clip.y0 >= 55.0` (không dính header).
   - `test_fig_3_33_and_8_22_preserve_first_code_line_after_render`: render ra thư mục tạm `fig_3_33.png` và `fig_8_22.png` bằng `extract_caption_clip_figures`, kiểm tra `fig_8_22.png` và `fig_3_33.png` giữ đủ dòng đầu tiên (không bị `trim_clipped_body_bands_pil` gọt mất).
2. **Chạy RED → Triển khai Sửa 2, 3, 4 → Chạy GREEN toàn bộ suite:**
   - `python -m unittest discover -s tests -v`: toàn bộ **51/51 tests** phải PASS 100%.
3. **Xác minh thực tế:**
   - Chạy lại `book_pipeline.py figures computer-networking-a-top-down-approach-8th-edition.pdf --book computer-networking-top-down-8th`.
   - Mở xem trực quan toàn bộ 5 ảnh đã sửa (`fig_3_33.png`, `fig_6_10.png`, `fig_7_9.png`, `fig_8_22.png`, `fig_8_30.png`) để kiểm chứng tận mắt.
