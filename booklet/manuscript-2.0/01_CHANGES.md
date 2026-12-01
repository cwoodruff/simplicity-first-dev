# Essay 1 changes, 1.0 to 2.0

Draft of November 30, 2026. Checked against the final Chapter 4 and Chapter 23 files. Ratings: [Certain] checked in a source I opened, [Likely] strong inference, [Guessing] gap filled.

## Facts changed to match the published book

| Was | Now | Why | Rating |
| --- | --- | --- | --- |
| $44.5 billion waste "in 2025 alone," no source | Attributed to Harness, FinOps in Focus 2025, stated as that year's projection | Chapter 4 names the source. The year has ended | Certain |
| Broader waste 28% to 35% | 27% to 35% | Chapter 4 | Certain |
| FinOps adoption grew 46% in 2025 | Cut | Chapter 4 dropped it | Certain |
| 71%, 61%, 58% developer statistics | Replaced with the 55% guesswork figure | Chapter 4 | Certain |
| "A team tracked" 43% and 21% | "Picture a team": more than 40%, about a fifth | Chapter 4 presents this as an illustration | Certain |
| O'Reilly 60/60 rule, Gartner 55% to 80%, the 89% figure | Cut, replaced with the general research range | Chapter 4 dropped all three | Certain |
| "One engineering director described" the three-month cliff, a quarter of hires leaving | Illustrative, no fraction | Chapter 4 presents this as an illustration | Certain |
| Prime Video: 90%, "just 5%" | More than 90% for that service, around 5%, plus a scope paragraph | Chapter 4 and your standing correction | Certain |
| 37signals: Pure Storage already bought, storage under $200,000 | $1.3 million was S3 under contract, Pure Storage was the plan | Chapter 4 | Certain |
| Segment: 140 services, more shipped than the whole team the year before | Past 140 services, 32 then 46 shared-library improvements | Chapter 4 | Certain |
| 42% of adopters consolidating, "nearly half the industry" | Service mesh adoption fell from 50% to 42% (CNCF 2024 survey) | Chapter 4, and CNCF's own announcement says the same | Certain |
| Service mesh 18% to 8% | Cut | Chapter 4 dropped it, and I found it only in a secondary blog | Likely |
| 90% of microservices teams batch-deploy | "Many organizations" | Chapter 4 dropped the number | Certain |
| "costs 4x" in the distributed decision section | "several times" | No source for 4x | Likely |
| IT at 21% of global energy by 2030, internet at 3.7% of emissions | Cut | Your Chapter 16 fact-check | Certain |
| 20% more CPU, 44% more energy, stated flat | Attributed to Aalborg, with the Berry 2024 caveat | Chapter 23 | Certain |

## Added

- "In the book" line under the subtitle.
- Chapters 3, 8, and 10 named for the three filters.
- Essay 7 in "What Comes Next." Essay 8 goes in once it exists.
- Pointer to the toolkit worksheet.
- "Passing This to Your VP?" block.
- Four figure placeholders for book Figures 4.1, 4.2, 4.3, and 4.6.

## Style

- Baseline audit: 21 hits. Revised: 0.
- Thirteen negate-then-assert pairs, three "rather than," one "not just," and three trailing ", not Y" contrasts rewritten.
- Two paragraphs that the PDF split across pages are rejoined.
- The diamond ornaments between sections are removed from the text. The renderer should draw them.
- "Six-part series" is now "this collection."

## Open

- [Likely] The claim that 42% of adopters are consolidating looks like a garbled retelling of the service mesh figure. Chapter 4 uses the service mesh version. Chapters 7 and 26 of the published book use the consolidation version. Essays 2, 5, and 6 of the booklet use it too. Open the CNCF report before the next essay.
- [Guessing] "Many organizations" still release their services together. Chapter 4 says "a large share" with no source. I kept the claim and dropped the number.


## Woody's rewrite, November 30 evening

The essay file now carries Woody's rewritten text. The earlier draft is kept beside it as `01_the_architecture_tax.draft-a.md`. Length went from 4,062 to 4,573 words.

Repairs applied to the rewrite, each one reversible:

| Was | Now | Why |
| --- | --- | --- |
| Essay 5 and Essay 6 entries fused into one broken paragraph in "What Comes Next" | Two entries. Essay 5 uses the rewrite's wording. Essay 6 uses the earlier draft's wording | The paste was corrupted and the Essay 6 title was lost |
| "We hit our account limits" | "The team hit its account limits" | The first person puts the author on Amazon's team |
| "The TCA (Total Cost of Ownership)" | "The estimated TCA" | TCA is Total Cost of Architecture |
| "No one would approve an architecture the way a CFO would" | "No single person approves the architecture the way a CFO approves" | The rewrite reversed the meaning |
| "the split between distributed teams is again and again" | "finds the split distributed teams find again and again" | Garbled sentence |
| "a full-time job for three engineers" | "most of the time of three full-time engineers" | Chapter 4 |
| "fairly standard figures taken from a variety of different teams" | "round figures drawn from typical deployments" | The rewrite implied measured data. Chapter 4 says typical deployments |
| "Put the edge cases on the budget" | "on a budget" | Opposite meaning |
| "folks," "rather than," "as a result," "on the other hand," "as a professional standard" | Reworded | Banned-list hits |
| "2AM," "$ 65k," "25%-30 %," "60- 90%," "$ 340k," curly quotes | Normalized | Spacing and the named filter's spelling |
| organisation, programmes, whilst, analysed, authorised, centres, synchronisation | US spellings | The text mixed both, and the book is US |

Left as written, flagged for Woody: "CV," "circa," "what on earth are you going to do," the back-burner line in Primary Path First, and the intensifiers (absolutely 9, really 7, simply 11, actually 13, completely 5, very 14).

Audit after repairs: 0 hits.
