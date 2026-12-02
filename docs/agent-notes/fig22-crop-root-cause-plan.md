# Plan: Crop FIGURE 22 Stewart (nhãn Ox vs thân bài)

Bản đầy đủ (user quyết định) nằm ở Project store:

`C:\Users\admin\AppData\Local\Cursor\AgentStores\cursor_agent_stores\bc-d9f0fbfe-d077-4f54-82de-91831f3cc614\files\docs\fig22-crop-root-cause-plan.md`

**Trạng thái:** đã implement **#1 + #2 + #3**; smoke fig_22 / fig_9 / fig_10 OK. Chưa commit/push.  
**Thời điểm:** 2026-11-30 (Asia/Saigon)

## Kết luận nhanh

| Vấn đề | Nguyên nhân | Hàm / tham số |
|--------|-------------|----------------|
| Thiếu nhãn Ox `a…d` | Đáy clip bị trần `caption.y0 - 2` trong khi nhãn kết thúc `y1≈211.7` (caption lề trái, nhãn dưới đồ thị) | Pad `_union_drawing_bbox`: `min(caption.y0 - 2, u.y1 + 28)` trong `caption_clip_figure_extractor.py` |
| Thân bài phía trên | Wrap ngắn *“increasing function.”* bị `_expand_for_labels` hút (`art.y0-36`); pad `y0-16` kéo dòng dài; gap pixel body→art = **27 px &lt; `BAND_MERGE_GAP=40`** | `_expand_for_labels`; `BAND_MERGE_GAP` / `_merge_bottom_figure_bands` trong `vector_bbox_crop.py` |

`expand_bbox_until_whitespace` chỉ giữ mực đã có trong clip PDF; không khôi phục nhãn chưa render (`vector_x.below_empty=true`).

## Lever — đã chọn & làm

1. **#1** ✅ Cho `clip.y1` vượt caption khi có nhãn under-Ox (+ `_body_text_below_y0`).  
2. **#2** ✅ Không hút prose phía trên art (+ trần `art_draw.y0 - 20`, `under_ox` ≤ `caption.y1+6`).  
3. **#3** ✅ `BAND_MERGE_GAP` 40→24; từ chối merge band prose full-width trong `_merge_bottom_figure_bands`.

Artifacts: `…/images/09_11_Four_Ways_to_Represent_a_Function/fig_{22,9,10}.png`
