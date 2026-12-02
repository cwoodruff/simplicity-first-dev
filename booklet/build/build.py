"""Build the Economics of Software Architecture booklet (Digital edition).

Usage:  python3 build.py [--final]

Reads essays from ../manuscript-2.0/ when a revised file exists there and
falls back to ../manuscript/ (the first-edition baseline) when it does not.
Writes out/Economics_of_Software_Architecture_Digital.pdf.

One pass through WeasyPrint. Running header, footer and page numbers come
from CSS @page margin boxes in book.css, so there is no multi-pass merge.

Needs: pip install weasyprint markdown
"""
import html
import re
import sys
from pathlib import Path

import markdown
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / "manuscript"
REV = ROOT / "manuscript-2.0"
OUT = HERE / "out"

EDITION = "Second edition"
DRAFT = "--final" not in sys.argv
DRAFT_LABEL = "DRAFT 2.0 (2)  ·  NOT FOR DISTRIBUTION"

ESSAYS = [
    (1, "01_the_architecture_tax"),
    (2, "02_opportunity_cost"),
    (3, "03_the_principal_agent_problem"),
    (4, "04_technical_debt_has_an_interest_rate"),
    (5, "05_the_tragedy_of_the_cloud_commons"),
    (6, "06_the_sunk_cost_architecture"),
    (7, "07_the_governance_trap"),
]

# Subtitle changes agreed for 2.0, applied until the essay itself is revised.
SUBTITLE_OVERRIDES = {3: "Why the Expensive Option Is the Rational One"}

# Book figures cleared by Apress. Key is the figure number named in the
# manuscript placeholder; value is (image file, caption from the book).
FIGURES = {
    "4.1": ("fig-4-1.png", "The same capability, priced twice. Only one of the two prices ever gets asked for."),
    "4.2": ("fig-4-2.png", "Four of the five categories sit below the line. The dashboard shows the fifth."),
    "4.3": ("fig-4-3.png", "FinOps trims the bill. Architecture wrote it."),
    "4.6": ("fig-4-6.png", "The same decision, asked in the language that triggers a budget review."),
    "4.5": ("fig-4-5.png", "Each dimension cuts deeper than the last, and none of them sends an invoice."),
    "5.1": ("fig-5-1.png", "The architect makes the call. The organization carries what it costs."),
    "5.2": ("fig-5-2.png", "The person who makes the ten-year call is gone inside two."),
    "7.1": ("fig-7-1.png", "The four parts of debt. Every loan has a principal, an interest rate, a minimum payment, and a default threshold."),
    "7.2": ("fig-7-2.png", "The workaround cascade. Each workaround is built on the one beneath it, so the stack compounds."),
    "6.1": ("fig-6-1.png", "The oldest problem in economics, wearing a cloud bill."),
    "6.4": ("fig-6-4.png", "A physical commons fails loudly. The cloud commons just bills more."),
    "6.5": ("fig-6-5.png", "FinOps trims cost down to the floor. The architecture is the floor."),
    "6.6": ("fig-6-6.png", "Governed, the cost returns to the team that made the decision."),
    "7.4": ("fig-7-4.png", "The two-system penalty. Mid-migration, the organization pays for both systems at once."),
    "7.5": ("fig-7-5.png", "The only question. Judge an in-flight investment on future benefit against future cost."),
}


def load(slug):
    rev = REV / f"{slug}.md"
    path = rev if rev.exists() else BASE / f"{slug}.md"
    return path.read_text(encoding="utf-8"), path.parent.name


def rejoin(blocks):
    """The baseline came out of a PDF, so some paragraphs are split at page breaks."""
    out = []
    for b in blocks:
        plain = out and not out[-1].startswith(("#", ">", "*", "<", "-", "|"))
        if plain and not re.search(r"[.?!:\"')\]*]$", out[-1]) and re.match(r"[a-z(]", b):
            out[-1] += " " + b
        else:
            out.append(b)
    return out


def essay_html(num, slug):
    text, source = load(slug)
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    blocks = [b for b in blocks if b not in ("> ◆", "◆")]
    blocks = rejoin(blocks)
    title = blocks.pop(0).lstrip("# ").strip()
    subtitle = ""
    if blocks and re.fullmatch(r"\*[^*].*\*", blocks[0]):
        subtitle = blocks.pop(0).strip("*")
    subtitle = SUBTITLE_OVERRIDES.get(num, subtitle) if source == "manuscript" else subtitle
    inbook = ""
    if blocks and blocks[0].startswith("In the book:"):
        inbook = blocks.pop(0)

    body, fig_n, seen_h2 = [], 0, False
    for b in blocks:
        m = re.fullmatch(r"<!--\s*FIGURE:\s*book Figure ([\d.]+).*?-->", b, re.S)
        if m:
            fig_n += 1
            img, cap = FIGURES[m.group(1)]
            body.append(
                f'<figure><img src="figures/{img}" alt="{html.escape(cap)}">'
                f"<figcaption><b>Figure {num}.{fig_n}</b>{html.escape(cap)}"
                f'<span class="credit">From Software Architecture Made Simple (Apress, 2026), Figure {m.group(1)}.</span>'
                "</figcaption></figure>"
            )
            continue
        if b.startswith("## "):
            if seen_h2:
                body.append('<div class="orn">◆</div>')
            seen_h2 = True
        h = markdown.markdown(b, extensions=["tables"])
        if re.fullmatch(r"\*\*[^*]+\*\*", b):
            h = h.replace("<p>", '<p class="callout">', 1)
        body.append(h)

    head = [f'<div class="kicker">Essay {num:02d}</div>', f"<h1>{html.escape(title)}</h1>"]
    if subtitle:
        head.append(f'<p class="subtitle">{html.escape(subtitle)}</p>')
    if inbook:
        head.append('<p class="inbook">' + markdown.markdown(inbook)[3:-4] + "</p>")
    head.append('<div class="rule"></div>')
    return title, subtitle, f'<section class="essay">{"".join(head)}{"".join(body)}</section>', source


def main():
    from matter import front, part_divider, back, toc, forewords, before_you_start, bridge, toolkit

    built = [essay_html(n, s) for n, s in ESSAYS]
    entries = [(n, t, s) for (n, _), (t, s, _, _) in zip(ESSAYS, built)]
    parts = [front(EDITION, DRAFT), toc(entries), forewords(), before_you_start()]
    parts.append(part_divider("Part One", "The Economics<br>of Software<br><span class='r'>Architecture</span>",
                              "Six essays. One argument. Architectural decisions are capital allocation decisions dressed in technical language. Until the profession treats them that way, the bill keeps growing and nobody feels responsible."))
    parts += [h for _, _, h, _ in built[:3]]
    parts.append(bridge())
    parts += [h for _, _, h, _ in built[3:6]]
    parts.append(part_divider("Part Two", "The Governance<br><span class='r'>Trap</span>",
                              "Architecture Review Boards were built to prevent the very complexity they now manufacture. The seventh essay extends the series argument from economics into governance, where the same misaligned incentives operate one layer up."))
    parts.append(built[6][2])
    parts.append(part_divider("Part Three", "The<br><span class='r'>Toolkit</span>",
                              "Five one-page worksheets drawn from the essays. Print them, fill them in, and bring them to the next design review."))
    parts.append(toolkit())
    parts.append(back())
    label = DRAFT_LABEL if DRAFT else ""
    flag = f'<style>@page {{ @bottom-center {{ content: "{label}"; }} }}</style>'
    doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
           "<title>Economics of Software Architecture</title>"
           '<link rel="stylesheet" href="book.css">' + flag + "</head><body>" + "".join(parts) + "</body></html>")
    OUT.mkdir(exist_ok=True)
    (OUT / "book.html").write_text(doc, encoding="utf-8")
    pdf = OUT / "Economics_of_Software_Architecture_Digital.pdf"
    rendered = HTML(string=doc, base_url=str(HERE)).render()
    rendered.write_pdf(pdf)
    print(f"{pdf.name}: {len(rendered.pages)} pages")
    for (n, slug), (_, _, _, source) in zip(ESSAYS, built):
        print(f"  essay {n}: {source}")


if __name__ == "__main__":
    main()
