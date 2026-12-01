"""Apply a list of (old, new) replacements to a manuscript-2.0 essay; each old must occur exactly once."""
import sys
from pathlib import Path
def apply(slug, edits, inbook=None, vp=None):
    p = Path(__file__).resolve().parent.parent / "manuscript-2.0" / f"{slug}.md"
    t = p.read_text(encoding="utf-8")
    bad = 0
    for old, new in edits:
        n = t.count(old)
        if n != 1:
            bad += 1; print(f"  !! {n} matches: {old[:70]}")
            continue
        t = t.replace(old, new)
    if inbook:
        parts = t.split("\n\n", 2)
        t = parts[0] + "\n\n" + parts[1] + "\n\nIn the book: " + inbook + "\n\n" + parts[2]
    if vp:
        t = t.rstrip("\n") + "\n\n### Passing This to Your VP?\n\nPaste this into the email:\n\n> " + vp + "\n"
    p.write_text(t, encoding="utf-8")
    print(slug, "edits:", len(edits) - bad, "applied,", bad, "failed")
