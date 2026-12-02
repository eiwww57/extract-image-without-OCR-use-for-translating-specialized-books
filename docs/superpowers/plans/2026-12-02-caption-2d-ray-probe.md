# Kế hoạch Cài đặt: Gom cụm Đồ họa 2D & Tia dò Ưu tiên theo Nhãn `FIGURE`

> **Dành cho agent thực thi:** BẮT BUỘC dùng `superpowers:subagent-driven-development` (khuyến nghị) hoặc `superpowers:executing-plans` để triển khai từng task theo thứ tự. Các bước dùng checkbox (`- [ ]`) để theo dõi.

**Mục tiêu:** Thay thế thuật toán gom cụm 1D cũ trong `caption_clip_figure_extractor.py` bằng bộ gom cụm đồ họa 2D có rào chắn và tia dò ưu tiên 3 pha từ nhãn `FIGURE`, sửa triệt để các lỗi cắt lệch tầng/lề trái (`fig_1` tr.188, `fig_6`–`fig_9` tr.194) và bổ sung `details` + `--debug-overlay`.

**Kiến trúc:** Tách dữ liệu trang PDF thành 3 lớp (`obstacles`, `artwork primitives` gồm vector + raster, `panel labels`), gom các phần tử đồ họa thành cụm 2D độc lập có rào chắn văn bản, sau đó chạy phân quyền sở hữu 3 pha toàn trang (Pha 1: dò lên trên cho mọi `FIGURE` → Pha 2: dò sang phải cho các `FIGURE` lề trái còn lại → Pha 3: nối chuỗi multi-panel ngang/dọc) trước khi mở rộng nhãn, chặn 4 mép và render bọc lề trắng.

**Công nghệ:** Python 3.14, PyMuPDF (`pymupdf`), Pillow + NumPy (`vector_bbox_crop.py`), `unittest` (thư viện chuẩn, vì môi trường chưa cài `pytest`).

**Spec:** [docs/superpowers/specs/2026-12-02-caption-2d-ray-probe-design.md](file:///c:/Users/admin/Downloads/EPUB/docs/superpowers/specs/2026-12-02-caption-2d-ray-probe-design.md)

## Ràng buộc Toàn cục (Global Constraints)
- **Phạm vi:** Chỉ xử lý các hình có nhãn `FIGURE N`; không sửa `caption_clip_table_extractor.py` hay `extract_all_embedded_images.py`.
- **Giữ nguyên nhãn phụ `(a)/(b)/(c)`:** Bao gồm luôn dòng nhãn phụ dưới panel (ví dụ `(a) A corner`) và nhãn trục/chú thích bên trong đồ thị.
- **Tương thích ngược import & signature:** Giữ nguyên các hàm đang được script khác import (`content_page_limit`, `_cluster_rects`, `_detect_margin_tables`, `_is_callout_frame`, `_normalize_caption_text`, `_build_page_obstacles`, `_union_drawing_bbox`, `_pick_caption`, `_caption_rects`, `_render_clip`, `_extract_raster_near_caption`, `find_figure_captions_on_page`, `fig_id`).
- **Tương thích manifest & CLI:** `figures_manifest.json` giữ nguyên `"count"` và `"figures"`, chỉ mở rộng thêm `"details"`; CLI giữ nguyên các cờ `pdf_path`, `--out-dir`, `--page-start`, `--page-end`, `--zoom`, `--no-force` và bổ sung `--debug-overlay`.

## Trọng tâm Kiểm tra (Review Focus)
- **Nhãn `FIGURE` lề trái có trục kéo dài thấp hơn `caption.y0` (như `fig_1` tr.188, `fig_7` tr.194):** Không bị cắt cụt phần nhãn trục dưới đáy (như `0`, `1`, `a`, `x`) hoặc bị `caption` lề trái chặn mất phần bên phải.
- **Hai `FIGURE` lệch tầng sát nhau theo trục Y nhưng tách nhau theo trục X (`fig_6` và `fig_7` tr.194):** Không được gộp chung cụm 2D; `FIGURE 7` không được dò lên trên vào cụm của `FIGURE 6`.
- **Hai `FIGURE` đặt cạnh nhau cùng hàng ngang (`fig_8` và `fig_9` tr.194):** Pha 3 nối ngang của `FIGURE 8` không được nuốt cụm của `FIGURE 9`.
- **Dòng liệt kê dài `(b) Using the Product Rule...` ở cột văn bản bên phải (`fig_2` tr.221):** Phải bị xếp vào `prose` trong `_build_page_obstacles` (dùng `_is_panel_label_line`), không lọt vào `panel_labels` hay vùng cắt.
- **Hình kết hợp raster + mũi tên/nhãn vector có nhãn `FIGURE N`:** Phải được gom chung thành 1 cụm 2D và xuất `probe: "up" | "right"`, không bị rơi xuống nhánh `raster_fallback` mất nhãn vector.

---

### Task 1: Tầng 1 & Tầng 2 — Tách lớp phần tử và Gom cụm 2D có rào chắn

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Test: `tests/test_caption_2d_ray_probe.py` (tạo mới)

**Interfaces:**
- Consumes: `_is_callout_frame`, `_build_page_obstacles`, `_is_panel_label_line`, `find_figure_captions_on_page` (đã có trong `caption_clip_figure_extractor.py`).
- Produces:
  - `_collect_panel_labels(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]`
  - `_collect_artwork_primitives(page: pymupdf.Page, obstacles: dict[str, list[pymupdf.Rect]]) -> list[pymupdf.Rect]`
  - `_cluster_rects_2d(rects: list[pymupdf.Rect], obstacles: dict[str, list[pymupdf.Rect]], gap_x: float = 10.0, gap_y: float = 10.0) -> list[pymupdf.Rect]`

- [ ] **Step 1: Viết bài test thất bại cho `_build_page_obstacles`, `_collect_artwork_primitives` và `_cluster_rects_2d`**

```python
import os
import sys
import unittest
import pymupdf

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".agents", "skills", "extract-book-layout", "scripts"))
import caption_clip_figure_extractor as c

PDF_PATH = "Calculus Early Transcendentals, Metric Edition by Stewart J., Clegg D., Watson S (by Stewart J., Clegg D., Watson S.) (z-library.sk, 1lib.sk, z-lib.sk).pdf"


class TestStage1And2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    def test_p194_2d_clusters_separate_fig6_and_fig7(self):
        page = self.doc[193]  # trang 194 (0-based 193)
        obs = c._build_page_obstacles(page)
        prims = c._collect_artwork_primitives(page, obs)
        clusters = c._cluster_rects_2d(prims, obs)
        # Đồ thị FIGURE 6 (x < 210, y < 175) và 3 panel FIGURE 7 (x > 225, y < 270) phải là các cụm tách biệt
        fig6_hits = [r for r in clusters if r.x0 < 120 and r.y1 < 180]
        fig7_hits = [r for r in clusters if r.x0 > 225 and r.y1 < 270]
        self.assertGreaterEqual(len(fig6_hits), 1)
        self.assertEqual(len(fig7_hits), 3)
        for r6 in fig6_hits:
            self.assertLess(r6.x1, 220.0)

    def test_p221_long_b_line_classified_as_prose_obstacle(self):
        page = self.doc[220]  # trang 221
        obs = c._build_page_obstacles(page)
        long_b = [r for r in obs["prose"] if r.x0 > 180 and 265 <= r.y0 <= 285]
        self.assertTrue(len(long_b) >= 1)
```

- [ ] **Step 2: Chạy test để xác nhận lỗi (`AttributeError: module has no attribute '_collect_artwork_primitives'`)**

Run: `python -m unittest tests.test_caption_2d_ray_probe.TestStage1And2 -v`
Expected: FAIL với lỗi chưa có `_collect_artwork_primitives` / `_cluster_rects_2d`.

- [ ] **Step 3: Cập nhật `_build_page_obstacles` và cài đặt `_collect_panel_labels`, `_collect_artwork_primitives`, `_cluster_rects_2d`**

- Trong `_build_page_obstacles(page)`: thay 2 chỗ `_PANEL_LABEL_RE.match(raw)` bằng `_is_panel_label_line(raw, lr)` để dòng `(b) Using the Product Rule...` không bị bỏ qua khỏi `prose`.
- Cài đặt `_collect_panel_labels(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]`: duyệt text lines, trả về `(rect, raw)` cho các dòng thỏa `_is_panel_label_line(raw, rect)`.
- Cài đặt `_collect_artwork_primitives(page: pymupdf.Page, obstacles: dict[str, list[pymupdf.Rect]]) -> list[pymupdf.Rect]`:
  - Lấy nét vector từ `page.get_drawings()` (bỏ callout, bỏ đường kẻ ngang `height <= 1.5 and width > page_w * 0.55`, bỏ nhiễu nhỏ trừ trục dài `max(w, h) >= 24 and min(w, h) <= 2.5`, bỏ nét giao với `tables` hoặc `callouts`).
  - Lấy ảnh raster từ `page.get_image_info(xrefs=True)` (gồm cả `xref == 0`, bỏ ảnh nền `> 92%` trang, bỏ ảnh giao với `tables` hoặc `callouts`).
- Cài đặt `_cluster_rects_2d(rects: list[pymupdf.Rect], obstacles: dict[str, list[pymupdf.Rect]], gap_x: float = 10.0, gap_y: float = 10.0) -> list[pymupdf.Rect]`:
  - Union-find nối 2 rect `a`, `b` khi gần nhau theo 2D (`a.x0 - gap_x <= b.x1` và đối xứng theo X/Y), **chỉ nối khi** hộp nối giữa `a` và `b` không giao với bất kỳ vật cản nào trong `prose`, `captions`, `tables`, `callouts`.
  - Lọc bỏ cụm nhiễu có `width < 24.0` hoặc `height < 18.0`, sắp xếp theo `(y0, x0)`.

- [ ] **Step 4: Chạy lại test để xác nhận PASS**

Run: `python -m unittest tests.test_caption_2d_ray_probe.TestStage1And2 -v`
Expected: PASS (2 tests OK).

- [ ] **Step 5: Commit Task 1**

```bash
git add .agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py tests/test_caption_2d_ray_probe.py
git commit -m "feat(extract): add 2D artwork clustering with obstacle barriers"
```

---

### Task 2: Tầng 3 — Phân quyền sở hữu 3 pha & Nối chuỗi Multi-Panel

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Modify: `tests/test_caption_2d_ray_probe.py`

**Interfaces:**
- Consumes: `_collect_panel_labels`, `_collect_artwork_primitives`, `_cluster_rects_2d` (Task 1).
- Produces:
  - `_assign_clusters_to_captions(page: pymupdf.Page, captions: dict[str, pymupdf.Rect], clusters: list[pymupdf.Rect], obstacles: dict[str, list[pymupdf.Rect]], panel_labels: list[tuple[pymupdf.Rect, str]]) -> dict[str, tuple[pymupdf.Rect, str]]`
    (Ánh xạ `fid -> (merged_art_rect, probe_mode)` với `probe_mode` là `"up"` hoặc `"right"`).

- [ ] **Step 1: Viết bài test thất bại cho `_assign_clusters_to_captions` trên trang 188 và 194**

```python
class TestStage3Assignment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    def _run_assign(self, pno: int):
        page = self.doc[pno]
        caps = c.find_figure_captions_on_page(page)
        obs = c._build_page_obstacles(page)
        prims = c._collect_artwork_primitives(page, obs)
        clusters = c._cluster_rects_2d(prims, obs)
        panels = c._collect_panel_labels(page)
        return c._assign_clusters_to_captions(page, caps, clusters, obs, panels)

    def test_p188_fig1_uses_right_probe(self):
        assigned = self._run_assign(187)
        self.assertIn("1", assigned)
        art, mode = assigned["1"]
        self.assertEqual(mode, "right")
        self.assertGreater(art.x1, 550.0)

    def test_p194_fig6_to_fig9_clean_ownership(self):
        assigned = self._run_assign(193)
        self.assertEqual(assigned["6"][1], "up")
        self.assertLess(assigned["6"][0].x1, 215.0)
        self.assertEqual(assigned["7"][1], "right")
        self.assertGreater(assigned["7"][0].x0, 225.0)
        self.assertGreater(assigned["7"][0].x1, 550.0)
        self.assertEqual(assigned["8"][1], "up")
        self.assertEqual(assigned["9"][1], "up")
        self.assertFalse(assigned["8"][0].intersects(assigned["9"][0]))
```

- [ ] **Step 2: Chạy test để xác nhận FAIL**

Run: `python -m unittest tests.test_caption_2d_ray_probe.TestStage3Assignment -v`
Expected: FAIL với lỗi chưa có `_assign_clusters_to_captions`.

- [ ] **Step 3: Cài đặt `_assign_clusters_to_captions` theo 3 pha toàn trang**

- Viết helper `_ray_clear(a: pymupdf.Rect, b: pymupdf.Rect, blockers: list[pymupdf.Rect]) -> bool`: kiểm tra khoảng trống hình chữ nhật giữa `a` và `b` có bị `prose`/`callout`/`table`/`other_caption` chắn ngang/dọc hay không.
- **Pha 1 (Dò lên trên cho tất cả `FIGURE`):** Tìm ứng viên `(cap_fid, cluster_idx, dist_y, dist_cx)` với cụm có `C.y1 <= cap.y0 + 6`, `cap.y0 - C.y1 <= 140`, chồng X (`C.x0 <= cap.x1 + 36` and `C.x1 >= cap.x0 - 48`), tia nhìn lên không bị chắn bởi vật cản hay nhãn `FIGURE` khác. Sắp xếp toàn cục theo `(dist_y, dist_cx)` và gán tham lam 1-1 cho các cụm chưa có chủ (`mode = "up"`).
- **Pha 2 (Dò sang phải cho `FIGURE` lề trái còn lại):** Với mỗi `cap` chưa có cụm và `cap.x0 < page.rect.width * 0.42`, tìm cụm chưa có chủ với `C.x0 >= cap.x1 - 8`, `C.x0 - cap.x1 <= 95`, dải Y giao vùng nhãn (`C.y1 >= cap.y0 - 30` and `C.y0 <= cap.y1 + 20`), không bị vật cản/caption khác chắn ngang. Gán cụm gần nhất bên trái (`mode = "right"`).
- **Pha 3 (Nối chuỗi multi-panel):**
  - Nối ngang: lặp hấp thụ các cụm chưa có chủ có trùng Y `>= 50%` min-height và khoảng cách ngang `<= 48.0 pt`, tia nối ngang không bị vật cản hoặc `FIGURE` khác chắn.
  - Nối dọc lên trên: hấp thụ cụm chưa có chủ phía trên (`gap_y <= 55.0 pt`), trùng X, không bị vật cản/caption khác chắn.
  - Nối dọc xuống dưới (chỉ khi `mode == "right"`): chỉ hấp thụ cụm phía dưới (`gap_y <= 45.0 pt`) nếu có nhãn `(a)–(d)` trong `panel_labels` nằm gắn với cụm đó và không có văn bản chắn giữa.

- [ ] **Step 4: Chạy lại test để xác nhận PASS**

Run: `python -m unittest tests.test_caption_2d_ray_probe.TestStage3Assignment -v`
Expected: PASS.

- [ ] **Step 5: Commit Task 2**

```bash
git add .agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py tests/test_caption_2d_ray_probe.py
git commit -m "feat(extract): add 3-phase caption-anchored ray probe and multi-panel chaining"
```

---

### Task 3: Tầng 4 & Tầng 5 — Mở rộng nhãn `(a)/(b)/(c)`, chặn 4 mép, cache `_union_drawing_bbox`, Manifest `details` & `--debug-overlay`

**Files:**
- Modify: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- Modify: `tests/test_caption_2d_ray_probe.py`

**Interfaces:**
- Consumes: `_assign_clusters_to_captions` (Task 2), `_expand_for_labels`, `_clamp_to_obstacles`, `_render_clip`.
- Produces:
  - `_compute_page_figure_clips(page: pymupdf.Page) -> dict[str, tuple[pymupdf.Rect, str]]` (kèm cache theo `(id(page.parent), page.number)` để `_union_drawing_bbox(page, caption, ...)` dùng chung kết quả).
  - `write_manifest(images_dir: str, extracted: dict[str, str], details: dict[str, dict] | None = None) -> None`
  - Cờ CLI `--debug-overlay` trên `main()`.

- [ ] **Step 1: Viết bài test thất bại cho `_union_drawing_bbox` (tr.188, tr.194, tr.221), `write_manifest`, và `--debug-overlay`**

```python
import json
import tempfile

class TestStage4And5(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    def test_p194_fig7_includes_subcaptions_abc_and_excludes_caption_text(self):
        page = self.doc[193]
        caps = c.find_figure_captions_on_page(page)
        clip6 = c._union_drawing_bbox(page, caps["6"])
        clip7 = c._union_drawing_bbox(page, caps["7"])
        self.assertIsNotNone(clip6)
        self.assertIsNotNone(clip7)
        self.assertFalse(clip6.intersects(caps["6"]))
        self.assertFalse(clip7.intersects(caps["7"]))
        # Phải bao trọn dòng (a) A corner ... (c) A vertical tangent ở y ~ 267..283
        self.assertGreaterEqual(clip7.y1, 280.0)
        self.assertLess(clip6.x1, 220.0)

    def test_p221_fig2_excludes_right_prose(self):
        page = self.doc[220]
        caps = c.find_figure_captions_on_page(page)
        clip2 = c._union_drawing_bbox(page, caps["2"])
        self.assertIsNotNone(clip2)
        self.assertLess(clip2.x1, 188.0)

    def test_manifest_details_backward_compatible(self):
        with tempfile.TemporaryDirectory() as tmp:
            c.write_manifest(tmp, {"1": "fig_1.png"}, {"1": {"file": "fig_1.png", "page": 188, "probe": "right"}})
            data = json.load(open(os.path.join(tmp, "figures_manifest.json"), encoding="utf-8"))
            self.assertEqual(data["count"], 1)
            self.assertEqual(data["figures"]["1"], "fig_1.png")
            self.assertEqual(data["details"]["1"]["probe"], "right")
```

- [ ] **Step 2: Chạy test để xác nhận FAIL**

Run: `python -m unittest tests.test_caption_2d_ray_probe.TestStage4And5 -v`
Expected: FAIL vì `clip7.y1 < 280.0` (thuật toán cũ) và `write_manifest` chưa nhận `details`.

- [ ] **Step 3: Cài đặt `_finalize_clip_from_art`, `_compute_page_figure_clips`, cập nhật `_union_drawing_bbox`, `_render_clip`, `write_manifest` và `--debug-overlay`**

- Trong `_finalize_clip_from_art(page, art_rect, caption, mode, obstacles, panel_labels)`:
  - Mở rộng `u = _expand_for_labels(page, art_rect, caption)` (cập nhật `_expand_for_labels` sao cho khi `art.x0 >= caption.x1 - 8` thì không cắt `ox_y_hi` tại `caption.y0 - 2`).
  - Gộp thêm mọi nhãn trong `panel_labels` nằm ngay dưới/bên trong `art_rect` (`lr.y0 >= art_rect.y0 - 4`, `lr.y0 <= art_rect.y1 + 28`, `lr.x0 >= art_rect.x0 - 20`, `lr.x1 <= art_rect.x1 + 20`) nếu không bị `prose`/`captions` chắn.
  - Thêm padding (`left=20, top=12, right=20, bottom=12`), rồi chạy `_clamp_to_obstacles(u, art_rect, caption, obstacles)` (đảm bảo clamp cả chính `caption` để không dính chữ `FIGURE N`).
- Trong `_render_clip`: truyền `prefer_bottom_band=False` vào `crop_image_file(out_path, margin=DEFAULT_MARGIN, prefer_bottom_band=False)` để bảo toàn hàng trên của hình multi-panel.
- Cập nhật `_union_drawing_bbox(page, caption, ...)` gọi `_compute_page_figure_clips(page)` (có cache theo `(id(page.parent), page.number)`), fallback về legacy nếu không khớp.
- Cập nhật `extract_caption_clip_figures(..., debug_overlay: bool = False)` và `write_manifest(images_dir, extracted, details=None)` ghi `caption_bbox`, `clip_bbox`, `probe` (`"up"`, `"right"`, `"raster_fallback"`, `"band_fallback"`). Khi `debug_overlay=True`, vẽ `debug_pXXXX.png` có khung đỏ `caption` và khung xanh `clip_bbox`.

- [ ] **Step 4: Chạy toàn bộ test suite + chạy thực tế trên mục 2.8 (p1)**

Run:
1. `python -m unittest tests.test_caption_2d_ray_probe -v` -> Expected: PASS toàn bộ.
2. `python .agents\skills\extract-book-layout\scripts\caption_clip_figure_extractor.py "Calculus Early Transcendentals, Metric Edition by Stewart J., Clegg D., Watson S (by Stewart J., Clegg D., Watson S.) (z-library.sk, 1lib.sk, z-lib.sk).pdf" --page-start 187 --page-end 198 --out-dir output/stewart-calculus-metric/images/test_2_8_p1/figures_v2 --debug-overlay`
3. Mở kiểm tra trực quan `debug_p0194.png`, `fig_6.png`, `fig_7.png`, `fig_8.png`, `fig_9.png`, `fig_1.png` và kiểm tra `book_pipeline.py figures` + `audit_figures.py` không gãy.

- [ ] **Step 5: Commit Task 3**

```bash
git add .agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py tests/test_caption_2d_ray_probe.py
git commit -m "feat(extract): finalize 2D ray-probe clip, manifest details, and debug overlay"
```

---

## Tự rà soát kế hoạch (Self-Review)
1. **Độ phủ Spec:** Đủ cả 5 tầng của spec (Tầng 1–2 ở Task 1, Tầng 3 ở Task 2, Tầng 4–5 ở Task 3).
2. **Độ rõ từng bước:** Mỗi bước test có tên lớp/hàm/assert cụ thể; mỗi bước code ghi rõ chữ ký hàm, tham số, kiểu trả về; mọi lệnh kiểm thử dùng `unittest` thực sự chạy được trên máy.
3. **Tính nhất quán tên hàm:** `_collect_panel_labels`, `_collect_artwork_primitives`, `_cluster_rects_2d`, `_assign_clusters_to_captions`, `_compute_page_figure_clips`, `write_manifest` khớp xuyên suốt Task 1–3.
4. **Review Focus:** Đủ 5 kịch bản biên (`fig_1` tr.188, `fig_6`/`fig_7` tr.194, `fig_8`/`fig_9` tr.194, `fig_2` tr.221, và schema `figures_manifest.json`).
