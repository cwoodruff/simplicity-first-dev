"""Banned-words and construction audit. Usage: python3 -I audit.py <banned.csv> <file.md>"""
import csv, re, sys
rows = list(csv.reader(open(sys.argv[1], encoding="utf-8-sig")))
text = re.sub(r"<!--.*?-->", "", open(sys.argv[2], encoding="utf-8").read(), flags=re.S)
lines = text.splitlines()
def show(tag, m):
    ln = text.count("\n", 0, m.start()) + 1
    s = max(0, m.start() - text.rfind("\n", 0, m.start()) - 40)
    print(f"{tag:14s} L{ln}: ...{lines[ln-1][s:s+110]}")
n = 0
for r in rows[1:]:
    if len(r) < 2 or r[0] == "Construction" or r[0] == "Punctuation Mark":
        continue
    term = r[1].strip().rstrip(".")
    for m in re.finditer(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", text, re.I):
        n += 1; show("BANNED " + term, m)
checks = {
    "dash": r"[—–]", "curly": r"[“”‘’]",
    "not just/only": r"\bnot (just|only|merely|simply)\b", "rather than": r"\brather than\b",
    "trailing not": r", not [^.,;?!\n]{2,50}[.?!]",
    "neg-assert": r"\b(is|are|was|were|does|do|did|will|can)( not|n't)\b[^.?!\n]{0,90}[.?!] (It|This|That|They|These|The \w+) (is|are|was|were|does|do)\b",
    "framework": r"\bframework", "rule": r"^-{3,}$",
}
for tag, pat in checks.items():
    for m in re.finditer(pat, text, re.I | re.M):
        n += 1; show(tag, m)
print("hits:", n, "| words:", len(text.split()))
