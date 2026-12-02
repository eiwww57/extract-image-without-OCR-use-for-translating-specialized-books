"""Extract Continuity exercise math with better span context."""
import pymupdf

pdf = (
    r"c:\Users\admin\Downloads\EPUB\Calculus Early Transcendentals, Metric Edition "
    r"by Stewart J., Clegg D., Watson S (by Stewart J., Clegg D., Watson S.) "
    r"(z-library.sk, 1lib.sk, z-lib.sk).pdf"
)
doc = pymupdf.open(pdf)
for pno in (158, 159, 160):
    page = doc[pno]
    print(f"\n===== PAGE {pno} blocks (y-sorted lines) =====")
    lines = []
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans") or []
            raw = "".join(s.get("text", "") for s in spans)
            fonts = ",".join(sorted({s.get("font", "")[:12] for s in spans}))
            y0 = line["bbox"][1]
            lines.append((y0, raw, fonts))
    lines.sort(key=lambda t: t[0])
    for y0, raw, fonts in lines:
        if not raw.strip():
            continue
        print(f"{y0:6.1f} [{fonts}] {raw!r}")
doc.close()
