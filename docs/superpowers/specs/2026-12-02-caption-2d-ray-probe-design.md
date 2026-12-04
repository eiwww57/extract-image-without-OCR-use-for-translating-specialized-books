# Tài liệu Thiết kế: Gom cụm Đồ họa 2D & Tia dò Ưu tiên theo Nhãn `FIGURE` (`caption_clip_figure_extractor.py`)

**Ngày:** 02/12/2026  
**Trạng thái:** Chờ người dùng duyệt  
**Phạm vi:** Thiết kế lại bộ tìm vùng cắt `bbox` cho các hình có nhãn `FIGURE` trong [.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py](file:///c:/Users/admin/Downloads/EPUB/.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py).

---

## 1. Mục tiêu & Lý do

Trong sách giáo khoa (như *Stewart Calculus Metric Edition*), các hình có nhãn `FIGURE N` xuất hiện dưới nhiều bố cục khác nhau:
1. **Hình chuẩn nằm phía trên nhãn:** Đồ thị nằm ngay phía trên chữ `FIGURE N` (ví dụ `fig_6`, `fig_8`, `fig_9` trang 194).
2. **Nhãn ở lề trái, hình nằm bên phải:** `FIGURE N` đặt ở lề trái (`x ≈ 36–215 pt`), còn đồ thị nằm bên phải và có thể thò xuống thấp hơn `caption.y0` (ví dụ `fig_1` trang 188; `fig_7` trang 194 với 3 đồ thị `(a)`, `(b)`, `(c)` ở `x = 231.5..566.3, y = 174.5..263.7` bên phải nhãn `FIGURE 7` ở `y = 247.3..259.7`).
3. **Bố cục lệch tầng:** Một hình nằm trên-trái (`FIGURE 6`) và một hình khác nằm dưới-phải (`FIGURE 7`), chỉ cách nhau `4.7 pt` theo trục Y và có đoạn văn bản nằm xen ở góc trên-phải.
4. **Hai hình đặt cạnh nhau:** Hai `FIGURE` độc lập nằm cùng hàng ngang (ví dụ `FIGURE 8` và `FIGURE 9` trang 194).
5. **Hình gồm nhiều đồ thị con `(a)–(d)`:** Xếp hàng ngang hoặc xếp chồng dọc, có dòng nhãn con bên dưới từng đồ thị (ví dụ `(a) A corner`, `(b) A discontinuity`, `(c) A vertical tangent`).

**Lỗi hiện tại:** `_union_drawing_bbox` chỉ gom cụm nét vẽ theo **trục Y** (`_cluster_rects`), bỏ qua khoảng cách trục X và mặc định đồ thị phải nằm trên `caption.y0`. Trên trang 194, `FIGURE 6` và `FIGURE 7` bị gộp chung 1 cụm, kéo đoạn văn bản bên phải `FIGURE 6` vào chặn mất toàn bộ 3 đồ thị của `FIGURE 7` và cắt đôi `FIGURE 6`.

**Ý tưởng cốt lõi:** Lấy nhãn `FIGURE N` làm điểm neo (bắt đầu từ chữ `F`), dò mở rộng theo thứ tự ưu tiên (**lên trên** trước, sau đó **sang phải** nếu nhãn ở lề trái), dừng đúng lúc khi gặp vật cản văn bản/`FIGURE` khác, bao trọn đồ thị + nhãn con `(a)/(b)/(c)` và bọc lề trắng.

---

## 2. Mục tiêu, Ngoài phạm vi & Anti-Goals

### Mục tiêu (Goals)
- Thay thế thuật toán gom cụm 1D cũ trong `caption_clip_figure_extractor.py` bằng **Gom cụm đồ họa 2D + Tia dò ưu tiên từ nhãn `FIGURE`** trên tọa độ PDF gốc.
- Hỗ trợ chuẩn xác mọi bố cục có nhãn `FIGURE N` (trên nhãn, bên phải nhãn, lệch tầng, cạnh nhau, nhiều panel `(a)–(d)`).
- **Bao gồm luôn dòng nhãn phụ `(a)/(b)/(c)`** nằm dưới các đồ thị con (ví dụ `(a) A corner`, `(b) A discontinuity`, `(c) A vertical tangent`) và mọi nhãn bên trong đồ thị (`vertical tangent line`, `y = f(x)`, `0`, `a`, `x`, `y`). *(Quyết định của bạn: Lựa chọn 1.)*
- Lưu thêm `caption_bbox` và `clip_bbox` vào `figures_manifest.json` (giữ nguyên `count` và `figures` để tương thích ngược) và thêm cờ `--debug-overlay` để xuất ảnh trang đánh dấu đỏ/xanh kiểm tra trực quan.

### Ngoài phạm vi (Non-Goals)
- **Không** trích xuất các hình bài tập không có nhãn `FIGURE` *(Quyết định của bạn: "chỉ các hình có nhãn FIGURE thôi")*. Nhóm hình không nhãn tiếp tục do `extract_all_embedded_images.py` xử lý.
- **Không** sửa đổi `caption_clip_table_extractor.py` hay `extract_all_embedded_images.py`.

### Anti-Goals (Những lỗi tuyệt đối tránh)
- **Cắt lấn chéo giữa 2 `FIGURE`:** Hai nhãn gần nhau tranh giành hoặc cắt nhầm phần đồ thị của nhau (như `fig_6` và `fig_7` trang 194).
- **Dính văn bản:** Lọt dòng chữ bài học, bài tập hoặc khung callout đỏ vào ảnh.
- **Cắt cụt nhãn trục / nhãn `(a)/(b)/(c)`:** Mất số trục tọa độ, mũi tên hoặc dòng chú thích dưới panel.
- **Làm gãy các script gọi lại:** Giữ nguyên chữ ký và hành vi các hàm đang được `remap_chunk_figures.py`, `attach_figures_to_chunks.py`, `audit_figures.py`, `caption_clip_table_extractor.py`, `words_cluster_table_extractor.py`, `book_pipeline.py` import.

---

## 3. Các phương án đã cân nhắc

| Phương án | Tóm tắt | Đánh đổi | Kết luận |
| :--- | :--- | :--- | :--- |
| **Cách 1: Gom cụm 2D + Tia dò ưu tiên trên tọa độ PDF** | Tách nét vẽ vector + raster khỏi vật cản chữ, gom cụm 2D có rào chắn văn bản, rồi phân pha dò theo thứ tự ưu tiên từ các nhãn `FIGURE`. | Cần xử lý phân quyền sở hữu cụm giữa nhiều `FIGURE` trên cùng trang; chạy cực nhanh, không bị kẹt khoảng trống `18.5 pt` của `FIGURE 7`. | **Đã chọn** |
| **Cách 2: Dò tia từng bước `4–5 px` trên ảnh pixel** | Render cả trang ra ảnh, che trắng chữ, dò `4–5 px` trên mảng pixel. | Chậm; kẹt ngưỡng vì `FIGURE 7` cách đồ thị `(a)` tới `18.5 pt` (`~46 px`) trong khi cách `FIGURE 6` theo Y chỉ `4.7 pt`. | Loại |
| **Cách 3: Vá cục bộ trên logic 1D cũ** | Giữ `_union_drawing_bbox` cũ, chỉ đổi `_cluster_rects` sang 2D. | Vẫn bị kẹt giả định "đồ thị phải nằm trên `caption.y0`", dễ sinh lỗi dây chuyền ở các trang lệch tầng. | Loại |

---

## 4. Thiết kế chi tiết (Cách 1)

### 4.1 Tầng 1 — Tách 3 lớp đối tượng trên trang PDF
1. **Vật cản (`_build_page_obstacles`):**
   - `prose`: Các dòng văn bản chính (loại trừ nhãn `FIGURE` thật, nhãn trục ngắn, và nhãn panel `(a)–(d)` hợp lệ từ `_is_panel_label_line`).
   - `captions`: Toàn bộ nhãn `FIGURE N` thật từ `find_figure_captions_on_page(page)`.
   - `tables`: Bảng phát hiện được trên trang.
   - `callouts`: Khung viền đỏ (`_is_callout_frame`).
2. **Phần tử đồ họa (`_collect_artwork_primitives`):**
   - Nét vẽ vector từ `page.get_drawings()` (bỏ khung callout, bỏ đường kẻ ngang toàn trang, bỏ chấm nhỏ nhiễu, bỏ nét nằm trong `tables`/`callouts`).
   - Ảnh raster từ `page.get_image_info(xrefs=True)` (gồm cả `xref=0`, bỏ ảnh nền > 92% trang và ảnh nằm trong `tables`/`callouts`). *(Quyết định kỹ thuật của mình: gom luôn raster vào đây để hình `FIGURE N` kết hợp raster + nhãn/mũi tên vector được cắt trọn vẹn trong 1 `clip_bbox` ở `zoom=2.5`; vẫn giữ `_extract_raster_near_caption` làm fallback nếu gom cụm 2D không tìm thấy gì.)*
3. **Nhãn panel con (`_collect_panel_labels`):**
   - Các dòng khớp `_is_panel_label_line(raw, rect)` (như `(a) A corner`, `(b) A discontinuity`, `(c) A vertical tangent`).

### 4.2 Tầng 2 — Gom cụm 2D có rào chắn (`_cluster_rects_2d`)
- Dùng union-find gom các phần tử đồ họa chạm hoặc gần nhau trong `gap_x = 10.0 pt`, `gap_y = 10.0 pt`.
- **Quy tắc rào chắn cứng:** Hai phần tử **không bao giờ** được gộp nếu có `prose`, `caption`, `table` hoặc `callout` nằm chắn giữa chúng.
- Lọc bỏ cụm nhiễu quá nhỏ (`width < 24` hoặc `height < 18`).

### 4.3 Tầng 3 — Phân quyền sở hữu theo 3 pha toàn trang (`_assign_clusters_to_captions`)
*(Quyết định kỹ thuật của mình sau khi soát reviewer: chạy theo **3 pha toàn trang** thay vì vòng lặp từng caption riêng lẻ, đảm bảo nhãn `FIGURE 8` hay nhãn lề trái không bao giờ chiếm mất cụm của một `FIGURE` khác.)*

- **Pha 1 — Tia dò lên trên cho TẤT CẢ `FIGURE` (Ưu tiên 1):**
  - Mỗi `caption` tìm cụm chưa có chủ nằm phía trên (`C.y1 <= cap.y0 + 6`, gióng thẳng theo X và không bị `prose`, `callout`, `table` hoặc **`FIGURE` khác** chắn tầm nhìn).
  - Nếu có tranh chấp cùng cụm giữa 2 `FIGURE`, ưu tiên nhãn gần nhất theo khoảng cách thẳng đứng `cap.y0 - C.y1` (rồi đến độ lệch tâm ngang).
  - *Kết quả trang 194:* `FIGURE 6` khóa cụm trên-trái; `FIGURE 8` và `FIGURE 9` khóa 2 cụm dưới; `FIGURE 7` không lấy được cụm trên-trái vì bị `FIGURE 6` chắn tầm nhìn và cụm đó đã có chủ.
- **Pha 2 — Tia dò sang phải cho các `FIGURE` lề trái chưa có cụm (Ưu tiên 2):**
  - Áp dụng cho các nhãn lề trái (`cap.x0 < page_w * 0.42`) chưa tìm được cụm ở Pha 1.
  - Tìm cụm chưa có chủ nằm bên phải (`C.x0 >= cap.x1 - 8` và `C.x0 <= cap.x1 + 95`), cùng dải dọc (cho phép đáy cụm **thấp hơn `cap.y0`** như trục `y` của `FIGURE 7` hay `FIGURE 1`), không bị văn bản hoặc `FIGURE` khác chắn ngang. Chọn cụm gần nhất về bên trái (`C_seed`).
  - *Kết quả trang 194:* `FIGURE 7` khóa đúng panel `(a)` (`x = 231.5..330.5`).
- **Pha 3 — Nối chuỗi đa panel (`Multi-Panel Chaining`):**
  - **Nối ngang (panel `(a)(b)(c)`):** Từ `C_seed`, mở rộng sang các cụm chưa có chủ nằm ngang hàng (trùng >= 50% chiều cao, khoảng cách ngang `<= 48 pt`) khi không có văn bản, callout, hoặc `FIGURE` khác chắn giữa. *(Trang 194: `FIGURE 7` nối trọn `(a) -> (b) -> (c)`; `FIGURE 8` không lấn sang `FIGURE 9` vì `C_5` đã thuộc `FIGURE 9` ở Pha 1.)*
  - **Nối dọc:** Nối thêm cụm chưa có chủ nằm **phía trên** (khoảng cách `<= 55 pt` hoặc nối qua nhãn `(a)/(b)`). *(Quyết định kỹ thuật của mình: với cụm nằm **phía dưới** khi đi theo Pha 2 `"right"` như lưới 2x2, chỉ nối xuống dưới nếu có nhãn panel `(a)–(d)` gắn kèm và không có văn bản ngăn cách, để tránh hút nhầm hình bài tập bên dưới.)*

### 4.4 Tầng 4 — Mở rộng nhãn, chặn 4 mép & bọc lề trắng
1. **Nhãn panel `(a)/(b)/(c)`:** Gộp mọi nhãn trong `_collect_panel_labels` nằm ngay dưới (`<= 28 pt`) hoặc trong phạm vi ngang của cụm đồ thị (`[art.x0 - 20, art.x1 + 20]`).
2. **Nhãn trục & chú thích trong hình:** Mở rộng bằng `_expand_for_labels` (khi là hình lề phải `art.x0 >= cap.x1 - 8`, cho phép giữ cả nhãn trục nằm thấp hơn `cap.y0` thay vì cắt cụt ở `cap.y0 - 2`).
3. **Chặn 4 mép theo vật cản:** Chặn `clip` không bao giờ chạm vào `prose`, `callout`, `table` hay chính chữ `FIGURE N` (`cap`).
4. **Render & bọc lề:** Render PNG ở `zoom=2.5` và làm sạch lề trắng qua `vector_bbox_crop.crop_image_file` (đặt `prefer_bottom_band=False` để không bao giờ rớt mất hàng đồ thị trên của hình đa tầng).

### 4.5 Tầng 5 — Cập nhật Manifest & `--debug-overlay`
- `figures_manifest.json` giữ nguyên `"count"` và `"figures"`, bổ sung `"details"` cho từng hình:
  - `"file"`, `"page"`, `"caption_bbox"`, `"clip_bbox"`, và `"probe"` (`"up"`, `"right"`, `"raster_fallback"`, hoặc `"band_fallback"`).
- Thêm tùy chọn `--debug-overlay` trên CLI của `caption_clip_figure_extractor.py` để xuất ảnh trang có vẽ khung đỏ `caption` và khung xanh `clip_bbox`.

---

## 5. Phần để lại cho bước lập kế hoạch & cài đặt
- Tinh chỉnh các hằng số khoảng cách (`10 pt`, `48 pt`, `55 pt`, `95 pt`) và chạy kiểm thử đối chiếu trực quan trên các trang mẫu (`p.188`, `p.194`, `p.221`, và các chương 1–4).
- Giữ cơ chế cache kết quả phân cụm theo từng trang để `_union_drawing_bbox(page, caption)` khi được `remap_chunk_figures.py` hoặc `audit_figures.py` gọi vẫn trả về chính xác cùng `clip_bbox`.
