# Economics of Software Architecture: booklet source

Rebuilt November 30, 2026. The June 2026 build folder lived in a chat sandbox and was never saved, so this folder is now the source of record.

## What is here

- `manuscript/` holds the first-edition text as Markdown, one file per essay, plus front and back matter. It was recovered from the published Digital PDF, so it matches what readers have today. Treat it as the 1.0 baseline. Commit it before any 2.0 edits so every change shows up as a diff.
- `manuscript-2.0/` holds revised essays. Essay 1 is there now.
- `scripts/extract_baseline.py` is the script that recovered the text. Run it again only if you need to re-derive the baseline from the PDF.
- `scripts/audit.py` runs the banned-words and construction check on one file.

Recovered: headings at three levels, essay subtitles, deck paragraphs (as block quotes), bold lead-ins and pull quotes, and the five inline links. Word count is 26,232 against 26,667 in the PDF, and the gap is the running header and footer on 100-odd pages.

Not yet checked by a person: paragraph joins across page breaks, and compounds that wrapped at a line end. Read each essay once against the PDF before trusting it line by line.

## Building the PDF

`build/` holds the renderer, rebuilt November 30, 2026.

    pip install weasyprint markdown
    python3 build/build.py            # draft, with a DRAFT label in the footer
    python3 build/build.py --final    # no draft label

It writes `build/out/Economics_of_Software_Architecture_Digital.pdf`. For each essay it uses the file in `manuscript-2.0/` when one exists and the 1.0 file in `manuscript/` when it does not, and it prints which one it used.

- One pass through WeasyPrint. The running header, footer, and page numbers come from CSS `@page` margin boxes in `build/book.css`. The June build needed three Chromium passes merged with pypdf, and none of that is needed now.
- `build/matter.py` holds the cover, title pages, contents, both forewords, the twenty-minute version, reading paths, the bridge before Essay 4, part dividers, the toolkit worksheets, and back matter. The June 2026 foreword lives in `build/foreword_2026_06.html`.
- A line such as `<!-- FIGURE: book Figure 4.2 ... -->` in an essay places a book figure. The image and caption are registered in `FIGURES` in `build.py`, and the image lives in `build/figures/`.
- Fonts: Bebas Neue and JetBrains Mono are in `build/fonts/`. Source Sans 3 must be installed on the machine.

Differences from the June edition: page numbers count from the cover (the June edition started at 1 on the contents page), and only the Digital edition exists so far. Print and Trade 6x9 need their own stylesheets.

Palette: #0D0D0D background, #E31B23 red. Print used #FBFAF7 and #C8161E.

The plan for the second edition is in the Claude project as `claude/Economics_Booklet_Second_Edition_Plan.md`.
