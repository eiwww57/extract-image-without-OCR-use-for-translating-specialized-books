# Kế hoạch triển khai: Khắc phục triệt để lỗi cắt thiếu cụm, mất hộp sơ đồ và nhận nhầm nhãn sơ đồ trong `caption_clip_figure_extractor.py`

**Ngày:** 2026-12-03  
**Mục tiêu:** Sửa dứt điểm 4 nguyên nhân gốc gây cắt thiếu cụm (`fig_1_6`, `fig_1_20`, `fig_8_15`), mất nhãn/bị cắt mép (`fig_1_14`, `fig_3_18`), mất hộp sơ đồ (`fig_2_27`) và mất hình dạng bảng (`fig_2_4`, `fig_2_5`) trên sách *Computer Networking* (Kurose 8th), đồng thời bảo toàn 100% toàn bộ 41 unit tests hiện tại (*Stewart Calculus* + *Kurose*).

---

## 1. Số liệu kiểm toán trên toàn bộ 272 hình Kurose

Kết quả quét `output/computer-networking-top-down-8th/images/figures_manifest.json` trên 775 trang PDF cho thấy các lỗi trực quan không phải lỗi rời rạc mà xuất phát từ **4 nguyên nhân hệ thống**:

| # | Nguyên nhân gốc đã xác minh | Số hình bị ảnh hưởng | Ví dụ tiêu biểu |
|---|---|---|---|
| **1** | **Nhãn/code bên trong sơ đồ bị nhận nhầm là `prose` obstacle** trong `_build_page_obstacles()` | **71/272** hình (trực tiếp làm nhiều hình trượt khỏi 2D ray-probe) | `fig_1_14` (`FrutigerLTPro-Light`), `fig_3_18` (`FrutigerLTPro-Bold` `"b. Pipelined operation"`), `fig_2_27` (`CourierPSPro-Bold` `"socket(AF_INET,SOCK_DGRAM)"`) |
| **2** | **Hộp màu sơ đồ bị xóa bởi `_is_decorative_box_or_bar()`** (ngưỡng cứng `w >= 120, h >= 28` không phân biệt hình có caption với unlabeled) | **36/272** hình | `fig_2_27` (7 hộp xanh của UDP Client/Server bị xóa sạch → clip bóp còn 60pt), `fig_3_12`, `fig_3_14`, `fig_3_20`, `fig_3_21` |
| **3** | **Phase 3 của `_assign_clusters_to_captions()` không gộp cụm chồng lấn và có ngưỡng nối ngang quá chặt (`48pt`)** | **18/272** hình | `fig_1_6` (cụm lớn `364x170` chồng lên cụm nhà `28x37` bị bỏ rơi), `fig_1_11`, `fig_1_20` (cách `50.8pt`), `fig_2_18`, `fig_8_15`–`fig_8_17` (cách `76pt`) |
| **4** | **Hình dạng bảng có nhãn `Figure X.Y` bị `_detect_margin_tables()` biến thành `table` obstacle** | **15/272** hình | `fig_2_4`, `fig_2_5` (clip bóp còn `43pt`), `fig_3_6`, `fig_3_58`, `fig_5_4`, `fig_5_19`, `fig_6_4`, `fig_6_22`, `fig_8_8` |

> **Hệ quả tổng hợp:** Hiện có **50/272** hình bị rơi xuống legacy fallback (`clips_2d` không tìm ra cụm), gây ra các ảnh bị bóp bề ngang (`43–170pt`) hoặc dính header trang (`y0 = 0.0`).

---

## 2. Phạm vi & chi tiết thay đổi

**Tệp chỉnh sửa duy nhất:** `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`

### Thay đổi A — Phân biệt chữ chú giải/code trong sơ đồ với `prose` obstacle (`_build_page_obstacles`, `_is_bold_heading_line`)
1. Khai báo mẫu font chú giải sơ đồ/code `_DIAGRAM_FONT_RE = re.compile(r"Frutiger|Courier|Consolas|Monaco|Inconsolata", re.I)` (tách biệt với `Myriad`, vì *Stewart* trang 212 dùng `MyriadPro-BoldSemiCn` cho tiêu đề lề).
2. Trong `_is_bold_heading_line(raw, lr, fonts)`:
   - Loại trừ nhãn panel dạng `a. ...` / `b. ...` / `c. ...` / `d. ...` (ví dụ `"b. Pipelined operation"`).
   - Loại trừ dòng dùng `_DIAGRAM_FONT_RE` (chữ trong sơ đồ / code như `FrutigerLTPro-Bold`, `CourierPSPro-Bold`) hoặc chứa ký tự hàm/code như `(` hay `_`.
   - Giữ nguyên hành vi cho `MyriadPro-BoldSemiCn` trên *Stewart* trang 212.
3. Trong `_build_page_obstacles()`:
   - Với dòng thuộc `_DIAGRAM_FONT_RE`, chỉ đánh dấu `prose` khi dòng thực sự dài và rộng cỡ đoạn thân bài (`len(raw) >= 60 and lr.width >= 210`), không áp các ngưỡng ngắn (`28–48` ký tự / `100–165pt`).

### Thay đổi B — Không biến bảng thuộc về `Figure X.Y` thành `table` obstacle (`_build_page_obstacles`)
- Sau khi phát hiện `tables = _detect_margin_tables(page)` và `fig_caps = list(find_figure_captions_on_page(page).values())`:
  - Quét nhanh xem trên trang có dòng nhãn `Table X.Y` / `TABLE X` nào không.
  - Nếu một vùng bảng `t` nằm **ngay phía trên** một `Figure` caption (`t.y1 <= fc.y0 + 10`, `fc.y0 - t.y1 <= 45`, giao ngang đáng kể với `fc`) và **không có** `Table` caption nào kề cạnh `t`, loại `t` khỏi `obstacles["tables"]` để toàn bộ đường vẽ/khung của bảng đó được trích xuất như một phần của hình `Figure X.Y`.

### Thay đổi C — Giữ lại hộp màu sơ đồ cho hình có caption (`_collect_artwork_primitives`)
- Thêm tham số `skip_tinted_panels: bool = True` cho `_collect_artwork_primitives(page, obstacles, skip_tinted_panels=...)`:
  - Khi gọi từ `_extract_unlabeled_vector_clips()` (không có caption): giữ `skip_tinted_panels=True` (bảo toàn 100% test bỏ qua banner/theorem/PS box trên *Stewart*).
  - Khi gọi từ `_compute_page_figure_clips()` (đã neo theo `Figure` caption): dùng `skip_tinted_panels=False` — vẫn lọc hình chữ nhật **nền trắng** (`min(fill[:3]) >= 0.97` và rộng `>= 120`), **banner toàn trang** (`width >= page_w * 0.72` không có viền stroke), **thanh dọc lề** (`width <= 16, height >= 48`), và **đường kẻ ngang trang trí** (`height <= 2.0, width > page_w * 0.25`), nhưng **giữ lại** các hộp chữ nhật màu kích thước khối sơ đồ (`width < page_w * 0.72`, như 7 hộp UDP Client/Server trong `fig_2_27`).
  - Tách cache key riêng (`art_prims_fig` / `art_clusters_fig` cho caption figures, và `art_prims` / `art_clusters` cho unlabeled) để tránh lẫn trạng thái giữa hai chế độ.

### Thay đổi D — Gộp cụm chồng lấn & cụm anh em cùng dải trong Phase 3 (`_assign_clusters_to_captions`)
1. **Gộp cụm chồng lấn / bao trùm (`u.intersects(cl)`):**
   - Trong Phase 3, nếu cụm chưa claim `cl` giao trực tiếp với `u` (và với `mode == "up"` thì `cl.y1 <= cap.y0 + 8.0`, không bị obstacle chắn), chọn `cl` để gộp ngay (`d = 0.0`). Giải quyết dứt điểm `fig_1_6` và các sơ đồ có thành phần lồng nhau.
2. **Mở rộng khoảng cách nối cụm anh em ngang có bảo vệ (`<= 95pt`):**
   - Khi hai cụm có `ov_y >= 0.40 * min(u.height, cl.height)` và khoảng cách ngang `<= 95pt` (thay vì cứng `48pt`), corridor sạch, và **không có caption nào khác trên trang nằm gần `cl` hơn `cap`** (và với `mode == "up"` thì `cl.y1 <= cap.y0 + 8.0`), cho phép gộp `cl` vào `fid`.
   - Giải quyết dứt điểm các hình có 2–3 khối/cột song song như `fig_1_11`, `fig_1_20` (`50.8pt`), `fig_3_44`, `fig_4_6`, `fig_8_15`–`fig_8_17` (`76pt`) mà không ảnh hưởng các hình 2 caption đứng cạnh nhau như *Stewart* trang 194.

---

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN)

1. **Bổ sung unit tests vào `tests/test_kurose_captions.py`:**
   - `test_fig_1_6_merges_overlapping_hfc_network_cluster`: xác nhận `fig_1_6` (trang 25) nằm trong `clips_2d`, ôm trọn cụm mạng lớn (`clip.width >= 340`, `clip.height >= 160`, `clip.y0 <= 400`).
   - `test_fig_1_14_includes_fdm_header_and_right_time_label`: xác nhận `fig_1_14` (trang 40) đi qua 2D ray-probe (không rơi fallback), `clip.y0 <= 92` (giữ trọn `"FDM"`), `clip.y0 >= 55` (không dính header trang), `clip.x1 >= 355` (giữ trọn thanh TDM và `"Time"`).
   - `test_fig_1_20_and_8_15_merge_parallel_columns`: xác nhận `fig_1_20` (trang 57) ôm trọn cả cột `(a)` và `(b)` (`clip.x0 <= 150`, `clip.x1 >= 445`) và `fig_8_15` (trang 646) ôm trọn cả Alice và Bob (`clip.x0 <= 70`, `clip.x1 >= 390`).
   - `test_fig_2_5_table_figure_and_fig_2_27_udp_boxes_and_fig_3_18_pipeline`: xác nhận `fig_2_5` (`w >= 300`), `fig_2_27` (`w >= 300`), `fig_3_18` (`w >= 300`) đều đi qua 2D ray-probe thành công.
2. **Hồi quy toàn bộ:**
   - Chạy `python -m unittest discover -s tests -v`: toàn bộ 41 test cũ + các test mới phải **PASS 100%**.
3. **Chạy lại pipeline thực tế & kiểm toán lại số liệu:**
   - Chạy lại `book_pipeline.py figures computer-networking-a-top-down-approach-8th-edition.pdf --book computer-networking-top-down-8th`.
   - Chạy lại script kiểm toán xem số lượng hình fallback giảm từ `50` xuống gần `0`, số hình unmerged giảm từ `18` xuống gần `0`, và mở xem trực quan các ảnh: `fig_1_6.png`, `fig_1_14.png`, `fig_1_20.png`, `fig_2_5.png`, `fig_2_27.png`, `fig_3_18.png`, `fig_8_15.png`.
