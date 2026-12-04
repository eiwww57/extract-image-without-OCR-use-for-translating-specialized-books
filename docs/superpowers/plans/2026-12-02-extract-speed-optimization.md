# Kế hoạch Triển khai: Tối ưu hóa Tốc độ Bộ Script Trích xuất (Cách 3)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Tăng tốc toàn bộ bộ script trích xuất và hậu kiểm PDF mà không làm suy giảm chất lượng ảnh (PNG lossless `compress_level=6`) và giữ nguyên 100% chức năng/tương thích ngược.

**Architecture:** Xây dựng module lõi `extract_perf.py` (cung cấp `PageContext`, `LayoutCache` tự vô hiệu hóa trong `.cache/`, và `run_page_tasks` đa tiến trình theo ngưỡng 12 trang), chuyển quy trình render/crop/trim ảnh sang in-memory trên `PIL.Image`, rồi tích hợp vào từng script trích xuất, `audit_figures.py` và `book_pipeline.py`.

**Tech Stack:** Python 3.14, PyMuPDF 2.2, Pillow 13.0, NumPy 2.5, `concurrent.futures`, `unittest`.

**Spec:** [docs/superpowers/specs/2026-12-02-extract-speed-optimization-design.md](file:///c:/Users/admin/Downloads/EPUB/docs/superpowers/specs/2026-12-02-extract-speed-optimization-design.md)

## Global Constraints
- **Bảo toàn ảnh:** Mọi PNG xuất ra dùng `compress_level=6`, không thay đổi `zoom`, `clip_bbox`, `margin` hay `threshold`.
- **Tương thích ngược:** Giữ nguyên toàn bộ chữ ký hàm đang được script khác import (`_build_page_obstacles`, `_union_drawing_bbox`, `_render_clip`, `crop_image_file`, `trim_clipped_body_bands`, `content_page_limit`, v.v.), mọi cờ CLI cũ và cấu trúc JSON manifest.
- **Ngưỡng đa tiến trình:** Mặc định `workers=1` khi `< 12` trang; `min(6, max(2, cpu_count // 2))` khi `>= 12` trang; luôn ghi đè được qua `--workers`.
- **Cache đĩa:** Lưu trong `.cache/extract_layout/` (đã nằm trong `.gitignore`), khóa theo `(abs_path, size, mtime_ns)`, tắt được bằng `--no-cache`.

## Review Focus
- Kết quả khi bật cache và `--no-cache` phải khớp hoàn toàn (cùng tập `figures`/`tables`, cùng `clip_bbox`).
- Kết quả khi chạy `workers=1` và `workers=4` phải khớp hoàn toàn (đặc biệt quy tắc giữ lần xuất hiện đầu tiên cho `fig_id`/`table_id`/`used_xrefs`).
- Ảnh PNG xuất ra từ `_render_clip` in-memory phải có mảng pixel RGB khớp với luồng ghi file cũ.
- `content_page_limit` vẫn trả về đúng chỉ số `1424` trên PDF Stewart (bỏ qua phần tail sau `APPEND_TAIL_MARKER`).
- Toàn bộ 16 test hiện có trong `tests/` phải tiếp tục PASS 100%.

---

### Task 1: Tạo module lõi `extract_perf.py` (`PageContext`, `LayoutCache`, `run_page_tasks`)

**Files:**
- Create: `.agents/skills/extract-book-layout/scripts/extract_perf.py`
- Test: `tests/test_extract_perf.py`

**Interfaces:**
- Produces:
  - `resolve_workers(num_pages: int, workers: int | None = None) -> int`
  - `LayoutCache(pdf_path: str, enabled: bool = True)` với `get_tables(pno, include_cells=False)`, `set_tables(pno, tables_data)`, `get_content_limit()`, `set_content_limit(limit)`
  - `PageContext(page: pymupdf.Page, cache: LayoutCache | None = None)` với `text_dict`, `text_words`, `drawings`, `image_info`, `find_tables(extract_cells=False)`
  - `run_page_tasks(items: list, worker_fn, workers: int) -> list`

- [ ] **Step 1: Viết test thất bại trong `tests/test_extract_perf.py`**
  Kiểm tra `resolve_workers` (ngưỡng 12 trang), `LayoutCache` (hit/miss + tự vô hiệu hóa khi mtime đổi), và `PageContext` (chỉ gọi `page.get_drawings()` / `page.find_tables()` đúng 1 lần dù truy cập nhiều lần; bỏ qua `find_tables()` khi trang không có nét vẽ bảng).
- [ ] **Step 2: Chạy `python -m unittest tests.test_extract_perf -v` xác nhận FAIL**
- [ ] **Step 3: Cài đặt `extract_perf.py`**
- [ ] **Step 4: Chạy lại `python -m unittest tests.test_extract_perf -v` xác nhận PASS**

---

### Task 2: Chuyển xử lý ảnh sang In-Memory trong `vector_bbox_crop.py` và `clipped_text_repair.py`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/vector_bbox_crop.py`
- Modify: `.agents/skills/extract-book-layout/scripts/clipped_text_repair.py`
- Modify: `tests/test_extract_perf.py`

**Interfaces:**
- Consumes: `_ink_mask`, `vector_xy_bbox`, `find_*_body_band_trim`
- Produces:
  - `crop_pil_image(img: Image.Image, margin: int = DEFAULT_MARGIN, threshold: int = DEFAULT_THRESHOLD, prefer_bottom_band: bool = True, margin_left: int | None = None) -> tuple[Image.Image, tuple[int, int, int, int] | None]`
  - `trim_clipped_body_bands_pil(img: Image.Image, image_name: str = "image.png", *, threshold: int = DEFAULT_THRESHOLD, margin: int = DEFAULT_MARGIN, prefer_bottom_band: bool = True) -> tuple[Image.Image, dict]`
  - `render_and_polish_png(page: pymupdf.Page, clip: pymupdf.Rect, out_path: str, zoom: float = 2.5, margin: int = 24, prefer_bottom_band: bool = False) -> None` (có thể đặt trong `extract_perf.py` hoặc gọi từ `vector_bbox_crop` + `clipped_text_repair`, ghi PNG `compress_level=6` duy nhất 1 lần).

- [ ] **Step 1: Viết test so sánh pixel-exact giữa luồng file cũ và luồng in-memory mới (`np.array_equal`)**
- [ ] **Step 2: Chạy test xác nhận FAIL**
- [ ] **Step 3: Cài đặt `crop_pil_image`, `trim_clipped_body_bands_pil` và tối ưu `crop_path_or_dir` đa luồng**
- [ ] **Step 4: Chạy lại test xác nhận PASS**

---

### Task 3: Tối ưu `caption_clip_figure_extractor.py`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Modify: `tests/test_extract_perf.py`

**Interfaces:**
- Consumes: `extract_perf.PageContext`, `LayoutCache`, `run_page_tasks`, `crop_pil_image`, `trim_clipped_body_bands_pil`
- Produces:
  - `extract_caption_clip_figures(..., workers: int | None = None, use_cache: bool = True)`
  - Cờ CLI `--workers`, `--no-cache`

- [ ] **Step 1: Viết test kiểm chứng `workers=1` vs `workers=2`, cache vs `--no-cache` trên trang 188–198**
- [ ] **Step 2: Chạy test xác nhận FAIL**
- [ ] **Step 3: Cập nhật `_build_page_obstacles`, `_collect_artwork_primitives`, `_cluster_rects_2d` (sweep-line `x0`), `_render_clip` (in-memory `compress_level=6`), tái sử dụng `obs`/`panels` cho `_extract_unlabeled_vector_clips`, và chạy đa tiến trình theo trang giữ đúng thứ tự dedupe**
- [ ] **Step 4: Chạy `python -m unittest tests.test_caption_2d_ray_probe tests.test_extract_perf -v` xác nhận PASS**

---

### Task 4: Tối ưu `caption_clip_table_extractor.py` và `words_cluster_table_extractor.py`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_table_extractor.py`
- Modify: `.agents/skills/extract-book-layout/scripts/words_cluster_table_extractor.py`
- Modify: `tests/test_extract_perf.py`

**Interfaces:**
- Consumes: `extract_perf.PageContext`, `LayoutCache`, `run_page_tasks`, in-memory PNG save (`compress_level=6`)
- Produces:
  - `extract_caption_clip_tables(..., workers: int | None = None, use_cache: bool = True)`
  - `extract_words_cluster_tables(..., workers: int | None = None, use_cache: bool = True)`
  - Cờ CLI `--workers`, `--no-cache`

- [ ] **Step 1: Viết test kiểm chứng `workers=1` vs `workers=2` và tái sử dụng cache giữa `table-images` & `tables`**
- [ ] **Step 2: Chạy test xác nhận FAIL**
- [ ] **Step 3: Tích hợp `PageContext`, `LayoutCache`, in-memory `_render_clip`, và đa tiến trình cho cả hai script**
- [ ] **Step 4: Chạy `python -m unittest tests.test_unlabeled_tables tests.test_extract_perf -v` xác nhận PASS**

---

### Task 5: Tối ưu `extract_all_embedded_images.py`, `pdf_text_extractor.py`, `callout_red_box.py`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/extract_all_embedded_images.py`
- Modify: `.agents/skills/extract-book-layout/scripts/pdf_text_extractor.py`
- Modify: `.agents/skills/extract-book-layout/scripts/callout_red_box.py`
- Modify: `tests/test_extract_perf.py`

- [ ] **Step 1: Viết test kiểm chứng đầu ra đồng nhất (`workers=1` vs `workers=2`) cho 3 script trên**
- [ ] **Step 2: Chạy test xác nhận FAIL**
- [ ] **Step 3: Tích hợp in-memory crop/trim (`compress_level=6`) + tái sử dụng `drawings` vào `extract_all_embedded_images.py`; thêm `--workers` cho cả 3 script**
- [ ] **Step 4: Chạy lại test xác nhận PASS**

---

### Task 6: Tối ưu `attach_figures_to_chunks.py`, `remap_chunk_figures.py`, `audit_figures.py`, `verify_translation.py`, `book_pipeline.py`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/attach_figures_to_chunks.py`
- Modify: `.agents/skills/extract-book-layout/scripts/remap_chunk_figures.py`
- Modify: `.agents/skills/verify-book-output/scripts/audit_figures.py`
- Modify: `.agents/skills/verify-book-output/scripts/verify_translation.py`
- Modify: `.agents/skills/verify-book-output/scripts/book_pipeline.py`

- [ ] **Step 1: Viết test kiểm chứng `audit_chapter` (không lặp `find_tables()` theo từng hình) và `verify_pair` in-process**
- [ ] **Step 2: Chạy test xác nhận FAIL**
- [ ] **Step 3: Cache `collect_figure_captions` theo trang trong `attach`/`remap`, cache `obstacles` + thêm `--workers`/`--no-cache` trong `audit_figures.py`, tách `verify_pair` trong `verify_translation.py`, chạy song song text+figure ở `book_pipeline.py prepare` và verify in-process ở `postprocess`**
- [ ] **Step 4: Chạy toàn bộ bộ test (`python -m unittest discover -s tests -v`) + chạy benchmark đo lại tốc độ trước/sau**
