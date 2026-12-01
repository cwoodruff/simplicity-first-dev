"""Rebuild the first-edition manuscript as Markdown from the published Digital PDF.

Usage: python3 -I extract_baseline.py <Digital.pdf> <out_dir>

The June 2026 build folder was never saved, so the PDF is the only complete
copy of the first-edition text. This script reads font and position data to
recover headings, bold lead-ins, links and lists, then writes one file per essay.
"""
import re
import sys
from pathlib import Path

import pymupdf

SLUGS = {
    1: "01_the_architecture_tax",
    2: "02_opportunity_cost",
    3: "03_the_principal_agent_problem",
    4: "04_technical_debt_has_an_interest_rate",
    5: "05_the_tragedy_of_the_cloud_commons",
    6: "06_the_sunk_cost_architecture",
    7: "07_the_governance_trap",
}


def kind(span):
    f, sz = span["font"], round(span["size"], 1)
    if "JetBrains" in f and sz <= 8:
        return "skip"
    if "Bebas" in f and sz >= 50:
        return "title"
    if "Bebas" in f and sz >= 28:
        return "h2"
    if sz == 20.0:
        return "h3"
    if sz == 15.0:
        return "subtitle"
    if sz == 14.0:
        return "deck"
    if sz == 11.5:
        return "body"
    return "other"


def page_lines(page):
    links = [(pymupdf.Rect(l["from"]), l.get("uri")) for l in page.get_links() if l.get("uri")]
    lines = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip() or s["text"] == " "]
            if not spans:
                continue
            ks = [kind(s) for s in spans if s["text"].strip()]
            if not ks or all(k == "skip" for k in ks):
                continue
            k = ks[0]
            parts = []
            for s in spans:
                style = "r"
                if k == "body":
                    m = re.search(r"\((\d+) 0 R\)", s["font"])
                    style = STYLE.get(m.group(1) if m else "", "r")
                uri = None
                r = pymupdf.Rect(s["bbox"])
                for lr, u in links:
                    if lr.intersects(r) and (lr & r).get_area() > 0.4 * r.get_area():
                        uri = u
                parts.append((s["text"], style, uri))
            lines.append({"y": l["bbox"][1], "x": l["bbox"][0], "k": k, "parts": parts, "size": spans[0]["size"]})
    lines.sort(key=lambda d: (round(d["y"]), d["x"]))
    # merge fragments that share a baseline
    merged = []
    for ln in lines:
        if merged and abs(merged[-1]["y"] - ln["y"]) < 3 and merged[-1]["k"] == ln["k"]:
            merged[-1]["parts"] += [(" ", "r", None)] + ln["parts"]
        else:
            merged.append(ln)
    return merged


def render(parts):
    out, cur, cur_key = [], "", None
    def flush():
        nonlocal cur, cur_key
        if not cur:
            return
        style, uri = cur_key
        text = cur
        lead = text[: len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        core = text.strip()
        if core:
            if uri:
                core = f"[{core}]({uri})"
            elif style == "b":
                core = f"**{core}**"
        out.append(lead + core + trail)
        cur = ""
    for text, style, uri in parts:
        key = (style, uri)
        if key != cur_key:
            flush()
            cur_key = key
        cur += text
    flush()
    text = re.sub(r"\s+", " ", "".join(out)).strip()
    text = text.replace("** **", " ")
    # a hyphenated compound that wrapped at a line end comes back as "cost- benefit"
    return re.sub(r"(?<=[A-Za-z])- (?=[a-z])", "-", text)


def paragraphs(lines):
    paras = []
    for ln in lines:
        gap_ok = paras and paras[-1]["k"] == ln["k"] and 0 < ln["y"] - paras[-1]["last_y"] < ln["size"] * 2.05
        if gap_ok:
            paras[-1]["parts"] += [(" ", "r", None)] + ln["parts"]
            paras[-1]["last_y"] = ln["y"]
        else:
            paras.append({"k": ln["k"], "parts": list(ln["parts"]), "last_y": ln["y"], "x": ln["x"]})
    return paras


def main(pdf, out_dir):
    doc = pymupdf.open(pdf)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    essays, cur, n = {}, None, 0
    other_pages = {}
    for pn in range(len(doc)):
        lines = page_lines(doc[pn])
        joined = " ".join("".join(p[0] for p in l["parts"]) for l in lines)
        if re.search(r"E S S A Y\s+0", joined):
            n += 1
            cur = n
            essays[cur] = []
        target = essays[cur] if cur else other_pages.setdefault(pn + 1, [])
        if cur and ("A B O U T" in joined or re.search(r"P A R T\s+T W O", joined)):
            cur = None
            target = other_pages.setdefault(pn + 1, [])
        target.append((pn + 1, paragraphs(lines)))
    for num, pages in essays.items():
        md, prev_open = [], False
        for pn, paras in pages:
            for i, p in enumerate(paras):
                text = render(p["parts"])
                if not text or re.search(r"E S S A Y\s+0", text):
                    continue
                k = p["k"]
                if k == "title":
                    md.append("# " + text)
                elif k == "subtitle":
                    md.append("*" + text + "*")
                elif k == "h2":
                    md.append("## " + text)
                elif k == "h3":
                    md.append("### " + text)
                elif k in ("body", "deck", "other"):
                    if k == "deck":
                        text = "> " + text
                    if text.startswith(("◆", "•")):
                        text = "- " + text.lstrip("◆• ").strip()
                    joinable = (
                        prev_open and i == 0 and k == "body" and md
                        and not md[-1].startswith(("#", ">", "*", "-"))
                        and not re.search(r"[.?!:\"”)]$", md[-1])
                    )
                    if joinable:
                        md[-1] += " " + text
                    else:
                        md.append(text)
                prev_open = False
            prev_open = True
        (out / f"{SLUGS[num]}.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
    front = []
    for pn in sorted(other_pages):
        front.append(f"<!-- PDF page {pn} -->")
        for _, paras in other_pages[pn]:
            for p in paras:
                t = render(p["parts"])
                if t:
                    front.append(t)
    (out / "00_front_and_back_matter.md").write_text("\n\n".join(front) + "\n", encoding="utf-8")


STYLE = {}
if __name__ == "__main__":
    # body-font object ids: bold faces. Everything else at 11.5pt is regular or a link.
    STYLE = {"545": "b", "824": "b"}
    main(sys.argv[1], sys.argv[2])
