---
name: extract-book-layout
description: Tiền xử lý sách nguồn (.pdf/.epub): bóc tách văn bản ra raw/, cắt chunk, trích xuất hình ảnh, bảng biểu và khung callout. Use when starting a new book from PDF/EPUB or extracting/repairing figures, tables, and chunks. Do NOT use for translating text or verifying/merging completed chapters.
---

# Tiền xử lý & Bóc tách Bố cục Sách

## 1. Trích xuất văn bản & hình ảnh cơ bản
Chỉ chạy **1 nhánh** theo định dạng nguồn qua `book_pipeline.py` (hoặc gọi trực tiếp script trong `scripts/`):
- **EPUB:** `python .agents/skills/verify-book-output/scripts/book_pipeline.py prepare <file.epub> --book <ten-sach>`
- **PDF:** `python .agents/skills/verify-book-output/scripts/book_pipeline.py prepare <file.pdf> --book <ten-sach>` (thêm `--include-front-matter` nếu cần lấy bìa/mục lục).

## 2. Chia nhỏ chương dài (Chunking)
- Chia các chương dài thành chunk trong `raw/<ten-sach>/chunks/`:
  `python .agents/skills/verify-book-output/scripts/book_pipeline.py split --book <ten-sach> [--max-chars 20000]`

## 3. Trích xuất nâng cao cho PDF (khi cần)
- **Cắt hình theo chú thích:** `book_pipeline.py figures <file.pdf> --book <ten-sach>` (`caption_clip_figure_extractor.py`)
- **Cắt PNG bảng:** `book_pipeline.py table-images <file.pdf> --book <ten-sach>` (`caption_clip_table_extractor.py`)
- **Trích xuất dữ liệu bảng JSON:** `book_pipeline.py tables <file.pdf> --book <ten-sach>` (`words_cluster_table_extractor.py`)
- **Trích xuất ảnh nhúng thô:** `book_pipeline.py embedded-images <file.pdf> --book <ten-sach>` (`extract_all_embedded_images.py`)
- **Xử lý phụ trợ trong `.agents/skills/extract-book-layout/scripts/`:**
  - `attach_figures_to_chunks.py` / `remap_chunk_figures.py`: gắn và ánh xạ lại hình vào chunk.
  - `callout_red_box.py`: phát hiện/gắn khung callout từ PDF (`detect` / `apply`).
  - `vector_bbox_crop.py` / `clipped_text_repair.py`: cắt sát vùng vẽ và sửa ảnh bị cắt chữ.
