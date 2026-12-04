# Kế hoạch triển khai: Kết hợp chặn tiêu đề từ gốc PDF + khử trùng clip lồng nhau + hậu xử lý crop chọn lọc PNG

**Ngày:** 2026-12-03  
**Mục tiêu:** Giải quyết triệt để lỗi ảnh vector dính tiêu đề in đậm (như `vec_p0212_i001.png` trên trang 212 mục 3.1 *Stewart Calculus*) và lỗi xuất trùng 2 ảnh cho cùng 1 đồ thị, đồng thời bổ sung công cụ hậu xử lý crop lại chọn lọc cho các ảnh PNG đã xuất.

## 1. Nguyên nhân gốc đã xác minh trên trang 212 (`doc[211]`)

1. **Dính tiêu đề in đậm (`MyriadPro-BoldSemiCn`):**
   - 2 dòng tiêu đề lề trái `"Geometric Interpretation"` (`y=402.6..413.4`) và `"of the Constant Multiple Rule"` (`y=413.6..424.4`) có độ dài `< 48` ký tự và bề rộng `< 165pt`, đồng thời chứa font `Myriad` nên bị loại trừ khỏi `obs["prose"]` trong `_build_page_obstacles()`.
   - Khi `_finalize_clip_from_art()` mở rộng lề trên (`art_draw.y0 - 20`), khung crop vươn lên `y=412.6`, ôm luôn dòng `"of the Constant Multiple Rule"` và 1 vệt 2px từ dòng trên.
2. **Trùng clip lồng nhau (`vec_p0212_i001.png` và `vec_p0212_i002.png`):**
   - `_cluster_rects_2d()` tạo 2 cụm rời nhau: cụm ngoài là hệ trục tọa độ `Rect(72.0, 435.6, 200.0, 516.6)` và cụm trong là 2 đường cong `Rect(97.9, 443.9, 158.8, 486.9)` (nằm lọt 100% bên trong cụm ngoài vì khoảng trống tới trục `> 10pt`).
   - `_extract_unlabeled_vector_clips()` xuất cả 2 thành 2 ảnh riêng cho cùng 1 đồ thị.
3. **Hậu xử lý PNG chưa hỗ trợ gọt chọn lọc tiêu đề nhiều dải:**
   - Trên `vec_p0212_i001.png`, các dải mực theo chiều dọc là `(24, 25, h=2px)`, `(31, 52, h=22px)`, và đồ thị chính `(74, 284, h=211px)`.
   - Vì khoảng cách giữa 2 dải trên cùng chỉ là `5px < min_gap=8`, `find_top_body_band_trim()` mặc định bỏ qua. Ngoài ra CLI hiện chỉ nhận 1 `path` đơn lẻ.

## 2. Phạm vi thay đổi

### Phần A — Chặn từ gốc PDF & khử trùng clip (`caption_clip_figure_extractor.py`)
- Tệp: `.agents/skills/extract-book-layout/scripts/caption_clip_figure_extractor.py`
- **Thay đổi 1 (`_build_page_obstacles`):**
  - Bổ sung nhánh nhận diện dòng tiêu đề in đậm nhiều từ (`_is_bold_heading_line(raw, lr, fonts)`):
    - Font chứa `Bold` (không phải `Semibold` ngắn đơn từ), `len(raw) >= 18`, bề rộng `lr.width >= 60`, chứa ít nhất 2 từ chữ cái (mỗi từ `>= 2` chữ cái), không chứa dấu `=` (tránh đụng phương trình/nhãn hàm), không phải `FIGURE` hay panel `(a)`.
    - Đưa các dòng này vào `prose` obstacle để `_clamp_to_obstacles()` chặn khung crop dừng ngay dưới tiêu đề.
- **Thay đổi 2 (`_extract_unlabeled_vector_clips`):**
  - Trước khi sinh clip cho `unclaimed`, lọc bỏ các cụm bị **chứa/chồng lấn mạnh** (`>= 80%` diện tích giao) trong một cụm lớn hơn thuộc `unclaimed` (hoặc `claimed_rects`).
  - Nhờ đó mỗi đồ thị độc lập chỉ xuất đúng 1 ảnh sạch duy nhất.

### Phần B — Hậu xử lý crop chọn lọc PNG (`clipped_text_repair.py`)
- Tệp: `.agents/skills/extract-book-layout/scripts/clipped_text_repair.py`
- **Thay đổi 1 (`find_top_heading_band_trim` + `trim_top_heading_bands_pil`):**
  - Không thay đổi hành vi mặc định của `find_top_body_band_trim()` (an toàn 100% cho pipeline tự động hiện tại).
  - Thêm hàm `find_top_heading_band_trim(ink, max_heading_height=64, max_band_top=64, min_gap=10, white_pad=8)`:
    - Gom cụm các dải mực nhỏ liên tiếp trên cùng (cách nhau `<= min_gap - 1`, ví dụ vệt chữ cắt cụt `2px` + dòng tiêu đề `22px`) thành 1 khối tiêu đề đầu trang; nếu tổng chiều cao khối `<= max_heading_height`, khoảng trắng tới thân ảnh chính `>= min_gap`, và phần thân ảnh còn lại đủ lớn (`>= 2 * heading_h`), trả về tọa độ `new_top` ngay trên thân ảnh chính.
- **Thay đổi 2 (CLI chọn lọc):**
  - Cho phép truyền nhiều đường dẫn file ảnh cùng lúc (`paths`, `nargs="+"`) hoặc `--files-from <list.txt>`.
  - Thêm cờ `--trim-top-heading` (chỉ bật khi người dùng chủ động gọi cho các ảnh bị dính chữ/tiêu đề), `--max-heading-height` (mặc định `64`), và `--dry-run` (in ra vùng sẽ cắt mà không ghi đè file).

## 3. Kế hoạch kiểm thử (TDD: RED → GREEN)

- Tệp test: `tests/test_extract_perf.py`
- **Test 1 (PDF tầng gốc — trang 212 Stewart):**
  - Kiểm tra `_extract_unlabeled_vector_clips(doc[211], [])` chỉ trả về đúng 1 clip cho đồ thị `y=2f(x)`/`y=f(x)` (không trùng 2 clip lồng nhau) và `clip.y0 >= 425.0` (không dính `"of the Constant Multiple Rule"` ở `y=413.6..424.4`), trong khi vẫn giữ trọn nhãn trục `y` (`y=426.6..439.5`) và trục `x`.
- **Test 2 (Hậu xử lý PNG chọn lọc):**
  - Tạo ảnh tổng hợp mô phỏng đúng `vec_p0212_i001.png` (vệt mực 2px ở `y=24..25` + dòng tiêu đề 22px ở `y=31..52` + đồ thị chính `y=74..284`) và kiểm tra `trim_clipped_body_bands_pil(..., trim_top_heading=True)` cắt sạch cả 2 dải trên cùng mà giữ nguyên 100% đồ thị chính; đồng thời kiểm tra ảnh sạch không bị cắt nhầm.
- **Test 3 (Hồi quy toàn bộ):**
  - Chạy lại `python -m unittest discover -s tests -v` (toàn bộ suite cũ + mới phải PASS 100%).
  - Chạy lại extract `trial_3_1` (mục 3.1) để kiểm chứng thực tế số ảnh và chất lượng ảnh trên trang 212.
