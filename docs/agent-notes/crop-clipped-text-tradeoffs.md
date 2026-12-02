# Tradeoff: chữ bị crop cắt nửa dòng (vd. fig_3 Continuity)

Bối cảnh: mép ảnh còn **nửa dòng** kiểu `jumps from one value to another.` — thường là **thân bài** PDF bị clip cắt ngang, không phải nhãn trục đồ thị.

Ba hướng xử lý sau khi script crop (trục X/Y ẩn) **phát hiện** chữ dính/cắt mép và đẩy sang script OCR.

---

## A — Trim dải chữ cắt (cắt bỏ band)

| | |
|---|---|
| **Làm gì** | OCR/heuristic nhận body prose bị cụt → xóa dải pixel mép (+ vài px trắng) → giữ artwork |
| **Ưu** | Nhanh; PNG “sạch” cho sách VI; không phụ thuộc font/layout PDF; không nhét tiếng Anh vào hình |
| **Nhược** | Mất thông tin dòng đó trên *ảnh* (đã có trong bản dịch MD thì OK); nếu nhầm cắt nhãn trục thật → mất label |
| **Hợp khi** | Chữ cắt là body / caption prose không thuộc artwork (case fig_3) |

## B — Re-clip PDF rồi crop lại (nới / hạ biên)

| | |
|---|---|---|
| **Làm gì** | OCR báo mép bẩn → nới hoặc **thu** clip PDF (hạ `y0` để loại body, hoặc nới nếu nhãn trục bị cụt) → render + `vector_bbox_crop` lại |
| **Ưu** | Nguồn sự thật vẫn là PDF; nhãn trục/`Years since 1900` lấy đủ nét in; nhất quán pipeline hiện có |
| **Nhược** | Cần biết page + clip gốc; side-by-side / multi-panel dễ kéo nhầm cột chữ hoặc panel khác; chậm hơn trim |
| **Hợp khi** | Thiếu **nhãn thuộc hình** (trục, tick, “Years since…”) vì clip hẹp — không phải body |

## C — OCR rồi “điền” chữ thiếu lên PNG

| | |
|---|---|
| **Làm gì** | OCR đọc nửa dòng → suy ra full text → vẽ/in chữ lên ảnh (hoặc inpaint + overlay) |
| **Ưu** | Nghe đúng ý “điền chữ còn thiếu”; không cần PDF nếu chỉ còn PNG |
| **Nhược** | Font/cỡ/baseline khó khớp Stewart; nửa glyph cắt ≠ thiếu ký tự — dễ vẽ chồng xấu; **body Anh** bị “sửa đủ” rồi **nằm mãi trên hình** (sai mục tiêu sách dịch); bảo trì nặng |
| **Hợp khi** | Hiếm: chỉ còn raster, không PDF, và chữ *thuộc* artwork (watermark/nhãn nhúng) — **không** khuyến nghị cho fig_3 |

---

## So nhanh

| Tiêu chí | A Trim | B Re-clip PDF | C OCR điền chữ |
|----------|--------|---------------|----------------|
| Chất lượng hình sách | Cao (sạch) | Cao nhất nếu đúng biên | Thấp–trung (fake text) |
| Body text lẫn vào | Loại được | Loại/tránh được | Dễ **giữ và “làm đủ”** → xấu |
| Nhãn trục bị cụt | Rủi ro nếu trim nhầm | Đúng bài | Tạm được nhưng lệch font |
| Phụ thuộc PDF | Không | Có | Không |
| Độ phức tạp | Thấp | Trung | Cao |
| Thư viện OCR | Chỉ để **phân loại** mép | Phân loại + quyết định nới/thu | Đọc + **sinh** chữ |

---

## Khuyến nghị pipeline

1. Crop + trục ẩn → **flag** mép nghi cắt chữ (`.clip_issues.json`).
2. Script OCR (EasyOCR / pytesseract): phân loại **body** vs **nhãn hình**.
3. Mặc định: **body → A (trim)**; **nhãn hình → B (re-clip)**.
4. **Không** mặc định C; chỉ bật nếu user yêu cầu rõ và không còn PDF.

Case fig_3 hiện tại → **A** (hoặc B thu `y0` lên trên dòng body), không C.

## Quyết định user (2026-11-30)

Chọn **A**: chữ cắt không phải chú thích hình → **cắt bỏ**. Đã trim `fig_3` và thêm script [`clipped_text_repair.py`](../.agents/skills/translate-nonfiction/scripts/clipped_text_repair.py).
