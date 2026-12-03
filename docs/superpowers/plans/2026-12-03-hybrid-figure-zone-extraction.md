# Hybrid Figure Zone Extraction Implementation Plan

> **For agentic workers:** Triển khai tuần tự theo từng task (TDD: RED → GREEN → Verify). Mỗi task đều có chữ ký hàm, tệp chỉnh sửa và bài kiểm thử cụ thể.

**Goal:** Triển khai phương pháp Lai (Hybrid) tự học hồ sơ font thân bài & biên header/footer của từng sách PDF, dựng tường chặn chính xác, bảo toàn hộp màu sơ đồ & hình dạng bảng cho `Figure`, và gom trọn cụm chồng lấn/song song theo 2 trục X–Y.

**Architecture:** Bổ sung `BookTypographyProfile` (có cache đĩa `typography.json` qua `LayoutCache` và cache theo `doc` trong RAM) để `_build_page_obstacles()` phân loại văn bản thân bài độc lập với nhà xuất bản; tách chế độ `skip_tinted_panels=False` kèm lọc hộp sidebar chứa `prose` cho hình có nhãn `Figure`; mở rộng Phase 3 của `_assign_clusters_to_captions()` để gộp cụm chồng lấn và cụm anh em cùng dải sạch theo cả trái/phải/trên.

**Tech Stack:** Python 3, `PyMuPDF (pymupdf)`, `Pillow`, `numpy`, `unittest`.

**Spec:** [2026-12-03-hybrid-figure-zone-extraction-design.md](file:///c:/Users/admin/Downloads/EPUB/docs/superpowers/specs/2026-12-03-hybrid-figure-zone-extraction-design.md)

## Global Constraints

- Chạy hoàn toàn offline với `pymupdf`, `Pillow`, `numpy`.
- Bảo toàn 100% toàn bộ 41 unit tests hiện tại (39 tests *Stewart* & hiệu năng + 2 tests *Kurose*).
- Không đổi chữ ký công khai hay CLI của `find_figure_captions_on_page`, `_build_page_obstacles`, `_compute_page_figure_clips`, `_extract_unlabeled_vector_clips`, `book_pipeline.py`.
- Dọn sạch mọi cache gắn với `id(doc)` trong `_evict_doc_cache(doc)` để tránh stale cache khi đóng/mở PDF mới.

## Review Focus

1. **Hộp sidebar/callout tô màu chứa nhiều dòng văn bản thân bài** (như sidebar `FuturaLTPro-Book` trên *Kurose* hoặc hộp định lý trên *Stewart*): khi `skip_tinted_panels=False`, hộp chứa `>= 2` dòng `prose` (hoặc `>= 1` dòng `prose` rộng `>= 165pt`) phải bị loại khỏi `prims`, còn hộp sơ đồ chỉ chứa nhãn/code (`fig_2_27`) được giữ nguyên.
2. **Running header/footer cùng họ font sans-serif với nhãn sơ đồ:** phải bị chặn theo biên `header_y_max` / `footer_y_min` tự học của sách, không bao giờ lọt vào ảnh (như `fig_1_14` không được dính `y0 = 0.0`).
3. **Bảng thực sự có nhãn `Table` vs hình dạng bảng có nhãn `Figure`:** chỉ miễn trừ `table` nằm ngay trên `Figure` caption và KHÔNG có nhãn `Table` gắn kề; các bảng độc lập của *Stewart* vẫn phải bị chặn làm obstacle.
4. **Trang có nhiều `Figure` đứng cạnh nhau** (như *Stewart* trang 194 `FIGURE 6`–`9`): nới bán kính nối cụm ngang lên `95pt` tuyệt đối không được cướp cụm thuộc caption khác hoặc vượt qua tường chặn.
5. **Tài liệu ngắn / trang đơn lẻ trong unit test:** `get_book_typography_profile(doc)` vẫn trả về hồ sơ hợp lệ kể cả khi `doc` chỉ có 1–5 trang hoặc không có file trên đĩa.

---

### Task 1: Thêm cache `typography.json` trong `LayoutCache` và `BookTypographyProfile`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/extract_perf.py:135-205`
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Test: `tests/test_kurose_captions.py`

**Interfaces:**
- Produces:
  - `LayoutCache.get_typography_profile(self) -> dict[str, Any] | None`
  - `LayoutCache.set_typography_profile(self, profile: dict[str, Any]) -> None`
  - `BookTypographyProfile` (`body_family: str`, `body_size: float`, `body_line_width_p50: float`, `header_y_max: float`, `footer_y_min: float`)
  - `get_book_typography_profile(doc: pymupdf.Document) -> BookTypographyProfile`

- [ ] **Step 1:** Viết test kiểm tra `get_book_typography_profile()` tự học đúng `TimesLTPro` (~10pt) và `header_y_max` trên *Kurose*, `TimesLTStd` (~9–10pt) trên *Stewart*, và round-trip cache qua `LayoutCache`.
- [ ] **Step 2:** Cài đặt `get_typography_profile` / `set_typography_profile` dùng tệp `typography.json` riêng trong `LayoutCache`.
- [ ] **Step 3:** Cài đặt `BookTypographyProfile`, `get_book_typography_profile(doc)` (lấy mẫu tối đa 24 trang giữa `10%..90%`, cache theo `id(doc)` và dọn trong `_evict_doc_cache`).

---

### Task 2: Nâng cấp `_build_page_obstacles()` & `_is_bold_heading_line()` theo `BookTypographyProfile` + miễn trừ bảng thuộc `Figure`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:500-605`
- Test: `tests/test_kurose_captions.py`

**Interfaces:**
- Consumes: `get_book_typography_profile(doc)` từ Task 1.
- Produces: `_build_page_obstacles(page)` trả về `tables` sạch (đã loại bảng nằm trực tiếp trên `Figure` không có nhãn `Table`) và `prose` sạch (không nhận nhầm nhãn/code trong sơ đồ, nhưng giữ chặt header/footer, thân bài `body_family`, sidebar đa dòng, và tiêu đề đậm lề như trang 212 *Stewart*).

- [ ] **Step 1:** Trong `_is_bold_heading_line(raw, lr, fonts, body_size=9.0)`, loại trừ nhãn panel `^[a-d]\.\s+\S`, dòng monospace/code (`Courier|Consolas|Mono|Inconsolata` hoặc chứa `(`/`_`), và chữ in đậm cỡ nhỏ hơn thân bài (`max_span_size <= body_size - 1.5`). Đồng thời mở rộng `_PANEL_LABEL_RE` / `_is_panel_label_line` cho nhãn ngắn dạng `^[a-d]\.\s+\S` (như `"b. Pipelined operation"`).
- [ ] **Step 2:** Trong `_build_page_obstacles(page)`:
  - Đưa dòng nằm trong `lr.y1 <= profile.header_y_max + 2.0` hoặc `lr.y0 >= profile.footer_y_min - 2.0` vào `prose`.
  - Phân tách nhánh phân loại `prose` theo `is_body_family` vs non-body (non-body chỉ vào `prose` khi thuộc khối đoạn văn dài thực sự: `>= 2` dòng có `len >= 55` hoặc `width >= 210`).
  - Lọc bỏ khỏi `tables` mọi vùng bảng nằm ngay trên `Figure` caption (`t.y1 <= fc.y0 + 12`, `0 <= fc.y0 - t.y1 <= 50`, giao ngang `>= 0.35 * min(t.width, fc.width)`) khi không có nhãn `Table`/`TABLE` trong phạm vi 40pt quanh `t`.

---

### Task 3: Giữ hộp màu sơ đồ (`skip_tinted_panels=False`) và nâng cấp Phase 3 gom cụm chồng lấn/song song 2 trục X–Y

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py:235-260, 715-765, 955-1030, 1365-1420`
- Test: `tests/test_kurose_captions.py`

**Interfaces:**
- Consumes: `obstacles` từ Task 2.
- Produces: `_collect_artwork_primitives(page, obstacles, skip_tinted_panels=True)` và `_assign_clusters_to_captions(...)` gộp trọn cụm chồng lấn và cụm song song cùng dải sạch.

- [ ] **Step 1:** Trong `_collect_artwork_primitives(..., skip_tinted_panels=True)`:
  - Khi `skip_tinted_panels=False` (dùng trong `_compute_page_figure_clips`), chỉ loại hình chữ nhật tô trắng thuần (`min(fill[:3]) >= 0.97` và `w >= 120, h >= 28`), banner toàn chiều rộng không viền (`w >= page_w * 0.72, h >= 28` không stroke), thanh dọc mỏng, đường ngang trang trí, và **hộp màu chứa `>= 2` dòng `prose` (hoặc `>= 1` dòng `prose` rộng `>= 165pt`)**.
  - Lưu cache riêng `art_prims_fig` / `art_clusters_fig` trên `PageContext` khi `skip_tinted_panels=False`.
- [ ] **Step 2:** Trong Phase 3 của `_assign_clusters_to_captions()`:
  - Bổ sung gộp **cụm chồng lấn / bao trùm** (`u.intersects(cl)` và với `mode == "up"` thì `cl.y1 <= cap.y0 + 8.0`).
  - Nới bán kính nối cụm ngang sang cả **trái và phải** tới `95pt` (khi `ov_y >= 0.35 * min(u.height, cl.height)`, corridor sạch, và không có `other_cap` nào gần `cl` hơn `cap` hoặc nằm chắn ngang giữa chúng).
  - Nới bán kính nối cụm xếp tầng đi lên tới `70pt` (khi `ov_x >= 0.25 * min(u.width, cl.width)`, corridor sạch, không có `other_cap` xen giữa).

---

### Task 4: Kiểm thử toàn bộ (TDD RED → GREEN) & xác minh thực tế trên 272 hình Kurose

**Files:**
- Modify: `tests/test_kurose_captions.py`

- [ ] **Step 1:** Bổ sung đầy đủ unit tests mới vào `tests/test_kurose_captions.py` (kiểm tra `BookTypographyProfile`, `fig_1_6`, `fig_1_14`, `fig_1_20`, `fig_2_5`, `fig_2_27`, `fig_3_18`, `fig_8_15`) và chạy RED trước khi sửa code.
- [ ] **Step 2:** Sau khi triển khai Tasks 1–3, chạy `python -m unittest discover -s tests -v` — toàn bộ tests cũ + mới phải PASS 100%.
- [ ] **Step 3:** Chạy lại `python .agents/skills/verify-book-output/scripts/book_pipeline.py figures computer-networking-a-top-down-approach-8th-edition.pdf --book computer-networking-top-down-8th`, chạy lại script kiểm toán 272 hình và mở xem trực quan các ảnh mẫu (`fig_1_6.png`, `fig_1_14.png`, `fig_1_20.png`, `fig_2_5.png`, `fig_2_27.png`, `fig_3_18.png`, `fig_8_15.png`).
