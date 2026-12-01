"""Copy a baseline essay into manuscript-2.0 with PDF artifacts cleaned up.
Usage: python3 -I prep.py <slug>   (strips ornaments, rejoins page-split paragraphs)"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
slug = sys.argv[1]
blocks = [b.strip() for b in re.split(r"\n\s*\n", (root / "manuscript" / f"{slug}.md").read_text(encoding="utf-8")) if b.strip()]
out = []
for b in blocks:
    if b in ("> ◆", "◆"):
        continue
    plain = out and not out[-1].startswith(("#", ">", "<", "- ", "|")) and not re.fullmatch(r"\*[^*].*[^*]\*", out[-1])
    if plain and not re.search(r"[.?!:\"')\]*”]$", out[-1]) and re.match(r"[a-z(]", b):
        out[-1] += " " + b
    else:
        out.append(b)
text = "\n\n".join(out) + "\n"
for a, b in (("“", '"'), ("”", '"'), ("’", "'"), ("‘", "'")):
    text = text.replace(a, b)
(root / "manuscript-2.0" / f"{slug}.md").write_text(text, encoding="utf-8")
print(slug, len(text.split()), "words")
