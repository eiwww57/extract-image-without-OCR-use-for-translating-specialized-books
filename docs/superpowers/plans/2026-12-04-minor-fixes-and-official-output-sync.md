# Minor Fixes & Official Output Sync Plan

**Goal:** Xử lý 2 điểm minor từ vòng Final Review (cập nhật help & `--raw-dir` trong `book_pipeline.py`; đồng bộ chỉ số tiền tố `00_`..`99_` khi bỏ qua mục TOC ngắn `< 80` ký tự trong `build_page_section_map`), sau đó chạy trích xuất cập nhật chính thức `output/<book>/images/` cho cả 5 cuốn sách PDF (bảo toàn `images/tables/` và `images/tables.json`).

**Files:**
- Modify: `.agents/skills/verify-book-output/scripts/book_pipeline.py:214-224, 448`
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:2675-2735`
- Test: `tests/test_universal_figure_extraction.py`

## Tasks

- [ ] **Task 1 (RED → GREEN): Minor #3 trong `book_pipeline.py`**
  - Viết test kiểm tra chuỗi `--help` của `prepare` nêu rõ PDF trích hình qua `figures` và `cmd_postprocess` (nhánh `else`) có truyền `--raw-dir` khi `raw/<book>/` tồn tại.
  - Cập nhật `p_prep` help text và nhánh `else` trong `cmd_postprocess`.

- [ ] **Task 2 (RED → GREEN): Minor #4 trong `caption_clip_figure_extractor.py`**
  - Viết test với PDF in-memory có mục TOC ngắn `< 80` ký tự (`"Part Divider"`) xen giữa `Ch1` và `Ch2` (`>= 80` ký tự), xác nhận `build_page_section_map(doc, raw_dir=None)` gán `00_Ch1` và `01_Ch2` (khớp 1-1 với `pdf_text_extractor.extract_pdf_text`, không bị lệch thành `02_Ch2`).
  - Thêm `_section_has_min_text(doc, start_p, end_p, min_chars=80)` và chỉ tăng `file_idx` cho các mục đạt `>= 80` ký tự.

- [ ] **Task 3: Xác minh toàn bộ bộ test (`python -m unittest discover -s tests -v`)**
  - Kỳ vọng: PASS 100% (75/75 tests).

- [ ] **Task 4: Cập nhật `output/<book>/images/` chính thức cho cả 5 cuốn sách PDF**
  - Dọn ảnh hình cũ (`fig_*.*` và thư mục chương cũ, **giữ nguyên tuyệt đối `tables/` và `tables.json`**) rồi chạy `book_pipeline.py figures <pdf> --book <slug> --layout auto` cho cả 5 cuốn:
    1. `advanced-calculus-explored`
    2. `beyond-vibe-coding`
    3. `ddia`
    4. `computer-networking-top-down-8th`
    5. `stewart-calculus-metric`
  - Kiểm chứng lại số lượng hình, `figures_manifest.json`, sự tồn tại của `tables/` & `tables.json`, và báo cáo bàn giao kèm liên kết.
