# Essays 2 to 7 changes, 1.0 to 2.0

Draft of November 30, 2026. These are targeted edits to the first-edition text, 189 in all, so the voice stays yours for your rewrite pass. Checked against the final files for Chapters 4, 5, 6, 7, 19, and 23. Ratings: [Certain] checked in a source I opened, [Likely] strong inference, [Guessing] gap filled.

Every essay also gets an "In the book" line, a "Passing This to Your VP?" block, straight quotes, rejoined paragraphs where the PDF split them, and no diamond ornaments in the text. Audit result for all six: 0 hits.

## The 42% claim

[Certain] The CNCF 2025 annual survey report, as fetched and summarized on November 30, says nothing about microservices consolidation. It reports 628 respondents surveyed in September 2025. Its two 42% figures are about CI/CD and KeyCloak. [Certain] CNCF's 2024 survey announcement says service mesh adoption fell from 50% to 42%. Essays 2 and 6 now point to that service mesh figure, the way Chapter 4 does. Chapters 7 and 26 of the published book still carry the consolidation version, so this is an erratum candidate.

## Facts changed

| Essay | Was | Now | Why | Rating |
| --- | --- | --- | --- | --- |
| 2, 4, 6 | Segment: 140 services, three engineers full-time, vague output claim | Past 140 services, most of the time of three engineers, 32 then 46 shared-library improvements | Chapter 4 | Certain |
| 2, 6 | Prime Video: 90%, 5%, "Prime Video was unable to monitor" | One team, one monitoring service, more than 90%, around 5% | Chapter 4 | Certain |
| 2 | 90% of microservices teams batch-deploy | "Many" | Chapter 4 dropped the number | Certain |
| 2 | "A team where 43%" presented as real | "Pictured a team where more than 40%" | Chapter 4 | Certain |
| 2 | McKinsey "research found" | "An often-cited McKinsey model from the 1980s" | The figure isn't in the book, and I believe it comes from a 1983 model | Likely |
| 2 | "The primary source" and "the primary determinant" | "A major source," "a primary determinant" | No source for the superlative | Likely |
| 3 | Google 1.1, Uber 1.8, Dropbox 2.1 year tenures | Cut. The 69% survey figure stays | Chapter 5 dropped them | Certain |
| 3 | 8.25 million workers trained in 2024 | More than a million active AWS certifications by early 2025 | Chapter 5 | Certain |
| 3 | 45-word quotation from Fritzsch | Paraphrase | Long quotation, and it contained a banned word | Certain |
| 4 | CISQ $2.4 trillion, $3.61 million per enterprise | $2.41 trillion. The per-enterprise figure is cut | Chapter 7 | Certain |
| 4 | Debt trajectory 34.5%, 45.5%, 67% | 35%, 46%, 70% | 20% compounding at 15% a year gives 35.0, 46.3, 70.4 | Certain |
| 4 | "95% in just nine years" | "95% by Year 8" | 20% at 25% a year passes 95% in the eighth year | Certain |
| 4 | "90% in seven years" (twice) | "Six years" | 30% at 20% a year is 89.6% after six years and 107% after seven | Certain |
| 4 | Long Cunningham and Solar-Lezama quotations | One short quoted phrase each, rest paraphrased | Chapter 7 quotes only the short phrase | Certain |
| 5 | 66%, 30%, 43% opening statistics | The Harness 33% and 55% figures | Chapter 6 dropped the first three. Chapter 4 keeps the Harness ones | Certain |
| 5 | FinOps grew 46%, 70% of enterprises have a team, 71/61/58% | Cut | Chapter 6 dropped them | Certain |
| 5 | 40% higher waste, 30% to 50% unowned | Stated without the numbers | Chapter 6 dropped them | Certain |
| 5 | $99 billion quarter, all three vendors above 25% | Passed $100 billion, Azure and Google Cloud above 25% | Chapter 6 | Certain |
| 5 | Savings of 10-15%, 20-30%, 60-90% | "Trim the bill" versus "resets it" | Chapter 6 dropped the three ranges | Certain |
| 5 | 37signals saved 60%, e-commerce case saved 85%, "Chapter 19" | Dollar figures from Chapter 6, cited to the book by title | Chapter 6 | Certain |
| 5 | 21% of global energy, 3.7% of emissions | Cut. Aalborg figure attributed | Chapters 6 and 23 | Certain |
| 6 | Meta $70 to 77 billion, stock rose 4% | More than $80 billion into Reality Labs. Stock claim cut | Chapter 7 | Certain |
| 6 | Standish Group percentages | Cut | Chapter 7 dropped them, and the ranges were garbled | Certain |
| 6 | "The Nash Equilibrium analysis from the game theory work in this series" | Rewritten without the reference | That essay isn't in the booklet | Certain |
| 6 | Summary figures 45%, 67%, "69% leave" | 46%, 70%, the survey wording | Match Essays 3 and 4 | Certain |
| 7 | Total Cost of Architecture listed with the wrong five items | The five categories from Essay 1 | Internal consistency | Certain |

## Tone changes worth your eye

- Essay 3 subtitle is now "Why the Expensive Option Is the Rational One."
- Essay 3 opening: the architect "is good at the job." Essay 4: debt is "taken on" by people who "have often moved on." Essay 5: teams "work" the reporting system. Essay 7: the board's objections are "an understandable defense of a career's worth of learning." All four soften a line that blamed a person.
- Essay 6: the signature line is now "Canceling a $1.8 million migration feels like losing $1.8 million in past investment, when in fact it saves $1.8 million in future costs." The old two-sentence version broke the negate-then-assert rule.
- Essay 7: "The Complexity Trap runs on rational actors responding to misaligned incentives. It needs no villains."

## For you to check

- [Certain] The book's Chapter 7 says the 15% trajectory ends near two-thirds and that 25% growth reaches 95% in nine years. The arithmetic gives 70% and eight years. Erratum candidate.
- [Certain] Chapter 4 says FinOps cuts costs 25% to 30%. Chapter 6 says 25% to 40% and names AWS's Cloud Value Benchmark. Decided November 30: the booklet keeps 25% to 30% in Essays 1 and 5, matching Chapter 4. Chapter 6 of the book says 25% to 40%, so the two chapters disagree and one is an erratum candidate. The 25% to 30% figure has no named source in the booklet.
- [Guessing] Essay 2: the Segment dollar estimates, "around 80 employees," "10 to 12 engineers," and the claim about what 37signals does with its savings have no source in the project.
- [Guessing] Essay 2: Reinertsen's 50-to-1, DORA's 100x, and the 15 to 25 minute context switch are unverified by me.
- [Guessing] Essay 4: the 30% of CIOs, 70% of technology leaders, 78% morale, and "two to three times more bugs" figures have no source in the essay. Chapter 7 keeps the bugs line, also without one.
- [Likely] A few negate-then-assert pairs survive that the pattern check can't see. I read each essay once and fixed the ones I found.
- Figures are placed only in Essay 1. The other chapters' figures are in the files you sent and can be added the same way.

## Draft 2 of the PDF, November 30

- Eleven book figures placed in Essays 2 to 6, marked in the essay files with `<!-- FIGURE: book Figure X.Y -->` lines. Keep those lines when you rewrite, or the figures drop out of the build.
- Left out on purpose: book Figure 7.3, which still shows the old 67% endpoint, and Figure 19.4, which shows six record fields where Essay 3 proposes three. Nothing in Chapter 19 matched Essay 7 closely enough.
- New front matter: a second-edition foreword in Woody's voice for him to rewrite, the twenty-minute version, and reading paths by role.
- New bridge page between Essays 3 and 4: Level and Rate.
- New Part Three: five worksheets. The Architecture Tax, Decision Record Cost Fields, Debt Interest, Kill Criteria, Review Board Checklist.
- Not in this draft: Essay 8 and the notes and sources section.
- Audit on all new prose: 0 hits.
