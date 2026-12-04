# Tài liệu thiết kế: Trích xuất hình PDF theo phương pháp Lai (Hybrid) — Tự học Font Thân bài, Vùng Sạch 2D và Quét Gom 2 Trục X–Y

**Ngày:** 2026-12-03  
**Trạng thái:** Bản nháp chờ rà soát & phê duyệt  
**Phạm vi:** `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py` (và hỗ trợ cache trong `extract_perf.py`)

---

## 1. Mục tiêu & Lý do (Intent & Why)

Pipeline trích xuất hình từ PDF hiện tại (`caption_clip_figure_extractor.py`) sử dụng cơ chế gom cụm vector 2D và ray-probe, nhưng đang mắc 2 điểm yếu mang tính kiến trúc khi mở rộng từ *Stewart Calculus* sang *Computer Networking* (Kurose 8th) và các sách kỹ thuật khác:

1. **Phụ thuộc cứng vào quy ước của một cuốn sách:** Mã nguồn hardcode ngoại lệ cho font `Myriad`, ngưỡng hộp trang trí `w >= 120`, và khoảng cách nối cụm ngang `48pt`. Khi gặp sách từ nhà xuất bản khác (Pearson dùng `TimesLTPro` cho thân bài, `FrutigerLTPro`/`CourierPSPro` cho chú giải sơ đồ; O'Reilly dùng `MinionPro` cho thân bài, `MyriadPro`/`UbuntuMono` cho sơ đồ), hệ thống nhận nhầm chú giải sơ đồ thành `prose` obstacle (71/272 hình Kurose), xóa nhầm hộp màu sơ đồ (36/272 hình), bỏ rơi cụm chồng lấn/song song (18/272 hình như `fig_1_6`, `fig_1_20`, `fig_8_15`), và chặn nhầm hình dạng bảng (15/272 hình như `fig_2_4`, `fig_2_5`). Tổng cộng **50/272 hình** rơi xuống legacy fallback gây cắt cụt hoặc dính header.
2. **Ý tưởng gốc từ người dùng:** Bám chính xác các nhãn `Figure` **in đậm + đi kèm số** làm mốc neo, sau đó mở rộng khung bao theo 2 trục X–Y để gom toàn bộ thành phần hình ảnh xung quanh (cả trái, phải, lên trên), cắt khít mực và đệm nền trắng — miễn là có bộ phân biệt đáng tin cậy đâu là **hình ảnh/nhãn trong hình** và đâu là **văn bản thân bài cần chặn**.

---

## 2. Mục tiêu, Phi mục tiêu & Chống mục tiêu

### Mục tiêu (Goals)
- **Tổng quát đa sách không hardcode tên font:** Tự động học hồ sơ font thân bài (`BookTypographyProfile`) của từng file PDF (kiểm chứng trên 4 cuốn sách thuộc 3 nhà xuất bản: *Kurose/Pearson* → `TimesLTPro 10pt`, *Stewart/Cengage* → `TimesLTStd 9–10pt`, *DDIA* & *Beyond Vibe Coding/O'Reilly* → `MinionPro 10.5pt`).
- **Tỷ lệ 2D ray-probe thành công gần tuyệt đối:** Giảm số hình rơi xuống legacy fallback trên *Kurose* từ `50/272` xuống gần `0`, gom trọn các hình nhiều cụm rời/chồng lấn (`fig_1_6`, `fig_1_11`, `fig_1_20`, `fig_8_15`–`fig_8_17`), sơ đồ hộp màu (`fig_2_27`), hình dạng bảng (`fig_2_4`, `fig_2_5`), và giữ đủ nhãn biên (`fig_1_14` gồm `FDM` & `Time`, `fig_3_18` gồm `b. Pipelined operation`).
- **Tương thích ngược 100%:** Toàn bộ 41 unit tests hiện tại (39 tests *Stewart* + hiệu năng + 2 tests *Kurose*) đều phải tiếp tục PASS nguyên vẹn, kể cả các ca khó như `FIGURE 7` nằm bên trái đồ thị (trang 194 *Stewart*), tiêu đề lề in đậm (trang 212 *Stewart*), và bộ lọc unlabeled vector (`vec_pXXXX`).
- **Giữ nguyên hiệu năng song song & CLI:** Thời gian chạy toàn bộ 775 trang *Kurose* duy trì ở mức ~25–45 giây với multiprocessing và `LayoutCache`.

### Phi mục tiêu (Non-goals)
- Không dùng mô hình thị giác máy tính / Deep Learning nặng (YOLO, LayoutLM, VLM) để phát hiện hình.
- Không xử lý PDF scan hoàn toàn không có lớp text/OCR (yêu cầu đầu vào vẫn có lớp text để tìm nhãn `Figure` và tách thân bài).
- Không thay đổi định dạng file đầu ra (`fig_*.png`, `figures_manifest.json`) hay các tham số CLI hiện có của `book_pipeline.py` và `caption_clip_figure_extractor.py`.

### Chống mục tiêu (Anti-goals — coi là thất bại dù chạy không lỗi)
- Cắt dính văn bản thân bài hoặc header trang vào ảnh (như `fig_1_14` dính `y0 = 0.0` trước đây).
- Cắt nhầm hình của caption khác trên trang nhiều hình (như `FIGURE 7` cướp `FIGURE 6` ở trang 194 *Stewart*).
- Làm vỡ nhánh `--include-unlabeled` (làm lộ banner trang trí, hộp theorem/callout hoặc trùng ảnh trên *Stewart*).

---

## 3. Ràng buộc kỹ thuật (Constraints)

- Chạy hoàn toàn offline với các thư viện sẵn có: `PyMuPDF (pymupdf)`, `Pillow`, `numpy`.
- Hàm lõi như `find_figure_captions_on_page(page)`, `_build_page_obstacles(page)`, `_compute_page_figure_clips(page)`, `_extract_unlabeled_vector_clips(page, ...)` có thể được gọi **đơn lẻ trên một `page`** (trong unit test) hoặc **hàng loạt trên toàn tài liệu** (đa tiến trình qua `run_page_tasks`). Hồ sơ typography phải hoạt động trơn tru ở cả hai chế độ mà không phá chữ ký hàm công khai hiện có.
- Không tăng đáng kể bộ nhớ trên mỗi worker process và phải dọn cache an toàn khi đóng `doc` (`_evict_doc_cache`).

---

## 4. Các phương án đã cân nhắc (Approaches)

| Phương án | Mô tả ngắn | Đánh đổi | Kết luận |
|---|---|---|---|
| **1. Vá trực tiếp Vector 2D hiện tại** | Hardcode thêm ngoại lệ `Frutiger`/`Courier`, nới ngưỡng `48pt`, vá 4 chỗ trong `caption_clip_figure_extractor.py`. | Nhanh, ít thay đổi nhưng phải vá lại mỗi khi đổi sang sách có bộ font hoặc kiểu sơ đồ mới. | Không chọn |
| **2. Lai (Hybrid): Tự học font thân bài + Vùng sạch 2D + Quét gom 2 trục X–Y** | Tự học `body_family`/`body_size` của sách để dựng "tường chặn thân bài" chính xác; xác định vùng sạch theo hướng (`up`/`right`) từ mốc nhãn `Figure` in đậm; gom toàn bộ cụm chồng lấn/song song + hộp màu + bảng thuộc hình + nhãn không phải thân bài trong vùng sạch rồi đệm lề trắng. | Tổng quát cho nhiều nhà xuất bản (Cengage, Pearson, O'Reilly...), giải quyết cả 3 ngoại lệ (`FIGURE 7` bên trái, hình lệch trái chữ `F`, khe trắng > 5px) mà vẫn giữ tốc độ ~30–40s / 775 trang. | **Đã chọn** |
| **3. Thuần quét ảnh Pixel (Flood-fill 4–5px từ mốc `F`)** | Render trang ra ảnh rồi giãn nở mực theo khoảng cách 4–5px từ chữ `F` mà không tách văn bản thân bài. | Khe 4–5px cắt đứt nửa hình (`Figure 1.2`, `Figure 1.6`), khe lớn dính đoạn văn phía trên; render toàn trang chậm. | Loại |

---

## 5. Kiến trúc chi tiết của Phương án 2 (Hybrid)

### Thành phần 1: Tự học Hồ sơ Font Thân bài & Biên Header/Footer (`BookTypographyProfile`)
- **Định nghĩa:** Cấu trúc dữ liệu nhẹ gồm:
  - `body_family: str` (tên họ font trước dấu `-` và sau tiền tố subset `ABCDEF+`, ví dụ `TimesLTPro`, `TimesLTStd`, `MinionPro`),
  - `body_size: float` (làm tròn 0.5pt),
  - `body_line_width_p50: float` (trung vị bề rộng dòng văn bản dài của sách),
  - `header_y_max: float` và `footer_y_min: float` *(quyết định thiết kế)*: biên dưới của dải running header và biên trên của dải running footer học tự động từ các trang mẫu.
- **Cách tính:**
  - Khi nhận một `pymupdf.Document` có `>= 10` trang, lấy mẫu tối đa `24` trang rải đều trong khoảng `10%..90%` của sách (chỉ dùng `get_text("dict", flags=0)`, tốn `< 0.15s` cho sách 1.900 trang). Nếu document ngắn `< 10` trang, lấy mẫu tất cả các trang.
  - Chỉ đếm ký tự trên các dòng có `len(text) >= 40` nằm ngoài vùng mép đầu/cuối (`62 <= y0 <= page_h - 52`).
  - Chọn `(base_family, rounded_size)` có tổng số ký tự lớn nhất làm `(body_family, body_size)`.
  - Đồng thời kiểm tra các dòng nằm ở mép trên (`lr.y1 <= 62`) và mép dưới (`lr.y0 >= page_h - 52`): nếu xuất hiện trên `>= 40%` số trang mẫu, ghi nhận `header_y_max = max(lr.y1)` (hoặc `0.0` nếu sách không có running header) và `footer_y_min = min(lr.y0)` (hoặc `page_h` nếu không có running footer). Khi document ngắn `< 6` trang không đủ mẫu, fallback về ngưỡng mặc định `header_y_max = 56.0`, `footer_y_min = page_h - 42.0`.
- **Lưu trữ & Cache:**
  - Cache theo `id(doc)` trong bộ nhớ (được dọn cùng `_evict_doc_cache(doc)`), và lưu thêm vào `LayoutCache` để worker đa tiến trình không phải lấy mẫu lại.
  - Khi một hàm nhận `page` được gọi trực tiếp (như trong unit test), tự động suy ra `doc = page.parent` và tính/đọc `get_book_typography_profile(doc)` một cách trong suốt.

### Thành phần 2: Dựng Tường Chặn Chính Xác (`_build_page_obstacles`)
Mỗi trang xây dựng 4 lớp tường chặn: `captions`, `prose`, `callouts`, `tables`.

1. **Nhãn `Figure` in đậm + số (`find_figure_captions_on_page`):**
   - Giữ nguyên bộ nhận diện `_is_structured_figure_caption()` đã triển khai (ưu tiên nhãn span đầu in đậm/caption + dấu phân cách `♦`, `:`, `.`, `—`, hỗ trợ tối đa 140 ký tự, không chặn cột phải đối với `Myriad` hoặc ký hiệu chuyên biệt `♦`/`▪`/`•`).
2. **Phân loại `prose` theo `BookTypographyProfile` (loại bỏ hardcode `Myriad`/`Frutiger`):**
   - **Luôn là tường chặn `prose`:**
     - Running header / footer đầu và cuối trang theo biên đã học tự động của sách (`lr.y1 <= profile.header_y_max + 2.0` hoặc `lr.y0 >= profile.footer_y_min - 2.0`) *(quyết định thiết kế: giữ pipeline 1 chiều, vừa chặn sạch header/footer vừa không đụng nhãn hình ở sách có lề hẹp)*.
     - Dòng bài tập (`_EXERCISE_PROSE_RE`, `_EXERCISE_NUM_ONLY_RE`).
     - Dòng thuộc họ font thân bài `body_family` đạt ngưỡng độ dài/rộng thân bài (giữ các ngưỡng `len >= 48` / `width >= 165`, `block_has_long_prose`, hoặc `len >= 28 and width >= 100`).
     - Tiêu đề mục / tiêu đề lề in đậm nhiều từ (`_is_bold_heading_line`): giữ nhận diện tiêu đề đậm thực sự (bao gồm `MyriadPro-BoldSemiCn` trên *Stewart* trang 212), **nhưng loại trừ**:
       - Nhãn panel dạng `a. ...`, `b. ...`, `c. ...`, `d. ...` (như `"b. Pipelined operation"` trên trang 225 *Kurose*),
       - Dòng code/monospace (`Courier|Consolas|Mono|Inconsolata`) hoặc chứa cú pháp hàm/định danh (`(`, `_`, `->`, `::`),
       - Dòng in đậm cỡ nhỏ hơn hẳn thân bài (`max_span_size <= body_size - 1.5`, ví dụ nhãn `FrutigerLTPro-Bold` 8pt trong sơ đồ khi thân bài 10pt — trong khi tiêu đề lề *Stewart* trang 212 là `9.5pt` trên thân bài `9.0pt` nên vẫn được giữ làm tường chặn!).
   - **Dòng KHÔNG thuộc `body_family` (nhãn sơ đồ / chú giải / sidebar):**
     - Mặc định được xem là **nhãn bên trong sơ đồ** (KHÔNG phải `prose`).
     - Chỉ nâng lên thành tường chặn `prose` nếu nằm trong một **khối đoạn văn thực thụ** (block có `>= 2` dòng dài `>= 55` ký tự hoặc bề rộng `>= 210pt`, ví dụ hộp sidebar văn bản `FuturaLTPro-Book` trên *Kurose*).
3. **Miễn trừ bảng là nội dung của `Figure X.Y` khỏi `obstacles["tables"]`:**
   - Phát hiện các dòng nhãn `Table X.Y` / `TABLE X` trên trang (tái sử dụng regex bảng hiện có).
   - Nếu một vùng bảng `t` từ `_detect_margin_tables(page)` nằm **ngay phía trên** một `Figure` caption `fc` (`t.y1 <= fc.y0 + 12`, `0 <= fc.y0 - t.y1 <= 50`, và giao ngang `ov_x >= 0.35 * min(t.width, fc.width)`), đồng thời **không** có nhãn `Table` nào gắn với `t` (trong khoảng 40pt phía trên/dưới `t`), loại `t` ra khỏi `obstacles["tables"]`. Khi đó, toàn bộ đường kẻ và văn bản bên trong bảng sẽ thuộc về hình `Figure X.Y`.

### Thành phần 3: Thu thập Đối tượng Hình & Vùng Sạch 2D + Quét Gom 2 Trục X–Y

1. **Tách chế độ lọc hộp màu (`skip_tinted_panels`):**
   - Trong `_collect_artwork_primitives(page, obstacles, skip_tinted_panels=True)`:
     - Khi trích xuất **hình có nhãn `Figure`** (`_compute_page_figure_clips`): gọi với `skip_tinted_panels=False`. Chỉ bỏ qua:
       - Hình chữ nhật tô trắng thuần (`min(fill[:3]) >= 0.97` và `w >= 120, h >= 28`),
       - Hộp nền trang/banner toàn chiều rộng không viền (`w >= page_w * 0.72, h >= 28` và không có `color` stroke),
       - **Hộp sidebar/callout tô màu chứa văn bản thân bài** *(quyết định thiết kế)*: hình chữ nhật tô màu (`w >= 120, h >= 28`) bao chứa bên trong `>= 2` dòng `prose` obstacle (hoặc `>= 1` dòng `prose` có bề rộng `>= 165pt`) — giúp loại sạch hộp sidebar `FuturaLTPro-Book` hay hộp định lý/PS khỏi `prims` mà vẫn giữ nguyên 100% hộp sơ đồ chỉ chứa nhãn/code như `fig_2_27`,
       - Thanh dọc lề mỏng (`w <= 16, h >= 48`), đường kẻ ngang toàn cột (`h <= 2.0, w > page_w * 0.25`).
       - Giữ nguyên mọi hộp màu kích thước khối sơ đồ (`w < page_w * 0.72` và không chứa khối `prose`), giải quyết triệt để `fig_2_27`, `fig_3_12`, `fig_3_14`, `fig_3_20`, `fig_3_21`.
     - Khi trích xuất **unlabeled vectors** (`_extract_unlabeled_vector_clips`): giữ nguyên `skip_tinted_panels=True` để bảo toàn 100% các test bỏ qua banner/PS box trên *Stewart*.
   - Dùng 2 cache key tách biệt (`art_prims_fig`/`art_clusters_fig` và `art_prims`/`art_clusters`) trên `PageContext`.

2. **Xác định hướng & Gom 2 trục X–Y trong Vùng Sạch (`_assign_clusters_to_captions`):**
   - **Phase 1 (Tia đi lên `"up"`) & Phase 2 (Tia sang phải `"right"`):** Giữ nguyên thứ tự ưu tiên toàn cục theo khoảng cách để `FIGURE 6` luôn chiếm cụm của nó trước, còn `FIGURE 7` (bên trái đồ thị) xoay sang phải lấy đúng cụm `(a)–(c)` thay vì đâm vào `FIGURE 6`.
   - **Phase 3 (Gom mở rộng 2 trục X–Y trong vùng sạch):** Chạy vòng lặp cho tới khi hội tụ, bổ sung 2 quy tắc quan trọng:
     1. **Gom cụm chồng lấn / bao trùm (`u.intersects(cl)`):** Bất kỳ cụm chưa claim nào giao trực tiếp với `u` (và với `mode == "up"` thì `cl.y1 <= cap.y0 + 8.0`) được gộp ngay (`d = 0.0`). Xử lý dứt điểm `fig_1_6` và các sơ đồ có thành phần lồng nhau.
     2. **Gom cụm anh em cùng dải sạch mở rộng sang cả trái, phải, lên trên:**
        - **Trục ngang (trái & phải):** Cho phép nối cụm cùng dải dọc (`ov_y >= 0.35 * min(u.height, cl.height)`) trong khoảng cách tới `95pt` (thay vì `48pt`), miễn là:
          - Corridor giữa `u` và `cl` **không bị tường chặn** (`prose`, `captions`, `tables`, `callouts`),
          - Với `mode == "up"`: `cl.y1 <= cap.y0 + 8.0`,
          - **Bảo vệ chống cướp cụm hình hàng xóm:** Nếu trên trang có `other_cap` khác, cụm `cl` không được nằm trực tiếp gần hơn (theo khoảng cách tới tâm/biên ngang) với một `other_cap` chưa được claim hoặc thuộc dải ngang của `other_cap` (tức `cl` không vượt qua đường chia trung điểm tới cụm đã gán của `other_cap`).
        - **Trục dọc (đi lên):** Cho phép nối cụm xếp tầng phía trên (`ov_x >= 0.25 * min(u.width, cl.width)`) trong khoảng cách tới `70pt` khi corridor sạch và không có caption khác xen giữa.
   - **Chốt vùng cắt & đệm nền trắng (`_finalize_clip_from_art` + `render_and_polish_png`):**
     - Mở rộng ôm nhãn xung quanh (`_expand_for_labels`) bỏ qua `prose` obstacle (giờ đã sạch khỏi nhãn `Frutiger`/`Courier`), ôm trọn nhãn đầu trên như `FDM`, nhãn cuối phải như `Time`, nhãn chú giải dưới như `Key: All slots labeled "2"...`, và nhãn panel dạng `(a)`/`a.`/`b.`.
     - Kẹp chặt biên theo tường chặn (`_clamp_to_obstacles`) rồi render và gọt khít mực + đệm viền trắng sạch qua `render_and_polish_png`.

---

## 6. Phần để lại cho người triển khai (What's Left to the Builder)

- Tinh chỉnh hằng số nhỏ (ví dụ ngưỡng `header_y <= 56`, `ov_x >= 0.35`, khoảng cách `70pt`/`95pt`) dựa trên kết quả chạy thử nghiệm thực tế trên 272 hình *Kurose* và 39 tests *Stewart*.
- Quyết định cách serialize `BookTypographyProfile` vào file JSON của `LayoutCache` (tương thích ngược: cache cũ không có key này sẽ tự tính và ghi bổ sung mà không cần xóa cache thủ công).
- Tổ chức danh sách test case cụ thể trong `tests/test_kurose_captions.py` và bổ sung test kiểm tra tự học `BookTypographyProfile` trên cả *Stewart* và *Kurose* (và *DDIA* nếu có mặt trên máy).
- Kiểm tra nếu vẫn còn hình nào rơi xuống fallback trên *Kurose* sau khi áp dụng 3 thành phần trên (ví dụ hình thuần text/code không có vector hộp nào), ghi nhận rõ trong báo cáo xác minh để quyết định có cần bước phụ trợ hay không.
