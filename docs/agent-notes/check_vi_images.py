import re
from pathlib import Path

p = Path(r"output/computer-networking-top-down-8th/computer-networking-top-down-8th_VI.md")
t = p.read_text(encoding="utf-8")
refs = re.findall(r"\]\((images/[^)]+)\)", t)
root = p.parent
missing = sorted({r for r in refs if not (root / r).exists()})
print(f"refs {len(refs)} unique {len(set(refs))} missing {len(missing)}")
print("\n".join(missing[:20]))
