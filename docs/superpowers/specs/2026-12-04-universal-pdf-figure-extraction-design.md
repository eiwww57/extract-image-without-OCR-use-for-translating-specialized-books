# Tài liệu thiết kế: Trích xuất hình PDF đa dòng sách — Render chuẩn màu Native-Zoom (R1), Chú thích O'Reilly Italic & Bố cục tự động theo TOC (S1)

**Ngày:** 2026-12-04  
**Trạng thái:** Đã phê duyệt (cập nhật sau `/grill-me`)  
**Phạm vi:**  
- `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`  
- `.agents/skills/verify-book-output/scripts/book_pipeline.py`  
- Bộ kiểm thử tự động trong `tests/`

---

## 1. Mục tiêu & Lý do (Intent & Why)

Mục tiêu cốt lõi của dự án là xây dựng bộ script trích xuất bố cục **thống nhất, dùng chung cho nhiều dòng sách chuyên ngành** (LaTeX, Pearson/Kurose, Cengage/Stewart, O'Reilly) để tạo nguồn dữ liệu ảnh và văn bản sạch trước khi chuyển sang hệ thống dịch ngoài (SI).

Qua kiểm thử đối chiếu trên toàn bộ 5 cuốn sách PDF trong workspace, phát hiện 3 lỗ hổng cần giải quyết triệt để trong [caption_clip_figure_extractor.py](file:///c:/Users/admin/Downloads/EPUB/.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py):

1. **Lỗi đảo màu âm bản trên ảnh raster hệ màu đặc biệt (`standalone_raster`):** Ảnh `fig_1_26.png` (trang 71 *Kurose*) dùng hệ màu `Separation(DeviceCMYK,Black)` (0 = giấy trắng, 255 = mực đen). Khi bóc raw bytes trực tiếp bằng `doc.extract_image(xref)`, PyMuPDF không áp dụng bảng chuyển màu PDF nên ảnh xuất ra bị âm bản.
2. **Bỏ sót sách O'Reilly dùng chú thích in nghiêng (`MinionPro-It`):** Hai cuốn *Beyond Vibe Coding* (14 hình `Figure X-Y.`) và *DDIA* (90 hình `Figure X-Y.`, bao gồm 1 hình đánh số La Mã `Figure II-1.` ở trang 170) dùng font nghiêng thay vì font đậm hay dấu `:`. Hiện extractor bỏ sót gần hết (0/14 và 5/90), đồng thời 5 ca lọt vào ở DDIA lại là các dòng đuôi câu văn xuôi `MinionPro-Regular` ngắn (như `"Figure 3-8."`, `"Figure II-1."` trang 169).
3. **Sách đánh số hình lặp lại theo từng mục TOC (như *Stewart Calculus*):** Toàn bộ 1.424 trang nội dung của *Stewart* có **1.184 chú thích `FIGURE N`** nhưng chỉ có **26 mã số duy nhất** (`1..26`, tỷ lệ lặp **45,5×**) vì mỗi section đánh số lại từ `1`. Chế độ chạy phẳng (`seen_fids` toàn cục) bỏ sót >97% số hình và buộc phải phụ thuộc vào script sau dịch (`attach_figures_to_chunks.py` / `remap_chunk_figures.py`).

---

## 2. Mục tiêu, Phi mục tiêu & Chống mục tiêu

### Mục tiêu (Goals)
- **Đúng màu 100% ở độ phân giải gốc cho mọi ảnh raster độc lập:** Không bao giờ tạo ảnh âm bản, sai hệ màu CMYK/Separation, mất mặt nạ alpha (`SMask`) hoặc lật ngược góc xoay CTM trên bất kỳ cuốn sách nào.
- **Một extractor duy nhất trích đủ 5 dòng sách chuyên ngành:**
  - *Advanced Calculus Explored* (LaTeX `SFRM1095`): **99/99 hình** (96 `standalone_raster` + 3 vector TikZ).
  - *Computer Networking 8th* (Kurose/Pearson): **270/270 hình + 2 text-figures**, `fig_1_26.png` đúng màu chuẩn.
  - *Beyond Vibe Coding* (O'Reilly): **14/14 hình**.
  - *Designing Data-Intensive Applications* (DDIA/O'Reilly): **90/90 hình** (gồm `Figure II-1.` trang 170), không nhận nhầm dòng văn xuôi `MinionPro-Regular`.
  - *Stewart Calculus* (Cengage, toàn cuốn 1.424 trang nội dung): trích xuất đầy đủ toàn bộ ~**1.184 hình** vào các thư mục con theo mục TOC khớp 1-1 với `raw/<book>/*.md`, bằng 1 lệnh duy nhất `book_pipeline.py figures`.
- **Tương thích ngược hoàn toàn:** Toàn bộ **57/57 unit tests** hiện có đều phải tiếp tục PASS nguyên vẹn; sách có ID duy nhất vẫn xuất cấu trúc phẳng `output/<book>/images/fig_*.png` như cũ.

### Phi mục tiêu (Non-goals)
- Không thay đổi định dạng hoặc cơ chế trích xuất văn bản trong `pdf_text_extractor.py` (ngoài việc tái sử dụng hàm công khai `get_chapter_ranges_from_toc()` và `slugify()`).
- Không dùng mô hình thị giác máy tính (YOLO/VLM) hay OCR bên ngoài.
- Không gỡ bỏ `pdf_figure_extractor.py` hay `attach_figures_to_chunks.py` (giữ tương thích cho các bước hậu kiểm/dịch cũ nếu cần).

### Chống mục tiêu (Anti-goals — coi là thất bại dù lệnh chạy exit 0)
- Bất kỳ ảnh nào bị đảo màu âm bản, mất màu nền, cắt dính dòng công thức/văn bản bên trên hoặc dính chú thích bên dưới.
- Nhận nhầm dòng văn xuôi Regular kết thúc câu như `"Figure II-1."` (trang 169 DDIA) hay `"Figure 3-8."` thành chú thích hình.
- Làm vỡ chế độ `flat` hoặc thay đổi tên file/key trên các sách không lặp ID (Kurose, LaTeX, DDIA, Beyond Vibe Coding).
- Tạo tên thư mục con ở chế độ `per-section` lệch với tên tệp chương `raw/<book>/*.md` khi thư mục `raw/<book>/` đã tồn tại.

---

## 3. Ràng buộc kỹ thuật (Constraints)

- Chạy hoàn toàn offline với `pymupdf`, `Pillow`, `numpy`.
- Phải hoạt động đồng nhất ở cả chế độ đơn tiến trình (`workers=1`) lẫn đa tiến trình (`run_page_tasks` trên Windows `spawn`) với `LayoutCache`.
- Thời gian chạy toàn bộ ~1.424 trang *Stewart* giữ mức hợp lý nhờ pre-scan nhẹ + song song đa tiến trình theo trang và giữ nguyên cache.

---

## 4. Các phương án đã cân nhắc (Approaches)

### 4.1. Xử lý ảnh raster độc lập (`standalone_raster`)

| Phương án | Mô tả | Đánh đổi | Kết luận |
|---|---|---|---|
| **R1 — Adaptive Native-Zoom Render** | Khóa cứng `clip = im_rect` (không mở rộng nhãn/padding), render bằng `page.get_pixmap()` với `zoom = clamp(im_w / im_rect.width, base_zoom, 5.0)` rồi gọt viền trắng. | Chậm hơn bóc raw byte ~2–3s / 100 hình, nhưng **an toàn màu 100%** với `Separation`, `CMYK`, `ICC`, `SMask`, phép xoay PDF và độ phân giải ngang ảnh gốc. | **Đã chọn** |
| **R2 — Bóc raw byte cho `DeviceRGB` + fallback render** | Chỉ gọi `doc.extract_image(xref)` khi `cs-name == "DeviceRGB"` & `smask == 0`, còn lại render. | Nhanh hơn đôi chút trên ảnh RGB thuần, nhưng vẫn tiềm ẩn rủi ro nếu ảnh RGB có phép xoay/lật trong ma trận trang (CTM) hoặc `/Decode` đảo. | Không chọn |

### 4.2. Hỗ trợ O'Reilly + sách đánh số lặp theo mục TOC

| Phương án | Mô tả | Đánh đổi | Kết luận |
|---|---|---|---|
| **S1 — Một extractor thống nhất với `--layout auto\|flat\|per-section`** | Mở rộng nhận diện chú thích O'Reilly Italic + số La Mã trong `caption_clip_figure_extractor.py`; thêm `--layout auto\|flat\|per-section` (mặc định `auto`) tự nhận diện sách lặp ID theo mục TOC và chia thư mục con khớp 1-1 với `raw/<book>/`. | Chạy độc lập bằng đúng 1 lệnh `book_pipeline.py figures` cho mọi cuốn sách trước khi đưa sang SI; giữ nguyên `flat` cho 4 cuốn ID duy nhất; tương thích sẵn với cấu trúc thư mục chương của Stewart. | **Đã chọn** |
| **S2 — Đẩy sách lặp ID qua `remap_chunk_figures.py`** | Giữ `caption_clip_figure_extractor.py` chỉ chạy `flat`. | Phụ thuộc bước dịch và tách chunk (`output/<book>/chunks/*.md`), không phù hợp nhu cầu trích xuất trước khi chuyển sang SI. | Loại |

---

## 5. Thiết kế chi tiết (Phương án R1 + S1)

### 5.1. Thành phần 1 (R1): Adaptive Native-Zoom Render cho `standalone_raster`

1. Trong `_find_standalone_raster_for_art(page, art_rect, caption, panel_labels)`:
   - Thay vì trả về `(xref, im_rect)`, trả về `(xref, im_rect, native_w, native_h)` lấy từ `im["width"]`, `im["height"]`.
2. Hàm render chuyên biệt `_render_standalone_raster_png(page, im_rect, native_w, native_h, out_png, base_zoom=2.5, max_zoom=5.0)`:
   - Tính hệ số zoom thích ứng theo mật độ điểm ảnh gốc của hình trên trang:
     - `zx = native_w / max(im_rect.width, 1.0)`
     - `zy = native_h / max(im_rect.height, 1.0)`
     - `eff_zoom = min(max_zoom, max(base_zoom, zx, zy))`
   - Co nhẹ biên `im_rect` vào trong `0.25pt` mỗi cạnh (nếu kích thước sau co còn `>= 20pt`) để tránh nội suy viền nền của phần tử kề bên ngoài ảnh.
   - Gọi `render_and_polish_png(page, tight_rect, out_png, zoom=eff_zoom, margin=DEFAULT_MARGIN, prefer_bottom_band=False, run_trim_repair=False, compress_level=DEFAULT_PNG_COMPRESS_LEVEL)`.
   - Ghi nhận `"probe": "standalone_raster"` và `"clip_bbox": [round(v, 2) for v in im_rect]` trong manifest (thay thế hoàn toàn `_save_standalone_raster_png` dùng `doc.extract_image`).
3. **Kiểm chứng trên 2 ca thực tế:**
   - *Kurose* p.71 (`fig_1_26.png`, `Separation(DeviceCMYK,Black)`): `page.get_pixmap()` áp dụng chuẩn hệ màu Separation → hết âm bản 100%, giữ trọn khung ảnh sắc nét.
   - *Advanced Calculus Explored* p.41 (`fig_1_5.png`, `1860×1178` trên `324×205pt` → `zx ≈ 5.74` → cap `eff_zoom = 5.0` → ảnh ~`1668×1074px` + margin 24px): vẫn siêu nét `> 1500px`, sạch 100% dòng công thức trên/dưới.

---

### 5.2. Thành phần 2 (S1-A): Nhận diện chú thích O'Reilly Italic & Số La Mã, loại trừ đuôi câu văn xuôi

1. **Mở rộng regex bắt đầu chú thích `_CAPTION_START_RE`:**
   - Hỗ trợ cả số Ả Rập (`1`, `1.2`, `1-2`) lẫn số La Mã kèm gạch ngang (`I-1`, `II-1`, `III-2`):
     ```python
     _CAPTION_START_RE = re.compile(
         r"(?i)^FIGURE\s+(?:(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+))?|([IVX]+)\s*[-–]\s*(\d+))(?=\s|$|[.:]|[\u2002\u2003])"
     )
     ```
   - Yêu cầu số La Mã **bắt buộc đi kèm `-<số>`** để không bao giờ khớp nhầm chữ cái `"I"` đứng lẻ.
   - Hàm `fig_id()` bảo toàn chữ hoa cho số La Mã (`"II"`, `"1"` → `"II_1"` → `fig_II_1.png`).
2. **Nhận diện chú thích in nghiêng O'Reilly trong `_is_structured_figure_caption()`:**
   - Thêm pattern `_ITALIC_FONT_RE = re.compile(r"It(?:alic)?|Oblique", re.I)` và `_DOT_CAPTION_SEP_RE = re.compile(r"^\s*\.\s+\S")`.
   - Nếu `first_font` khớp `_ITALIC_FONT_RE` **và** phần đuôi `norm[m.end():]` khớp `_DOT_CAPTION_SEP_RE` (ví dụ `Figure 1-1. One possible architecture...`, `Figure II-1. A database split...`, có chữ mô tả theo sau dấu chấm) → trả về `True` (structured caption).
   - Bảo vệ chống false positive: dòng văn xuôi O'Reilly dùng `MinionPro-Regular` (không Italic) sẽ **không** đi qua nhánh này.
3. **Chặn đuôi câu văn xuôi ngắn kiểu `"Figure 3-8."` / `"Figure II-1."` ở nhánh non-structured:**
   - Trong `find_figure_captions_on_page()` (nhánh `else` khi `not is_structured`):
     - Nếu `norm` kết thúc bằng dấu `.` ngay sau số hiệu (tức `rest == ""` và `norm.rstrip().endswith(".")`) **và** font của dòng trùng với `body_family` của sách (như `MinionPro-Regular` trong DDIA, không phải Bold/Myriad/Italic/Caption) → bỏ qua vì đây là kết thúc câu văn xuôi (ví dụ `"...as shown in\nFigure II-1."`), không phải nhãn hình!
     - Lưu ý: Stewart dùng `MyriadPro-Bold` (`is_myriad = True`) và không có dấu chấm cuối `"FIGURE 1"` nên hoàn toàn không bị ảnh hưởng.

---

### 5.3. Thành phần 3 (S1-B): Chế độ `--layout auto|flat|per-section` & Đồng bộ thư mục TOC

1. **Tham số mới:**
   - `caption_clip_figure_extractor.py`:
     - `--layout {auto,flat,per-section}` (mặc định: `auto`).
     - `--raw-dir <path>` (tùy chọn): thư mục `raw/<book>/` đã trích xuất văn bản; khi có sẵn, dùng để ánh xạ khớp 1-1 tên thư mục con với tên tệp `.md`.
   - `book_pipeline.py figures`:
     - Thêm cờ `--layout {auto,flat,per-section}` (mặc định `auto`) và tự động truyền `--raw-dir raw/<book>` nếu thư mục `raw/<book>/` tồn tại.

2. **Quy tắc tự động phát hiện chế độ (`layout == "auto"`):**
   - Trong bước pre-scan tất cả chú thích trên `[page_start, end)`:
     - Xây dựng ánh xạ trang → `section_key` từ TOC (nếu PDF có TOC hợp lệ sinh ra `>= 2` section).
     - Đếm số lần lặp mã `fid` **trên các section khác nhau** (`cross_section_dups`: số `fid` xuất hiện ở `>= 2` section khác nhau) và `dup_ratio = total_caps / max(1, unique_fids)`.
     - Kích hoạt `per-section` khi: có TOC hợp lệ (`>= 2` sections) **và** (`dup_ratio >= 1.5` hoặc `cross_section_dups >= 3`).
     - Ngược lại dùng `flat`.
   - **Kiểm chứng trên cả 5 cuốn sách:**
     - *Advanced Calculus Explored*: `dup_ratio = 1.0`, `cross_section_dups = 0` → **`flat`**.
     - *Beyond Vibe Coding*: `dup_ratio = 1.0`, `cross_section_dups = 0` → **`flat`**.
     - *DDIA*: `dup_ratio = 1.0`, `cross_section_dups = 0` → **`flat`**.
     - *Kurose*: `dup_ratio = 1.02`, số lặp hiếm `< 3` → **`flat`** (giữ nguyên 100%).
     - *Stewart Calculus*: `dup_ratio = 45.54`, `cross_section_dups = 23` → **`per-section`** (tự động!).

3. **Ánh xạ trang → `section_key` khớp 1-1 với `raw/<book>/` *(quyết định thiết kế)*:**
   - Bước 1: Dùng `pdf_text_extractor.get_chapter_ranges_from_toc(doc)` để lấy danh sách `(title, start_p, end_p)` và lọc các mục bìa theo mặc định (`skip_front_matter`) giống `prepare`.
   - Bước 2: Nếu `--raw-dir` tồn tại và chứa các tệp `*.md`:
     - Khớp từng `(title, start_p, end_p)` với tệp `<NN>_<slug>.md` tương ứng trong `raw_dir` (theo slug chuẩn hóa của `title`, giữ nguyên tiền tố số thứ tự `<NN>` của file `.md` thật trên đĩa — ví dụ `09_11_Four_Ways_to_Represent_a_Function`).
   - Bước 3: Nếu chưa có `raw_dir` (người dùng chạy `figures` độc lập trước `prepare`):
     - Sinh `section_key = f"{idx:02d}_{slugify(title)}"` theo đúng quy ước của `pdf_text_extractor.py`.
   - Với trang nằm ngoài mọi dải TOC (nếu có): gán `section_key = "00_Front_Matter"` hoặc `"99_Back_Matter"`.

4. **Chống trùng ID trong chế độ `per-section` & cấu trúc `figures_manifest.json`:**
   - Trong `per-section`, theo dõi các `fid` đã xuất **theo từng `section_key`**.
   - **Xử lý trùng mã trong cùng `section_key` (ví dụ 62 hình thật thuộc `APPLIED PROJECT` / `PROBLEMS PLUS` cuối chương trong *Stewart* không có mục TOC riêng):**
     - Lần xuất hiện đầu tiên trong `section_key` giữ tên chuẩn đẹp `<section_key>/fig_<fid>.png` và khóa `"<section_key>/<fid>"`.
     - Lần xuất hiện thứ 2 trở đi trên một trang khác trong cùng `section_key` **vẫn được trích đầy đủ** với hậu tố số trang `<section_key>/fig_<fid>__p<XXXX>.png` và khóa `"<section_key>/<fid>__p<XXXX>"` (chỉ dedupe nếu trùng trên **cùng 1 trang**).
   - **Tách bạch `book_pipeline.py prepare` cho PDF:**
     - `book_pipeline.py prepare` cho `.pdf` chỉ chạy `pdf_text_extractor.py` (gỡ bỏ `pdf_figure_extractor.py` lỗi thời khỏi `prepare`); mọi tác vụ trích hình PDF đều đi thống nhất qua `book_pipeline.py figures --layout auto`.
   - Schema `figures_manifest.json`:
     - Chế độ `flat`: giữ nguyên cấu trúc cũ + thêm `"layout": "flat"` (hoàn toàn tương thích ngược với mọi code đọc `manifest["figures"]` và `manifest["details"]`).
     - Chế độ `per-section`:
       ```json
       {
         "layout": "per-section",
         "count": 1184,
         "figures": {
           "09_11_Four_Ways_to_Represent_a_Function/1": "09_11_Four_Ways_to_Represent_a_Function/fig_1.png"
         },
         "details": {
           "09_11_Four_Ways_to_Represent_a_Function/1": {
             "file": "09_11_Four_Ways_to_Represent_a_Function/fig_1.png",
             "section": "09_11_Four_Ways_to_Represent_a_Function",
             "fig_id": "1",
             "page": 43,
             "caption_bbox": [...],
             "clip_bbox": [...],
             "probe": "up"
           }
         }
       }
       ```
   - Khi chạy với `--include-unlabeled` trong chế độ `per-section`, các hình không nhãn cũng lưu vào `<section_key>/vec_pXXXX_iNNN.png` để thư mục từng chương hoàn chỉnh 100%.

---

## 6. Những điểm do Builder tự quyết khi lập kế hoạch & triển khai

- Hằng số giới hạn `max_zoom = 5.0` và co viền `0.25pt` khi render `standalone_raster` (điều chỉnh nhẹ nếu thực nghiệm thấy viền pixel thừa).
- Vị trí đóng gói hàm ánh xạ TOC (tái sử dụng import trực tiếp từ `pdf_text_extractor` có fallback an toàn nếu chạy rời).
- Tổ chức test mới (tạo `tests/test_universal_figure_extraction.py` kiểm thử cả O'Reilly, Kurose màu p.71, và Stewart `per-section`).

---

## 7. Tiêu chí nghiệm thu & Kiểm thử trên cả 5 cuốn sách

1. **Toàn bộ unit tests cũ & mới PASS 100%:**
   - 57 tests hiện có + bộ test mới cho:
     - *Kurose* p.71 (`fig_1_26.png`): xác minh pixel không bị âm bản (độ sáng trung bình / góc ảnh khớp màu đúng, không đảo đen–trắng).
     - *Beyond Vibe Coding*: phát hiện & trích đủ **14/14** hình.
     - *DDIA*: phát hiện & trích đủ **90/90** hình (gồm `II_1` ở trang 170), **0** false positive ở trang 169 (`Figure II-1.` Regular) và `"Figure 3-8."`.
     - *Stewart Calculus*: tự động kích hoạt `per-section`, trích xuất đúng nhiều section liên tiếp (ví dụ p.180–230 ra đủ **32 hình** thay vì 10, đúng tên thư mục `raw/stewart-calculus-metric/`), và chạy kiểm thử toàn bộ 1.424 trang nội dung.
     - *Advanced Calculus Explored*: giữ nguyên `flat`, **99/99 hình** (96 `standalone_raster` nét > 1500px + 3 TikZ).
2. **Kiểm tra trực quan (Visual Spot-Check):**
   - Mở xem `fig_1_26.png` (Kurose p.71), mẫu ảnh DDIA (`fig_1_1.png`, `fig_II_1.png`), mẫu ảnh Beyond Vibe Coding (`fig_1_1.png`), mẫu ảnh Stewart nhiều section khác nhau, và `fig_1_5.png` (Advanced Calculus Explored) sau khi đổi sang R1.
