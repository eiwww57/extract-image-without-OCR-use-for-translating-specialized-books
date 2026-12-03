# Kế hoạch triển khai: Xử lý dứt điểm 11 hình fallback cuối trên Kurose và halo nhãn phải `fig_3_18`

**Ngày:** 2026-12-03  
**Mục tiêu:** Đưa tỷ lệ hình *Kurose* đi qua 2D ray-probe từ **261/272** lên **272/272** (0 fallback), sửa trọn nhãn mép phải `ACK` của `fig_3_18`, và bảo toàn 100% toàn bộ 46 unit tests hiện tại.

---

## 1. Bảng nguyên nhân gốc đã xác minh bằng dữ liệu thực tế

| Nhóm | Hình bị ảnh hưởng | Nguyên nhân gốc xác minh trên PDF | Giải pháp trong `caption_clip_figure_extractor.py` |
|---|---|---|---|
| **1** | `8_3` (p623), `8_4` (p625) | Dòng bảng chữ cái `CourierPSPro` (`a b c ... z`, rộng `245pt`) tăng `block_nonbody_long_lines >= 2` → xếp vào `prose` → `_is_tinted_prose_box` xóa mất hộp xanh của hình | Dòng dùng font monospace (`_MONO_CODE_FONT_RE`) không tăng `block_nonbody_long_lines` và không tự động vào `prose` |
| **2** | `3_33` (p250), `8_22` (p654), `8_23` (p655) | Hình thuần mã giả / khối PGP dùng `CourierPSPro`, có **0 đường vẽ hình** → `clusters == []` | Trong `_compute_page_figure_clips`: với caption chưa được gán sau Phase 1–2, nếu vùng sạch ngay trên `cap` (dưới `prose` gần nhất) có khối `>= 2` dòng `_MONO_CODE_FONT_RE`, dùng hộp bao khối code đó làm `art_rect` (`mode="up"`) |
| **3** | `6_4` (p467) | Hình dạng bảng có phần giao ngang với caption là `34.5%` (thiếu `0.5%` so với ngưỡng `0.35`) → vẫn nằm trong `tables` obstacle | Hạ ngưỡng giao ngang `is_figure_table` từ `0.35` xuống `0.25` (vẫn giữ chặt `not has_own_table_cap` và `0 <= fc.y0 - t.y1 <= 50`) |
| **4** | `6_10` (p478) | 18 khung gói tin cao `16.5pt` bị loại bởi ngưỡng cứng `u.height >= 18.0` trong `_cluster_rects_2d` | Thêm tham số `min_height: float = 18.0` cho `_cluster_rects_2d`, truyền `min_height=14.0` cho `_compute_page_figure_clips` (giữ `18.0` cho unlabeled) |
| **5** | `7_9` (p558) | 4 dòng chú giải đánh số `1. Probe Request...` bằng `FrutigerLTPro-Roman 8.0pt` bị `_EXERCISE_PROSE_RE` gán vào `prose` → chặn tia `"up"` | Ở nhánh `not is_body`, chỉ áp `_EXERCISE_PROSE_RE` khi `max_sz >= profile.body_size - 1.0` |
| **6** | `8_30` (p671), `8_31` (p673) | Khoảng cách dọc `dist_y` từ `caption.y0` lên cụm hình là `145–146pt` (vượt nhẹ ngưỡng `140pt` của Phase 1 dù corridor sạch hoàn toàn) | Nới `dist_y` trong Phase 1 từ `140.0` lên `180.0` (vẫn được bảo vệ bởi `_corridor_blocked`) |
| **7** | `7_20` (p580) | Hộp sidebar lớn có **khung viền đen (`fill=None, ops=['re']`)** bao trùm cả `prose` lẫn caption chưa bị `_is_non_diagram_box_or_bar` loại bỏ | Áp dụng `_is_tinted_prose_box(rr, prose_rects)` trong `_is_non_diagram_box_or_bar` cho cả hình chữ nhật đóng khung không fill (`is_rect_like, w >= 120, h >= 28`) |
| **8** | `3_18` (p225) | Dòng chú giải bên phải rộng `148.7pt > 110` dính sát `art.x1` (`x0=307.2 <= 314.0`) bị dòng 1572 (`if r.width > 110 and not (under_ox or left_of_oy)`) loại mất, cắt cụt 3 chữ `ACK` | Bổ sung điều kiện đối xứng `right_of_art` (`art.x1 - 16 <= line_r.x0 <= art.x1 + 24`, nằm trong dải dọc `art`, `len(raw) <= 56`, `line_r.width <= 185`, không nằm trong `prose_obstacles` và tôn trọng `x_bounds`) trong `_expand_for_labels` |

---

## 2. Phạm vi tệp thay đổi

- **Sửa:** `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- **Test:** `tests/test_kurose_captions.py`

---

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN → Visual Verify)

1. **Thêm 2 test vào `tests/test_kurose_captions.py`:**
   - `test_fig_3_18_includes_full_right_ack_label`: xác nhận `clip_318.x1 >= 455.0` (ôm trọn `"Last bit of first packet arrives, send ACK"` tới `x1=455.9`).
   - `test_remaining_11_kurose_fallbacks_now_use_2d_pipeline`: kiểm tra toàn bộ 11 hình (`3_33`, `6_4`, `6_10`, `7_9`, `7_20`, `8_3`, `8_4`, `8_22`, `8_23`, `8_30`, `8_31`) đều nằm trong `_compute_page_figure_clips(page)` với kích thước hợp lệ (`width >= 150`, không dính header `y0 >= 55`).
2. **Chạy RED:** `python -m unittest tests/test_kurose_captions.py -v` xác nhận 2 test mới FAIL trước khi sửa.
3. **Triển khai 8 bản sửa** trong `caption_clip_figure_extractor.py`.
4. **Chạy GREEN toàn bộ:** `python -m unittest discover -s tests -v` — tất cả **48/48 tests** phải PASS 100%.
5. **Xác minh thực tế:**
   - Chạy lại `book_pipeline.py figures computer-networking-a-top-down-approach-8th-edition.pdf --book computer-networking-top-down-8th`.
   - Chạy lại script kiểm toán 272 hình xác nhận `Fallback == 0`.
   - Mở xem trực quan các ảnh tiêu biểu: `fig_3_18.png`, `fig_3_33.png`, `fig_6_4.png`, `fig_6_10.png`, `fig_7_9.png`, `fig_7_20.png`, `fig_8_3.png`, `fig_8_22.png`, `fig_8_30.png`.
