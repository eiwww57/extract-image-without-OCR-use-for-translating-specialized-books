# Universal PDF Figure Extraction Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Nâng cấp `caption_clip_figure_extractor.py` và `book_pipeline.py` để trích xuất ảnh chuẩn màu (R1), nhận diện đầy đủ sách O'Reilly in nghiêng + số La Mã, và tự động chia thư mục theo mục lục TOC cho sách đánh số lặp như Stewart (S1) — thống nhất toàn bộ 5 dòng sách chuyên ngành trong một extractor duy nhất.

**Architecture:** Thay thế bước bóc raw byte `doc.extract_image` của `standalone_raster` bằng render khít `im_rect` ở zoom thích ứng theo độ phân giải gốc (`_render_standalone_raster_png`); mở rộng `_CAPTION_START_RE`, `_is_structured_figure_caption` và nhánh lọc đuôi câu Regular trong `find_figure_captions_on_page` để bắt trọn O'Reilly Italic & số La Mã; bổ sung bộ ánh xạ trang→`section_key` (khớp 1-1 `raw/<book>/*.md` hoặc TOC) và chế độ `--layout auto|flat|per-section` xuyên suốt cả luồng đơn tiến trình, đa tiến trình và manifest.

**Tech Stack:** Python 3, `PyMuPDF (pymupdf)`, `Pillow`, `numpy`, `unittest`.

**Spec:** [2026-12-04-universal-pdf-figure-extraction-design.md](file:///c:/Users/admin/Downloads/EPUB/docs/superpowers/specs/2026-12-04-universal-pdf-figure-extraction-design.md)

## Global Constraints

- Chạy hoàn toàn offline với `pymupdf`, `Pillow`, `numpy`.
- Bảo toàn 100% toàn bộ **57/57 unit tests** hiện có (`tests/test_caption_2d_ray_probe.py`, `tests/test_extract_perf.py`, `tests/test_kurose_captions.py`, `tests/test_latex_book_extraction.py`, `tests/test_unlabeled_tables.py`).
- Giữ nguyên kiểu trả về `dict[str, str]` của `extract_caption_clip_figures(...)` và hành vi `flat` mặc định cho các sách có mã hình duy nhất (Kurose, LaTeX, DDIA, Beyond Vibe Coding).
- Hoạt động đồng nhất giữa `workers=1` và đa tiến trình (`run_page_tasks` trên Windows `spawn`) với `LayoutCache`.
- Không sửa `pdf_text_extractor.py` (chỉ tái sử dụng `get_chapter_ranges_from_toc` và `slugify` qua import an toàn).

## Review Focus

1. **Ảnh raster hệ màu `Separation(DeviceCMYK,Black)` / CMYK / SMask** (*Kurose* p.71 `fig_1_26.png`): render qua R1 phải giữ đúng độ sáng/màu chuẩn (không âm bản), trong khi ảnh độ phân giải cao (*Advanced Calculus Explored* p.41 `fig_1_5.png`) vẫn đạt chiều rộng `>= 1500px` và không dính chữ trên/dưới.
2. **Đuôi câu văn xuôi ngắn dùng font thân bài Regular kết thúc bằng dấu `.`** (*DDIA* p.169 `"Figure II-1."` và `"Figure 3-8."`): phải bị loại ở `find_figure_captions_on_page()`, còn `"Figure II-1. A database..."` font `MinionPro-It` p.170 phải được phát hiện.
3. **Chữ cái La Mã đứng lẻ không kèm gạch ngang** (ví dụ `"Figure I"` hay câu bắt đầu bằng `I`): `_CAPTION_START_RE` chỉ nhận số La Mã khi có `-<số>` (`I-1`, `II-1`), không khớp nhầm chữ cái lẻ.
4. **Sách chạy `--layout auto` khi không có `raw_dir` hoặc không có TOC:** khi không có `raw_dir`, `per-section` vẫn tạo tên thư mục hợp lệ theo TOC; khi PDF không có TOC (`< 2` mục), `auto` phải hạ an toàn về `flat` mà không ném lỗi.
5. **Tương đương `workers=1` vs `workers=2` ở chế độ `per-section` trên Windows `spawn`:** tạo thư mục con đồng thời không gây lỗi race-condition và trả về tập khóa/tệp hoàn toàn giống nhau.

---

### Task 1: Thay thế bóc raw byte bằng Adaptive Native-Zoom Render (R1) cho `standalone_raster`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:1953-2037, 2205-2235, 2540-2600, 2670-2735, 2935-2970`
- Test: `tests/test_universal_figure_extraction.py` (Create)

**Interfaces:**
- Produces:
  - `_find_standalone_raster_for_art(page: pymupdf.Page, art_rect: pymupdf.Rect, caption: pymupdf.Rect, panel_labels: list[tuple[pymupdf.Rect, str]]) -> tuple[int, pymupdf.Rect, int, int] | None` (trả về `(xref, im_rect, native_w, native_h)`)
  - `_render_standalone_raster_png(page: pymupdf.Page, im_rect: pymupdf.Rect, native_w: int, native_h: int, out_png: str, base_zoom: float = 2.5, max_zoom: float = 5.0) -> None`
  - `ctx.get_extra("standalone_rasters")` lưu `dict[str, tuple[int, pymupdf.Rect, int, int]]`

- [ ] **Step 1: Viết test thất bại (RED) trong `tests/test_universal_figure_extraction.py`**

Tạo `TestStandaloneRasterColorSafety` kiểm tra:
- Trích *Kurose* p.71 (`page_start=70, page_end=71`, `fig_1_26.png`): `details["1_26"]["probe"] == "standalone_raster"` và kiểm chứng không bị âm bản bằng cách so sánh tương quan độ sáng (mean absolute difference `< 25` trên ảnh resize `64×64` grayscale) với ảnh chuẩn render trực tiếp từ `page.get_pixmap(clip=im_rect, alpha=False)` (hiện tại ảnh âm bản sẽ lệch `> 90`).
- Trích *Advanced Calculus Explored* p.41 (`fig_1_5.png`): `details["1_5"]["probe"] == "standalone_raster"`, chiều rộng PNG đầu ra `>= 1500` và không dính text phía trên (`clip_bbox[1] >= 170.0`).

- [ ] **Step 2: Chạy test xác nhận RED**

Run: `python -m unittest tests.test_universal_figure_extraction.TestStandaloneRasterColorSafety -v`  
Expected: FAIL trên ca *Kurose* p.71 (do ảnh hiện tại bị đảo màu âm bản từ `doc.extract_image`).

- [ ] **Step 3: Cài đặt R1 trong `caption_clip_figure_extractor.py`**

- Trong `_find_standalone_raster_for_art(...)`: lưu thêm `(xref, ir, int(im["width"]), int(im["height"]))` và trả về 4-tuple.
- Thay `_save_standalone_raster_png(doc, xref, out_png)` bằng `_render_standalone_raster_png(page, im_rect, native_w, native_h, out_png, base_zoom=2.5, max_zoom=5.0)`:
  - Tính `eff_zoom = min(max_zoom, max(base_zoom, native_w / max(im_rect.width, 1.0), native_h / max(im_rect.height, 1.0)))`.
  - Co nhẹ biên vào trong `0.25pt` mỗi cạnh khi `im_rect.width >= 20.5 and im_rect.height >= 20.5` để tránh nội suy viền ngoài ảnh.
  - Gọi `render_and_polish_png(page, tight_rect, out_png, zoom=eff_zoom, margin=DEFAULT_MARGIN, prefer_bottom_band=False, run_trim_repair=False, compress_level=DEFAULT_PNG_COMPRESS_LEVEL)`.
- Cập nhật cả 2 nơi gọi trong `_process_figure_page_batch` và `extract_caption_clip_figures` dùng `_render_standalone_raster_png(...)` và gán `probe_mode = "standalone_raster"`.

- [ ] **Step 4: Chạy test xác nhận GREEN & không hồi quy**

Run: `python -m unittest tests.test_universal_figure_extraction.TestStandaloneRasterColorSafety tests.test_latex_book_extraction tests.test_kurose_captions -v`  
Expected: PASS toàn bộ.

---

### Task 2: Nhận diện chú thích O'Reilly Italic & số La Mã, chặn đuôi câu văn xuôi Regular (S1-A)

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:252-375`
- Test: `tests/test_universal_figure_extraction.py`

**Interfaces:**
- Consumes: `get_book_typography_profile(doc)` và `_font_base_family(font_name)` có sẵn trong `caption_clip_figure_extractor.py`.
- Produces:
  - `fig_id(ch: str, sub: str | None) -> str` bảo toàn chữ hoa số La Mã (`"II"`, `"1"` → `"II_1"`).
  - `find_figure_captions_on_page(page)` nhận diện đúng toàn bộ chú thích in nghiêng O'Reilly (gồm số La Mã `I-1`, `II-1`) và loại bỏ đuôi câu văn xuôi ngắn dùng font thân bài Regular.

- [ ] **Step 1: Viết test thất bại (RED) trong `tests/test_universal_figure_extraction.py`**

Thêm `TestOReillyItalicCaptions` kiểm tra:
- *Beyond Vibe Coding*: quét toàn cuốn qua `find_figure_captions_on_page`, xác minh phát hiện đủ `14` chú thích duy nhất (bao gồm `"1_1"`, `"1_2"`, `"2_2"`, `"3_1"`) và `extract_caption_clip_figures` trích đủ `14` hình.
- *DDIA*:
  - Trang 169 (`doc[168]`): `"II_1"` **KHÔNG** nằm trong `find_figure_captions_on_page(doc[168])` (đuôi câu Regular `"Figure II-1."`).
  - Trang 170 (`doc[169]`): `"II_1"` **CÓ** trong `find_figure_captions_on_page(doc[169])` (`MinionPro-It`).
  - Toàn cuốn đến `content_page_limit`: phát hiện đúng **90** chú thích duy nhất, 0 false positive từ dòng Regular `"Figure 3-8."`.
- Unit test tổng hợp (in-memory PDF bằng `pymupdf.open()`): xác nhận `"Figure I shows..."` (chữ La Mã lẻ không gạch ngang) không khớp `_CAPTION_START_RE`, còn `"Figure II-1. Architecture"` in nghiêng khớp `"II_1"`.

- [ ] **Step 2: Chạy test xác nhận RED**

Run: `python -m unittest tests.test_universal_figure_extraction.TestOReillyItalicCaptions -v`  
Expected: FAIL (Beyond Vibe Coding ra 0/14, DDIA ra 5/90 và dính trang 169).

- [ ] **Step 3: Cài đặt S1-A trong `caption_clip_figure_extractor.py`**

- Cập nhật `_CAPTION_START_RE`:
  ```python
  _CAPTION_START_RE = re.compile(
      r"(?i)^FIGURE\s+(?:(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+))?|([IVX]+)\s*[-–]\s*(\d+))(?=\s|$|[.:]|[\u2002\u2003])"
  )
  ```
- Bổ sung `_ITALIC_FONT_RE = re.compile(r"It(?:alic)?|Oblique", re.I)` và `_DOT_CAPTION_SEP_RE = re.compile(r"^\s*\.\s+\S")`.
- Trong `_is_structured_figure_caption(spans, norm, m)`:
  - Nếu `first_font` khớp `_ITALIC_FONT_RE` và `tail` khớp `_DOT_CAPTION_SEP_RE` → trả về `True`.
- Trong `find_figure_captions_on_page(page)`:
  - Trích `ch = m.group(1) or m.group(3).upper()` và `sub = m.group(2) or m.group(4)` để truyền vào `fig_id(ch, sub)`.
  - Ở nhánh `else` (`not is_structured`): lấy `profile = get_book_typography_profile(page.parent)`; nếu `rest == ""` và `norm.rstrip().endswith(".")` và `not is_bold` và `not _ITALIC_FONT_RE.search(fonts)` và `profile.body_family` trùng `_font_base_family(spans[0].get("font", ""))` → `continue` (loại đuôi câu văn xuôi như `"Figure 3-8."`, `"Figure II-1."`).

- [ ] **Step 4: Chạy test xác nhận GREEN & kiểm tra không hồi quy**

Run: `python -m unittest tests.test_universal_figure_extraction.TestOReillyItalicCaptions tests.test_kurose_captions tests.test_caption_2d_ray_probe -v`  
Expected: PASS toàn bộ.

---

### Task 3: Chế độ `--layout auto|flat|per-section`, đồng bộ thư mục TOC & CLI `book_pipeline.py` (S1-B)

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:2600-3196`
- Modify: `.agents/skills/verify-book-output/scripts/book_pipeline.py:102-121, 315-335, 494-515`
- Test: `tests/test_universal_figure_extraction.py`

**Interfaces:**
- Consumes: `pdf_text_extractor.get_chapter_ranges_from_toc(doc)` và `pdf_text_extractor.slugify(title)` (import lazy an toàn); `_render_standalone_raster_png` từ Task 1; `find_figure_captions_on_page` từ Task 2.
- Produces:
  - `build_page_section_map(doc: pymupdf.Document, raw_dir: str | None = None) -> dict[int, str]` (ánh xạ 0-based page index → `section_key` khớp 1-1 với tệp `*.md` trong `raw_dir` nếu có, hoặc `f"{idx:02d}_{slugify(title)}"` từ TOC; trả về `{}` nếu PDF có `< 2` mục TOC).
  - `resolve_figure_layout(scanned_caps: list[tuple[int, dict[str, pymupdf.Rect]]], page_sections: dict[int, str], requested_layout: str = "auto") -> str` (trả về `"flat"` hoặc `"per-section"`).
  - `extract_caption_clip_figures(..., layout: str = "auto", raw_dir: str | None = None, layout_out: dict[str, str] | None = None) -> dict[str, str]`
  - `write_manifest(images_dir, extracted, details=None, text_figures=None, layout: str | None = None) -> None`
  - CLI flags mới: `--layout {auto,flat,per-section}` và `--raw-dir` trong `caption_clip_figure_extractor.py`; `--layout {auto,flat,per-section}` trong `book_pipeline.py figures` (tự động truyền `--raw-dir raw/<book>` khi tồn tại).

- [ ] **Step 1: Viết test thất bại (RED) trong `tests/test_universal_figure_extraction.py`**

Thêm `TestAutoPerSectionLayout` kiểm tra:
- `build_page_section_map` trên *Stewart* với `raw_dir="raw/stewart-calculus-metric"` ánh xạ đúng trang 42 (0-based, Section 1.1) → `"09_11_Four_Ways_to_Represent_a_Function"`, và khi `raw_dir=None` vẫn tạo `section_key` hợp lệ chứa `"11_Four_Ways_to_Represent_a_Function"`.
- `resolve_figure_layout` trên PDF không có TOC (`page_sections={}`) với `requested_layout="auto"` hạ an toàn về `"flat"`.
- Chạy `extract_caption_clip_figures` trên *Stewart* `page_start=180, page_end=230` với `layout="auto"` và `raw_dir="raw/stewart-calculus-metric"`:
  - `layout_out["layout"] == "per-section"`.
  - Trích đủ `>= 30` hình (so với 10 ở chế độ phẳng cũ), mỗi file nằm đúng trong `<tmp>/<section_key>/fig_<fid>.png`, và mọi bản ghi trong `details` đều có trường `"section"` & `"fig_id"`.
- Kiểm tra giữ đủ hình trùng mã trong cùng 1 section trên *Stewart* trang 470–482 (`52_61_Areas_between_Curves`, chứa `APPLIED PROJECT: The Gini Index` ở trang 480): có cả `.../fig_1.png` (trang 471) lẫn `.../fig_1__p0480.png` (trang 480) — không mất hình thật.
- Tương đương đa tiến trình trên *Stewart* `page_start=180, page_end=230` (`workers=1` vs `workers=2` với `layout="per-section"`): cùng tập khóa, cùng số lượng hình, không lỗi tạo thư mục đồng thời.
- Xác nhận `layout="auto"` vẫn chọn `"flat"` trên *Advanced Calculus Explored* và *Beyond Vibe Coding*.
- Xác nhận `book_pipeline.py figures --help` hiển thị `--layout`, và `book_pipeline.py cmd_prepare` cho `.pdf` chỉ chạy `pdf_text_extractor.py` (không gọi `pdf_figure_extractor.py`).

- [ ] **Step 2: Chạy test xác nhận RED**

Run: `python -m unittest tests.test_universal_figure_extraction.TestAutoPerSectionLayout -v`  
Expected: FAIL (`AttributeError: module ... has no attribute 'build_page_section_map'`).

- [ ] **Step 3: Cài đặt S1-B trong `caption_clip_figure_extractor.py` và `book_pipeline.py`**

- Viết `build_page_section_map(doc, raw_dir=None)`:
  - Lấy `ranges = get_chapter_ranges_from_toc(doc)` (lọc bỏ front matter `cover`, `copyright`, `table of contents`, `colophon` giống mặc định của `pdf_text_extractor.py`; nếu `< 2` mục thì trả `{}`).
  - Nếu `raw_dir` tồn tại, liệt kê các tệp `*.md` (trừ `*_VI.md`), lập bảng tra `slug_without_prefix -> stem` (bỏ tiền tố `^\d+_`) để khớp 1-1 `title` TOC sang đúng tên tệp trên đĩa; mục nào không khớp dùng `f"{idx:02d}_{slugify(title)}"`.
  - Điền `page_map[pno] = section_key` cho mọi `pno` trong `[start_p, end_p)`; trang nằm trước mục đầu gán `"00_Front_Matter"`, trang nằm sau mục cuối gán `"99_Back_Matter"`.
- Viết `resolve_figure_layout(scanned_caps, page_sections, requested_layout="auto")`:
  - Nếu `requested_layout == "flat"`: trả `"flat"`.
  - Nếu không có `page_sections` (`len(set(page_sections.values())) < 2`): trả `"flat"`.
  - Nếu `requested_layout == "per-section"`: trả `"per-section"`.
  - Với `"auto"`: tính `total_caps`, `unique_fids`, và `cross_section_dups` (số `fid` xuất hiện ở `>= 2` `section_key` khác nhau). Trả `"per-section"` nếu `dup_ratio >= 1.5` hoặc `cross_section_dups >= 3`; ngược lại `"flat"`.
- Cập nhật `extract_caption_clip_figures`, `_process_figure_page_batch`, `_resolve_caption_fallback`:
  - Pre-scan 1 lượt `scanned_caps = [(pno, find_figure_captions_on_page(doc[pno])) ...]`, xác định `effective_layout`, ghi vào `layout_out["layout"]` nếu được truyền.
  - Khi `effective_layout == "per-section"`: theo dõi `seen_in_section: set[tuple[str, str]]`. Lần đầu gặp `(section_key, fid)` gán `file_stem = f"fig_{fid}"` và `item_id = fid.replace(".", "-")`; nếu đã gặp `(section_key, fid)` ở trang trước đó trong cùng section, gán `file_stem = f"fig_{fid}__p{pno + 1:04d}"` và `item_id = f"{fid.replace('.', '-')}__p{pno + 1:04d}"` (giữ đủ toàn bộ 62 hình `APPLIED PROJECT` / `PROBLEMS PLUS`!). Truyền `(pno, section_key, owned_with_stems)` vào `work_jobs`.
  - Trong cả single-process, worker batch và fallback: nếu `section_key` khác `None`, lưu vào `os.path.join(images_dir, section_key, f"{file_stem}.{ext}")` (`os.makedirs(..., exist_ok=True)`), dùng `rel_file = f"{section_key}/{file_stem}.{ext}"`, khóa `f"{section_key}/{item_id}"`, và thêm `"section": section_key`, `"fig_id": fid.replace(".", "-")` vào `detail`. Tương tự cho `vec_pXXXX_iNNN.png` khi `include_unlabeled=True`.
- Cập nhật `write_manifest(...)` thêm tham số tùy chọn `layout: str | None = None` (chỉ ghi `"layout": layout` khi được truyền, và `main()` truyền `layout=layout_out.get("layout", "flat")`).
- Cập nhật `main()` trong `caption_clip_figure_extractor.py` thêm `--layout` và `--raw-dir`.
- Cập nhật `book_pipeline.py`:
  - `cmd_prepare` nhánh `.pdf`: chỉ chạy `pdf_text_extractor.py` (gỡ bỏ `pdf_figure_extractor.py` cũ).
  - `cmd_figures` và `p_fig`: thêm `--layout {auto,flat,per-section}` (mặc định `auto`) và tự động truyền `--raw-dir raw/<book>` nếu thư mục tồn tại.

- [ ] **Step 4: Chạy toàn bộ bộ test xác nhận GREEN**

Run: `python -m unittest discover -s tests -v`  
Expected: PASS toàn bộ (57 tests cũ + toàn bộ tests mới trong `tests/test_universal_figure_extraction.py`).

---

### Task 4: Xác minh thực tế trên toàn bộ 5 cuốn sách PDF & Kiểm tra trực quan

**Files:**
- Verify (read-only / scratch output): Cả 5 cuốn PDF trong workspace.

- [ ] **Step 1: Chạy kiểm thử toàn cuốn trên cả 5 sách PDF (ghi ra thư mục tạm `scratch/universal_verify/` hoặc cập nhật đích nếu người dùng yêu cầu)**

Chạy `extract_caption_clip_figures` với `layout="auto"` trên cả 5 cuốn:
1. `Advanced_calculus_explored_with_applications_in_physics.pdf` → kỳ vọng: `layout=flat`, **99 hình** (96 `standalone_raster` + 3 `up`).
2. `computer-networking-a-top-down-approach-8th-edition.pdf` → kỳ vọng: `layout=flat`, **270 hình + 2 text_figures**, `fig_1_26.png` đúng màu chuẩn.
3. `[O'Reilly] Beyond Vibe Coding From Coder to AI-Era Developer.pdf` → kỳ vọng: `layout=flat`, **14 hình**.
4. `designing-data-intensive-applications.pdf` → kỳ vọng: `layout=flat`, **90 hình** (gồm `fig_II_1.png`), 0 false positive.
5. `Calculus Early Transcendentals, Metric Edition ...pdf` (toàn bộ `0..1424` với `raw_dir="raw/stewart-calculus-metric"`) → kỳ vọng: `layout=per-section`, trích đầy đủ **~1.184 hình** (gồm cả 62 hình Applied Project / Problems Plus với hậu tố `__pXXXX`) chia đúng vào các thư mục con `09_11_Four_Ways...` khớp 1-1 `raw/stewart-calculus-metric/`. Tất cả xuất vào thư mục tạm `scratch/universal_verify/`, giữ nguyên `output/<book>/images/` cũ.

- [ ] **Step 2: Kiểm tra trực quan bằng `read_file`**

Mở xem trực tiếp các ảnh đại diện sau khi trích xuất mới:
- *Kurose*: `fig_1_26.png` (xác nhận hết âm bản).
- *DDIA*: `fig_1_1.png`, `fig_II_1.png`.
- *Beyond Vibe Coding*: `fig_1_1.png`.
- *Advanced Calculus Explored*: `fig_1_5.png` (xác nhận nét >1500px và sạch viền dưới R1).
- *Stewart*: mẫu 2–3 hình ở các section khác nhau (ví dụ `09_11_Four_Ways.../fig_1.png`, `15_21_The_Tangent.../fig_1.png`).

- [ ] **Step 3: Tổng hợp bảng báo cáo kết quả cho người dùng**

Gửi báo cáo đối chiếu đủ 5 cuốn sách (số hình, chế độ layout tự chọn, thời gian chạy, trạng thái 100% test pass) và hỏi người dùng có muốn ghi đè kết quả mới vào `output/<book>/images/` chính thức của các cuốn cũ không.
