# Cách dịch một chunk (ảnh + LaTeX + bảng)

Ví dụ tham chiếu: `15_21_The_Tangent_and_Velocity_Problems__p01.md`  
(Stewart Calculus — có hình, công thức, bảng số liệu).

**Lưu ý quan trọng:** Không có script Python nào **dịch** văn bản. Các file `.py` chỉ **chuẩn bị / lọc thuật ngữ / kiểm định / gắn tài nguyên**. Việc dịch do **Agent (hoặc người)** viết Markdown tiếng Việt vào `output/.../chunks/`.

---

## Sơ đồ thứ tự (toàn pipeline → một chunk)

```
[Một lần cho cả sách]
  prepare  →  (tuỳ PDF) figures / tables  →  split  →  status

[Lặp lại cho từng chunk]
  glossary(chunk)  →  Agent dịch  →  ghi output/.../chunks/<cùng_tên>
                 ↘  (sau nhiều chunk / cuối) postprocess  →  merge
```

---

## 1. Chuẩn bị sách (chạy một lần)

### `book_pipeline.py` — orchestrator

Điểm vào duy nhất: `prepare | status | glossary | split | figures | tables | postprocess | merge`.  
Gọi các script con bằng `subprocess`, không chứa lý nội dung sách trực tiếp.

### Nhánh PDF

| Thứ tự | Script | Việc làm |
|--------|--------|----------|
| 1a | `pdf_text_extractor.py` | Đọc PDF → `raw/<book>/<NN>_<slug>.md` (text theo TOC). Công thức/bảng/ảnh thường **chưa** đẹp: text phẳng, thiếu `$...$`, thiếu `![...]`. |
| 1b | `pdf_figure_extractor.py` | (Gọi trong `prepare`) Cắt ảnh **raster** gắn caption `Figure X-Y.` → `output/<book>/images/` và cố chèn link vào MD. |
| 1c* | `caption_clip_figure_extractor.py` | (`book_pipeline figures` hoặc `postprocess --pdf`) Cắt hình theo caption FIGURE gần artwork (ưu tiên vector clip) → PNG trong `output/<book>/images/`. Sau render: gọi `vector_bbox_crop.py` (vector X/Y ẩn — chiếu mực lên trục, không vẽ lên ảnh) để trim lề. |
| 1c2* | `vector_bbox_crop.py` | Trim PNG theo bbox mực (Pillow). Dùng sau caption-clip / `remap_chunk_figures`. CLI: `python vector_bbox_crop.py output/<book>/images/<chapter>`. |
| 1d* | `words_cluster_table_extractor.py` | (`book_pipeline tables`) Trích bảng gần `Table N` → JSON (`tables.json`). **Không** tự chèn bảng Markdown vào chunk; Agent dùng làm nguồn khi dựng lại bảng. |
| 1d2* | `caption_clip_table_extractor.py` | (`book_pipeline table-images` hoặc `postprocess --pdf`) Cắt PNG bảng theo caption TABLE/Table/Bảng (grid dưới caption; `find_tables` → drawings → words) → `output/<book>/images/tables/`. Cùng polish `vector_bbox_crop` như hình. |

### Nhánh EPUB

| Script | Việc làm |
|--------|----------|
| `epub_extractor.py` | Spine EPUB → `raw/<book>/<NN>_....md` + ảnh vào `output/<book>/images/`. Thường đã có cấu trúc HTML→MD tốt hơn PDF. |

### Cắt chunk

| Script | Việc làm |
|--------|----------|
| `split_raw_chunks.py` (`book_pipeline split`) | Cắt mỗi `raw/*.md` dài thành `raw/<book>/chunks/<base>__pNN.md` (mặc định ~20 000 ký tự). Ghi `raw/<book>/chunks_manifest.json` (danh sách `source`, `part`, `chunk_file`, `chars`). |

**File chunk nguồn ví dụ:**  
`raw/stewart-calculus-metric/chunks/15_21_The_Tangent_and_Velocity_Problems__p01.md`

Trong raw PDF-Stewart, đoạn này thường còn “dạng dump”: chữ liền, số kiểu `y −x 2`, bảng chưa `|---|`. Bản dịch ở `output/.../chunks/` mới có LaTeX + bảng MD + `![Hình n](../images/...)`.

---

## 2. Vòng lặp dịch **một** chunk

### Bước A — Chọn chunk

```text
book_pipeline.py status --book stewart-calculus-metric
```

Đọc `chunks_manifest.json`, so với file đã có trong `output/<book>/chunks/`, in pending (ví dụ chunk `15_21_...__p01.md`).

### Bước B — Lọc thuật ngữ

```text
book_pipeline.py glossary raw/.../chunks/<chunk>.md --domain <domain>
```

| Script | Việc làm |
|--------|----------|
| `glossary_matcher.py` | Đọc từ điển trong `glossaries/<domain>/`, chỉ giữ term **xuất hiện trong chunk** → bảng ngắn đưa vào ngữ cảnh Agent (tiết kiệm token). |

### Bước C — Agent dịch (không phải `.py`)

Đọc raw chunk + glossary rút gọn. Viết **100%** nội dung sang tiếng Việt, lưu:

`output/<book>/chunks/<cùng_tên_file_chunk>.md`

#### Xử lý **LaTeX** (trong lúc dịch)

- Raw PDF thường: `y −x 2`, `mPQ − ...`.
- Bản dịch: `$y = x^2$`, `$$m_{PQ} = \frac{x^2 - 1}{x - 1}$$`.
- **Giữ nguyên** cú pháp math; chỉ dịch chữ quanh công thức. Không có script “sửa LaTeX” — Agent/người chuẩn hóa.

#### Xử lý **bảng**

- Raw: dòng số dính chữ hoặc dump từ PDF.
- Có thể đối chiếu `words_cluster_table_extractor` → `tables.json` và/hoặc PNG từ `book_pipeline table-images` → `images/tables/` (nếu đã chạy).
- Bản dịch: bảng Markdown:

```markdown
| $x$ | $m_{PQ}$ |
| --- | --- |
| 1.5 | 2.5 |
| ... | ... |
```

Số liệu giữ nguyên; chỉ dịch header / chú thích nếu cần.

#### Xử lý **ảnh**

- File PNG đã nằm ở `output/<book>/images/` (từ `figures` / extractor).
- Trong chunk dịch chèn:

```markdown
![Hình 1](../images/fig_1.png)

*Hình 1. (a) Tiếp tuyến đường tròn. ...*
```

- Đường dẫn `![...](...)` phải **khớp** raw nếu raw đã có link; với Stewart raw thường **chưa** có `![...]` — Agent thêm khi dịch. `verify_translation` so sánh danh sách URL ảnh raw vs dịch → nếu raw không có ảnh mà dịch có, có thể báo *Image mismatch* (cần biết hạn chế này với sách PDF dump).

### Bước D — Kiểm định (sau một hoặc nhiều chunk)

```text
book_pipeline.py postprocess --book <book> [--pdf <file.pdf>]
```

| Script | Việc làm |
|--------|----------|
| `verify_translation.py` | So từng cặp `raw/.../chunks/X` ↔ `output/.../chunks/X`: số đoạn (±10%), số khối ` ``` `, danh sách đường dẫn ảnh `![]()`, đoạn tiếng Anh dài còn copy nguyên. PASS/FAIL. |
| (optional) `caption_clip_figure_extractor.py` | Nếu có `--pdf`: chạy lại cắt/gắn hình vào output. |

### Bước E — Hợp nhất (khi xong hết — cấp sách, không theo từng chunk)

| Script | Việc làm |
|--------|----------|
| `merge_book.py` (`book_pipeline merge`) | Gộp các file đã dịch thành `output/<book>/<book>_VI.md` nếu đủ (mặc định so `raw/` vs `output/` ở cấp chương; với workflow chunk cần đảm bảo quy ước merge khớp cấu trúc output). |

---

## 3. Vai trò từng file `.py` (bảng tra nhanh)

| File | Giai đoạn | Dịch chunk? | Vai trò |
|------|-----------|-------------|---------|
| `book_pipeline.py` | Tất cả | Không | Điều phối lệnh |
| `pdf_text_extractor.py` | Prepare PDF | Không | Text → `raw/` |
| `epub_extractor.py` | Prepare EPUB | Không | Text+ảnh từ EPUB |
| `pdf_figure_extractor.py` | Prepare PDF generic | Không | Ảnh + chèn MD |
| `caption_clip_figure_extractor.py` | Figures / postprocess | Không | Ảnh caption-clip |
| `words_cluster_table_extractor.py` | Tables | Không | Bảng → JSON hỗ trợ Agent |
| `caption_clip_table_extractor.py` | Table-images / postprocess | Không | PNG bảng caption-clip → `images/tables/` |
| `split_raw_chunks.py` | Split | Không | Chunk + manifest |
| `glossary_matcher.py` | Trước mỗi chunk | Không | Thuật ngữ rút gọn |
| *(Agent)* | Dịch | **Có** | Viết `output/.../chunks/` |
| `verify_translation.py` | Postprocess | Không | Kiểm cấu trúc / sót Anh |
| `merge_book.py` | Cuối | Không | Gộp sách |

---

## 4. Ví dụ cụ thể trên chunk 15_21 … `__p01`

| Thành phần trong bản dịch | Nguồn / công cụ liên quan |
|---------------------------|---------------------------|
| `$y = x^2$`, `$$\lim ...$$` | Agent chuẩn hóa từ dump PDF; không có script LaTeX |
| Bảng `$t$ / $Q$` dạng `|...|` | Agent + (tuỳ chọn) `tables.json` từ `words_cluster_table_extractor.py` |
| `![Hình 1](../images/fig_1.png)` + caption `*Hình 1. ...*` | PNG từ `caption_clip_figure_extractor.py`; caption do Agent dịch |
| Thuật ngữ lần đầu: *đường cát (secant line)* | Gợi ý từ `glossary_matcher.py` + quy tắc `AGENTS.md` / glossaries |
| PASS/FAIL | `verify_translation.py` khi `postprocess` |

Thứ tự tối thiểu để **một** chunk như vậy tồn tại đúng chỗ:

1. `prepare` (đã có `raw/15_21_....md`)  
2. `figures` (+ `tables` nếu cần dựng lại bảng)  
3. `split` (đã có `raw/.../chunks/15_21_...__p01.md` + manifest)  
4. `glossary` trên file chunk đó  
5. Agent ghi `output/.../chunks/15_21_...__p01.md`  
6. (sau) `postprocess` gọi `verify_translation` trên chunk đó  

---

## 5. Phân biệt “có trong raw” vs “tạo lúc dịch” (Stewart PDF)

| | Raw chunk (PDF dump) | Output chunk (đã dịch) |
|--|----------------------|-------------------------|
| LaTeX | Thường không / sai | Có `$` / `$$` |
| Bảng MD | Thường không | Có |
| `![...](../images/...)` | Thường không | Có (Agent + file ảnh đã extract) |

Đó là lý do dịch Stewart **không** chỉ “đổi ngôn ngữ”: còn **tái cấu trúc** math/bảng/ảnh cho đúng Markdown xuất bản.
