[huong_dan_dich_sach_cho_nguoi_clone.md](https://github.com/user-attachments/files/35866611/huong_dan_dich_sach_cho_nguoi_clone.md)
# translating-specialized-books-to-VI
dịch sách chuyên nghành dành cho tiếng việt 
# Hướng dẫn Dịch sách Chuyên ngành bằng cách Nhắn tin với AI (Không cần gõ Command Line)

Repo này đã được cấu hình sẵn toàn bộ **quy tắc (`AGENTS.md`, `.agents/rules/`)** và **kỹ năng tự động (`.agents/skills/`)**. Khi người khác `git clone` repo về và mở bằng AI Agent (như **Antigravity**, **Cursor**, **Claude Code**...), họ chỉ cần **nhắn tin tiếng Việt bình thường** — AI sẽ tự biết gọi đúng công cụ, đúng từ điển và đúng quy trình.

---

## 1. Chuẩn bị nhanh (Chỉ làm 1 lần sau khi clone)

1. Mở thư mục repo vừa clone bằng công cụ AI của bạn.
2. Đặt tệp sách cần dịch (`.pdf` hoặc `.epub`) vào thẳng thư mục gốc của repo (nếu muốn dịch cuốn mới), hoặc dùng luôn các cuốn đã bóc sẵn trong thư mục `raw/`.
3. Nhắn câu đầu tiên để AI tự kiểm tra thư viện Python trên máy:
   > *"Kiểm tra giúp tôi môi trường Python và cài các thư viện cần thiết để chạy pipeline bóc tách sách trong repo này nhé."*

---

## 2. Quy trình 4 bước — Chỉ cần copy mẫu tin nhắn

```mermaid
flowchart LR
    B1["1. Nhắn bóc tách sách<br/>(nếu là sách mới)"] --> B2["2. Nhắn kiểm tra tiến độ"]
    B2 --> B3["3. Nhắn dịch từng phần<br/>hoặc dịch hàng loạt"]
    B3 --> B4["4. Nhắn hậu kiểm,<br/>gắn ảnh & ghép thành sách"]
```

### Bước 1: Bóc tách sách mới (Bỏ qua nếu sách đã có sẵn trong `raw/`)
Khi bạn vừa bỏ một file `.pdf` hoặc `.epub` mới vào thư mục gốc, chỉ cần gắn thẻ `@tên-file` (hoặc gõ tên file) và nhắn:

- **Mẫu tin nhắn chuẩn:**
  > *"Hãy bóc tách văn bản, chia chunk và trích xuất toàn bộ hình ảnh (kèm bảng biểu nếu có) cho cuốn `@ten-file.pdf`, đặt tên thư mục sách là `ten-sach`."*
- **Nếu muốn chọn cách tách mục lục hoặc cách xếp ảnh (tùy chọn):**
  > *"Tách cuốn `@ten-file.pdf` theo mục lục cấp 2, ảnh để phẳng (hoặc chia theo từng bài học) giúp tôi nhé."*

*(AI sẽ tự động xử lý các sách dạng LaTeX, O'Reilly, giáo trình Toán nhiều hình vẽ, hoặc sách Educative/Word không có chữ `Figure` — không cần GPU, chỉ dùng CPU nên rất nhanh).*

---

### Bước 2: Xem sách đã dịch đến đâu
Bất cứ lúc nào muốn biết cuốn sách còn bao nhiêu phần chưa dịch, bạn chỉ cần nhắn:
> *"Kiểm tra giúp tôi tiến độ dịch của cuốn `ten-sach` xem còn những phần nào chưa dịch."*

AI sẽ trả về danh sách các phần (chunk) đang chờ dịch tiếp theo.

---

### Bước 3: Nhắn để AI dịch sách
Bạn có thể chọn **dịch từng phần** (để dễ đọc kiểm tra từng khúc) hoặc **nhờ AI dịch liên tục nhiều phần**.

- **Dịch 1 phần tiếp theo (Khuyên dùng khi muốn kiểm soát kỹ):**
  > *"Dịch giúp tôi phần tiếp theo của cuốn `ten-sach` theo đúng từ điển chuyên ngành trong `glossaries/` và lưu vào `output/`."*
- **Dịch một chương hoặc một bài cụ thể:**
  > *"Dịch giúp tôi toàn bộ bài `01_Designing_a_URL_Shortening_service_like_TinyURL` của cuốn `grokking-system-design`."*
- **Dịch hàng loạt nhiều phần cùng lúc:**
  > *"Dịch giúp tôi 5 phần tiếp theo của cuốn `ten-sach` (chạy song song cho nhanh nhé)."*
- **Bổ sung / góp ý thuật ngữ khi thấy AI dịch chưa ưng:**
  > *"Trong cuốn này, từ `sharding` bạn dịch là `phân mảnh dữ liệu` xuyên suốt và cập nhật vào từ điển giúp tôi nhé."*

> [!NOTE]
> Bạn **không cần nhắc lại** việc giữ nguyên code, giữ nguyên công thức toán `$...$` hay không được tóm tắt — AI đã tự đọc các quy tắc này trong `AGENTS.md` và `.agents/rules/`.

---

### Bước 4: Gắn ảnh, kiểm tra lỗi & Ghép thành cuốn sách hoàn chỉnh

- **Khi dịch xong một vài chương (muốn gắn ảnh vào bản dịch và kiểm tra xem có bị mất chữ/vỡ công thức không):**
  > *"Chạy hậu kiểm, tự động gắn hình ảnh vào bản dịch và kiểm tra lỗi cho cuốn `ten-sach` (nguồn PDF là `@ten-file.pdf`)."*
- **Khi đã dịch xong 100% cả cuốn (muốn ghép thành 1 file duy nhất):**
  > *"Kiểm tra lại toàn bộ cuốn `ten-sach` xem đủ 100% chưa rồi ghép thành một file hoàn chỉnh giúp tôi."*
  *(Kết quả sẽ nằm ở `output/ten-sach/ten-sach_VI.md`).*
- **Nếu muốn xuất sang EPUB đọc trên Kindle/iPad (tạo mục lục bấm nhảy trang):**
  > *"Tạo thẻ neo mục lục bấm nhảy trang được cho file `output/ten-sach/ten-sach_VI.md` để tôi chuyển sang EPUB bằng Calibre nhé."*

---

## 3. Một số tình huống hay gặp & Cách nhắn xử lý

| Tình huống | Bạn chỉ cần nhắn cho AI |
| :--- | :--- |
| Ảnh cắt ra bị dính chữ hoặc lẹm viền | *"Kiểm tra ảnh# Specialized Book Translation Guide via AI Chat (No Command Line Needed)

This repository comes pre-configured with all **translation rules (`AGENTS.md`, `.agents/rules/`)** and **automated skills (`.agents/skills/`)**. Once someone runs `git clone` and opens the workspace in an AI coding agent (such as **Antigravity**, **Cursor**, **Claude Code**, etc.), they only need to **chat in plain natural language**—the AI will automatically invoke the right scripts, glossaries, and verification steps.

---

## 1. Quick Setup (One-Time After Cloning)

1. Open the cloned repository folder in your AI agent tool.
2. Place your source book file (`.pdf` or `.epub`) into the root directory of the repo (if adding a new book), or use the books already extracted in `raw/`.
3. Send your first message so the AI verifies your Python environment:
   > *"Please check my Python environment and install any missing packages required to run the book extraction and translation pipeline in this repo."*

---

## 2. 4-Step Workflow — Just Copy & Send Chat Prompts

```mermaid
flowchart LR
    B1["1. Ask AI to extract book<br/>(if adding a new book)"] --> B2["2. Ask AI to check progress"]
    B2 --> B3["3. Ask AI to translate<br/>chunk by chunk or in batches"]
    B3 --> B4["4. Ask AI to postprocess,<br/>merge & export (EPUB/PDF)"]
```

### Step 1: Extract a New Book (Skip if already in `raw/`)
After placing a new `.pdf` or `.epub` file into the repo root, tag `@filename` (or type the filename) and send:

- **Standard prompt:**
  > *"Please extract the text, split it into chunks, and extract all figures (and tables if any) for `@filename.pdf`, using `book-slug` as the book folder name."*
- **Optional TOC / image layout preferences:**
  > *"Split `@filename.pdf` using level-2 TOC headings, and keep extracted images flat (or organized per section) in the output folder."*

*(The pipeline automatically handles LaTeX textbooks, O'Reilly books, math textbooks with per-section figure numbering, and Educative/Word PDFs without `Figure` captions—running purely on CPU with no OCR or GPU required, so it is very fast).*

---

### Step 2: Check Translation Progress
At any time, ask the AI what has been translated and what remains:
> *"Check the translation progress for `book-slug` and list the remaining chunks."*

---

### Step 3: Translate via Chat
You can translate **one chunk at a time** (for careful review) or **in batches**:

- **Translate the next chunk (recommended for quality control):**
  > *"Translate the next pending chunk of `book-slug` using the domain glossary in `glossaries/` and save it to `output/`."*
- **Translate a specific chapter or lesson:**
  > *"Translate the full `01_Designing_a_URL_Shortening_service_like_TinyURL` lesson of `grokking-system-design`."*
- **Translate multiple chunks in parallel:**
  > *"Translate the next 5 chunks of `book-slug` (you can run them in parallel for speed)."*
- **Refine or lock a terminology choice:**
  > *"For this book, always translate `sharding` as `phân mảnh dữ liệu` consistently and update the glossary."*

> [!NOTE]
> You do **not** need to remind the AI to preserve code blocks, keep LaTeX math (`$...$` / `$$...$$`), or avoid summarizing—those rules are automatically enforced via `AGENTS.md` and `.agents/rules/`.

---

### Step 4: Attach Figures, Verify, Merge & Export (EPUB / PDF via Calibre)

- **Attach figures & run quality checks (after translating one or more chunks):**
  > *"Run postprocess for `book-slug` (source PDF: `@filename.pdf`) to attach figures, verify translations, and audit figure crops."*
- **Merge into one complete book (once 100% of chunks are translated):**
  > *"Verify that `book-slug` is 100% translated and merge everything into the final Markdown file."*
  *(The final file is generated at `output/book-slug/book-slug_VI.md`).*
- **Export to EPUB or PDF with Calibre (optional):**
  1. First, ask the AI to generate clickable TOC anchor tags in the merged Markdown file:
     > *"Add clickable Table of Contents anchors to `output/book-slug/book-slug_VI.md` so it is ready for Calibre."*
  2. If you want, you can use **Calibre** to convert `output/book-slug/book-slug_VI.md` into **EPUB** or **PDF**. **Important:** before converting, ask the AI (SI) what needs to be added or configured in **Calibre's Table of Contents settings** (for example, XPath / Level 1–2–3 TOC expressions or Markdown heading detection) so the generated EPUB/PDF keeps a working, clickable Table of Contents:
     > *"I want to convert `output/book-slug/book-slug_VI.md` to EPUB/PDF using Calibre. What settings or expressions do I need to add in Calibre's Table of Contents section so the TOC works properly?"*

---

## 3. Common Situations & What to Message the AI

| Situation | What to message the AI |
| :--- | :--- |
| An extracted figure clips nearby text or cuts off an edge | *"Check the image on page X (or `fig_X_Y`) in `book-slug`—it clipped nearby text/edges. Please inspect and fix the crop."* |
| Raw text contains stray page numbers or garbled symbols | *"Page X in `raw/book-slug/...` has stray page numbers or weird characters. Please clean it up."* |
| Chat gets too long or the AI starts forgetting context | Use `/compact` (or start a new chat and say: *"Check progress for `book-slug` and continue translating the remaining chunks."*). |
| You want thorough, unattended execution for a large task | Use `/goal` along with your translation or verification request. |
 ở trang X (hoặc hình `fig_X_Y`) của cuốn `ten-sach` bị dính chữ/mất nét, bạn sửa lại phần cắt ảnh giúp tôi."* |
| Văn bản bóc từ PDF bị dính số trang hoặc lỗi ký tự lạ | *"Trang X trong file `raw/ten-sach/...` bị dính số trang/ký tự lạ, bạn kiểm tra và làm sạch lại giúp tôi."* |
| Cuộc chat quá dài, AI bắt đầu chậm hoặc hay quên | Gõ lệnh `/compact` (hoặc mở cuộc hội thoại mới rồi nhắn *"Kiểm tra tiến độ cuốn `ten-sach` và dịch tiếp phần còn lại"*). |
| Muốn AI làm cẩn thận, không bỏ sót khi chạy lâu | Dùng `/goal` kèm yêu cầu dịch hoặc sửa lỗi toàn bộ cuốn sách. |
Dịch xong nếu bạn muốn có thể chuyển sang EPUB bằng calibre (PDF cũng được) 


------------------------------------------- English ------------------------------------------------------[huong_dan_dich_sach_cho_nguoi_clone_ENG.md](https://github.com/user-attachments/files/35869611/huong_dan_dich_sach_cho_nguoi_clone_ENG.md)
# Specialized Book Translation Guide via AI Chat (No Command Line Needed)

This repository comes pre-configured with all **translation rules (`AGENTS.md`, `.agents/rules/`)** and **automated skills (`.agents/skills/`)**. Once someone runs `git clone` and opens the workspace in an AI coding agent (such as **Antigravity**, **Cursor**, **Claude Code**, etc.), they only need to **chat in plain natural language**—the AI will automatically invoke the right scripts, glossaries, and verification steps.

---

## 1. Quick Setup (One-Time After Cloning)

1. Open the cloned repository folder in your AI agent tool.
2. Place your source book file (`.pdf` or `.epub`) into the root directory of the repo (if adding a new book), or use the books already extracted in `raw/`.
3. Send your first message so the AI verifies your Python environment:
   > *"Please check my Python environment and install any missing packages required to run the book extraction and translation pipeline in this repo."*

---

## 2. 4-Step Workflow — Just Copy & Send Chat Prompts

```mermaid
flowchart LR
    B1["1. Ask AI to extract book<br/>(if adding a new book)"] --> B2["2. Ask AI to check progress"]
    B2 --> B3["3. Ask AI to translate<br/>chunk by chunk or in batches"]
    B3 --> B4["4. Ask AI to postprocess,<br/>merge & export (EPUB/PDF)"]
```

### Step 1: Extract a New Book (Skip if already in `raw/`)
After placing a new `.pdf` or `.epub` file into the repo root, tag `@filename` (or type the filename) and send:

- **Standard prompt:**
  > *"Please extract the text, split it into chunks, and extract all figures (and tables if any) for `@filename.pdf`, using `book-slug` as the book folder name."*
- **Optional TOC / image layout preferences:**
  > *"Split `@filename.pdf` using level-2 TOC headings, and keep extracted images flat (or organized per section) in the output folder."*

*(The pipeline automatically handles LaTeX textbooks, O'Reilly books, math textbooks with per-section figure numbering, and Educative/Word PDFs without `Figure` captions—running purely on CPU with no OCR or GPU required, so it is very fast).*

---

### Step 2: Check Translation Progress
At any time, ask the AI what has been translated and what remains:
> *"Check the translation progress for `book-slug` and list the remaining chunks."*

---

### Step 3: Translate via Chat
You can translate **one chunk at a time** (for careful review) or **in batches**:

- **Translate the next chunk (recommended for quality control):**
  > *"Translate the next pending chunk of `book-slug` using the domain glossary in `glossaries/` and save it to `output/`."*
- **Translate a specific chapter or lesson:**
  > *"Translate the full `01_Designing_a_URL_Shortening_service_like_TinyURL` lesson of `grokking-system-design`."*
- **Translate multiple chunks in parallel:**
  > *"Translate the next 5 chunks of `book-slug` (you can run them in parallel for speed)."*
- **Refine or lock a terminology choice:**
  > *"For this book, always translate `sharding` as `phân mảnh dữ liệu` consistently and update the glossary."*

> [!NOTE]
> You do **not** need to remind the AI to preserve code blocks, keep LaTeX math (`$...$` / `$$...$$`), or avoid summarizing—those rules are automatically enforced via `AGENTS.md` and `.agents/rules/`.

---

### Step 4: Attach Figures, Verify, Merge & Export (EPUB / PDF via Calibre)

- **Attach figures & run quality checks (after translating one or more chunks):**
  > *"Run postprocess for `book-slug` (source PDF: `@filename.pdf`) to attach figures, verify translations, and audit figure crops."*
- **Merge into one complete book (once 100% of chunks are translated):**
  > *"Verify that `book-slug` is 100% translated and merge everything into the final Markdown file."*
  *(The final file is generated at `output/book-slug/book-slug_VI.md`).*
- **Export to EPUB or PDF with Calibre (optional):**
  1. First, ask the AI to generate clickable TOC anchor tags in the merged Markdown file:
     > *"Add clickable Table of Contents anchors to `output/book-slug/book-slug_VI.md` so it is ready for Calibre."*
  2. If you want, you can use **Calibre** to convert `output/book-slug/book-slug_VI.md` into **EPUB** or **PDF**. **Important:** before converting, ask the AI (SI) what needs to be added or configured in **Calibre's Table of Contents settings** (for example, XPath / Level 1–2–3 TOC expressions or Markdown heading detection) so the generated EPUB/PDF keeps a working, clickable Table of Contents:
     > *"I want to convert `output/book-slug/book-slug_VI.md` to EPUB/PDF using Calibre. What settings or expressions do I need to add in Calibre's Table of Contents section so the TOC works properly?"*

---

## 3. Common Situations & What to Message the AI

| Situation | What to message the AI |
| :--- | :--- |
| An extracted figure clips nearby text or cuts off an edge | *"Check the image on page X (or `fig_X_Y`) in `book-slug`—it clipped nearby text/edges. Please inspect and fix the crop."* |
| Raw text contains stray page numbers or garbled symbols | *"Page X in `raw/book-slug/...` has stray page numbers or weird characters. Please clean it up."* |
| Chat gets too long or the AI starts forgetting context | Use `/compact` (or start a new chat and say: *"Check progress for `book-slug` and continue translating the remaining chunks."*). |
| You want thorough, unattended execution for a large task | Use `/goal` along with your translation or verification request. |




