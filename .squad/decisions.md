# Squad Decisions

## Completed Phases

### Decision: Phase 1 ("Truth Pass") Closeout
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T12:58:47.201-04:00
- **Status:** Completed

Phase 1 ("Truth Pass") milestone is now closed. All 4 credibility-fix issues (#1, #2, #3, #4) are resolved and verified.

**Issues Closed:**
| Issue | Title | Owner | Status |
|-------|-------|-------|--------|
| #1 | Fix pricing contradiction | Trinity | ✓ Merged (PR #12) |
| #2 | Fix book parts count | Trinity | ✓ Merged (PR #12) |
| #3 | Remove banned words | Trinity | ✓ Merged (PR #12) |
| #4 | Run full site audit | Tank | ✓ Verified |

**Outcome:** PR #12 ("fix: phase 1 truth-pass copy credibility leaks") merged to `dev`, resolving #1–#3 in a single grouped commit. Tank's audit (#4) confirmed zero banned-words violations post-merge.

**Key Insight:** Phase 1 work was purely editorial — no code changes, no dependencies, high-quality copy review. Delivery was fast and parallel-safe because each issue touched isolated text.

**Next:** Phase 2 ("Hero Discipline") can now proceed. Issues #5–#7 are queued and ready for assignment.

### Decision: Phase 1 — Truth Pass Issue Assignment & Sequencing
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T12:20:47.659-04:00
- **Status:** Executed

Triaged and assigned all 4 Phase 1 ("Truth Pass") issues from the GitHub milestone. Created squad member labels and routed work per team routing rules.

**Assignment:**
- **#1 Fix pricing contradiction** → Trinity (Frontend Dev)
- **#2 Fix book parts count** → Trinity (Frontend Dev)
- **#3 Remove banned words from site copy** → Trinity (Frontend Dev)
- **#4 Run full site copy audit** → Tank (Tester)

**Rationale:** All 4 issues can start in parallel. No cross-layer dependencies; each is isolated page/copy change.

### Decision: Tank Phase 1 Audit — Banned-Words Violations
- **Author:** Tank (Tester)
- **Date:** 2026-06-05T12:20:47.659-04:00
- **Status:** Audit Complete

Banned-words audit completed across all primary pages (Index, Manifesto, AI, Assessment) and essay markdown.

**Violations Found: 2 words across 3 instances, all in Index.cshtml:**
1. "cutting-edge" — line 626 (essay preview card fallback text)
2. "robust" — line 633 (essay preview card fallback text)
3. "robust" — line 813 (author bio paragraph)

**Impact:** High on lines 626, 633 (visible on front page); Critical on line 813 (author bio, trust-building point).

**Fix Owner:** Trinity (copy). Single focused edit of three phrases achieves full compliance.

**Audit Scope:** Index.cshtml, Manifesto.cshtml, AI.cshtml, ArchAssessment.cshtml, manifesto.md, Essays/* — No violations in Manifesto.cshtml, AI.cshtml, ArchAssessment.cshtml, or essay markdown.

### Decision: Phase 2 ("Hero Discipline") Closeout
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T21:07:09.893-04:00
- **Status:** Completed

Phase 2 ("Hero Discipline") milestone is now **closed**. All 3 hero issues (#5, #6, #7) are resolved and verified.

**Issues Closed:**
| Issue | Title | Owner | Status |
|-------|-------|-------|--------|
| #5 | Strip generic paragraph from hero sections | Trinity | ✓ Resolved (PR #13) |
| #6 | Standardize all four heroes on Assessment template | Trinity | ✓ Resolved (PR #13) |
| #7 | Fix floating logo collision in hero | Trinity | ✓ Resolved (PR #13) |

**Outcome:** Trinity delivered all 3 hero discipline issues grouped into a single coordinated pass on draft PR #13 (squad/5-phase2-hero-pass):

- **Heroes standardized:** Index, Manifesto, AI, and Assessment pages all follow consistent kicker/headline/subline/stats/buttons structure
- **Generic boilerplate removed:** Tighter, proof-driven copy replaces filler language
- **Logo collision fixed:** Video repositioned below hero section; no floating overlap
- **Responsive layout validated:** Desktop and mobile viewports tested; layout holds
- **Brand consistency verified:** All 4 heroes align on visual treatment and tone

**Key Insight:** Like Phase 1 (Truth Pass), Phase 2 grouping editorial/UX work by common concern (hero discipline) reduced review overhead and ensured consistent delivery. Grouping similar fixes on one branch scales well for cohesive front-end improvements.

**Next:** Phase 3 ("Method in 60s") is now ready to proceed. Issues #8–#9 queued.

### Decision: Phase 2 ("Hero Discipline") Issue Assignment & Sequencing
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T13:01:28.925-04:00
- **Status:** Executed

Triaged and assigned all 3 Phase 2 ("Hero Discipline") issues from the GitHub milestone. All assigned to Trinity as one coordinated hero pass.

**Issues Assigned:**
| Issue | Title | Owner | Status |
|-------|-------|-------|--------|
| #5 | Strip generic paragraph from hero sections | Trinity | squad:trinity |
| #6 | Standardize all four heroes on Assessment template | Trinity | squad:trinity |
| #7 | Fix floating logo collision in hero | Trinity | squad:trinity |

**Rationale:** All three issues are frontend-only fixes. Per routing, Page UX and forms route to Trinity. These form a coherent hero discipline pass with shared context (Assessment page and hero sections), low cross-dependency, and reduced review overhead when grouped.

**Acceptance Criteria:**
- Generic paragraph language removed from all hero sections
- Assessment page hero sections follow established template pattern
- Logo collision resolved; no regression on other sections
- Desktop and mobile viewports tested; responsive layout holds
- Brand consistency verified across all four heroes

**Key Insight:** Hero discipline is a single coherent improvement. Grouping reduces cognitive overhead and improves consistency review, similar to Phase 1 Truth Pass.

### Decision: Phase 3 ("Method in 60 Seconds") Closeout
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T21:40:40.114-04:00
- **Status:** Completed

Phase 3 ("The Method in 60 Seconds") milestone is now **closed**. All 2 method-section issues (#8, #9) are resolved and verified in draft PR #14.

**Issues Closed:**
| Issue | Title | Owner | Status |
|-------|-------|-------|--------|
| #8 | Add "The Method in 60 Seconds" section with Three Filters cards | Trinity | ✓ Resolved (PR #14) |
| #9 | Compress and demote philosophy blockquotes | Trinity | ✓ Resolved (PR #14) |

**Outcome:** Trinity delivered all 2 method-section issues grouped into a single coordinated pass on draft PR #14 (`squad/8-phase3-method-pass`):

- **Method section added:** Complexity Trap intro (one sentence) + Three Filters cards (2 AM Test, Half-Rule, Primary Path First) with diagnostic questions
- **Cards positioned:** Directly under hero, before philosophy blockquotes — no scroll required on desktop
- **Philosophy compressed:** Four lengthy blockquotes reduced to tight "Why Complexity Wins" band, repositioned below method section
- **Reader flow optimized:** hero → method → economics → philosophy → rest (honors "knowledge quickly" principle)
- **Responsive validated:** Desktop, tablet, mobile layouts tested; all viewports hold
- **Brand consistency:** Card design aligned with Simplicity-First (near-black canvas, red accents, Bebas/JetBrains Mono)

**Key Insight:** Like Phase 1 (Truth Pass) and Phase 2 (Hero Discipline), Phase 3 grouping information-architecture and narrative-flow work by common concern reduced review overhead and ensured consistent delivery. The pattern demonstrates that editorial/UX work at this scale (2–4 related issues) ships faster and more coherently when grouped into single coordinated passes.

**PR Status:**
- **PR #14:** Draft, stacked on PR #13 (Phase 2 hero pass)
- **Branch:** `squad/8-phase3-method-pass`
- **Merge readiness:** Ready for merge once Phase 2 (PR #13) lands to `dev`
- **Commit:** Single commit from Chris + Copilot with Phase 3 work and Trinity squad decision document

**Next:** Phase 4 ("Flow & Conversion") is queued and ready for triage once Phase 3 PR #14 merges.

### Decision: Phase 3 ("Method in 60 Seconds") Triage & Assignment
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T21:19:39.121-04:00
- **Status:** Executed

Triaged GitHub milestone "Phase 3: The Method in 60 Seconds" (2 issues) and assigned both to Trinity as a coordinated UX/content pass.

**Issues Assigned:**
| Issue | Title | Owner | Sequence | Status |
|-------|-------|-------|----------|--------|
| #8 | Add "The Method in 60 Seconds" section with Three Filters cards | squad:trinity | PRIMARY | Ready to start |
| #9 | Compress and demote philosophy blockquotes | squad:trinity | SECONDARY | Ready to start |

**Triage Rationale:** Both issues are pure page UX/content work (information architecture redesign + card layout + copy writing). Per `.squad/routing.md`, page UX and forms → Trinity. No backend, data, or code-logic dependencies.

**Sequencing:**
- **#8 (PRIMARY):** Add Three Filters card section below hero; removes scroll depth; reader reaches method immediately post-hero
- **#9 (SECONDARY):** Compress philosophy blockquotes; depends on #8 merge but can draft in parallel

**Pattern Observation:** Phase 3 mirrors Phase 1 (Truth Pass) and Phase 2 (Hero Discipline) — grouped editorial/UX work by common concern. This strategy consistently delivers reduced review overhead, consistent brand voice, and atomic verifiable completion.

**Acceptance Criteria:**
- **#8:** Three equal-width cards (responsive); Complexity Trap intro one sentence; brand-consistent styling; no scroll on desktop
- **#9:** Blockquotes reduced and repositioned; flow validated; word count significantly reduced; responsive tested

**Next:** Trinity picks up #8 immediately. Both available in parallel; Trinity sequences as needed.

### Decision: Phase 4 ("Flow and Conversion") Closeout
- **Author:** Neo (Lead)
- **Date:** 2026-12-03
- **Status:** Completed

Phase 4 ("Flow and Conversion") milestone is now **closed**. Both flow issues (#10, #11) are resolved and closed.

**Issues Closed:**
| Issue | Title | Owner | Status |
|-------|-------|-------|--------|
| #10 | Resequence homepage narrative spine | Trinity | ✓ Closed (PR #16) |
| #11 | Make content visible by default; treat scroll-reveal as enhancement | Trinity | ✓ Closed (PR #16) |

**Outcome:** Trinity shipped both issues as a single coordinated pass in PR #16 ("feat: phase 4 flow and conversion pass"), branch `squad/10-phase4-flow-pass`, merged 2026-06-06T12:25:03Z (merge commit `9f61ae1`).

**Redesign status:** The four-phase brand redesign (Phases 1–4) is complete. No redesign issues remain open. The Phase 4 Triage & Assignment entry has moved from Active Decisions to Completed Phases (below).

**Since then (context, not Phase 4 scope):** Later work on `main` shifted focus beyond the redesign plan:
- PR #17: centered the site on the published book
- PR #18: book launch
- PR #21: media kit page; front page reordered around speaking and consulting
- PR #22: 50/100/200-word bios added to the media kit (merged 2026-12-03)
- PR #23: detailed speaking topics with htmx modal added to the media kit (merged 2026-12-03)

**Next:** No further redesign phases are queued. New work should be triaged against the current book/speaking/consulting focus, not the original four-phase plan.

### Decision: Phase 4 ("Flow and Conversion") Triage & Assignment
- **Author:** Neo (Lead)
- **Date:** 2026-06-06T05:59:17.229-04:00
- **Status:** Executed

Triaged GitHub milestone "Phase 4: Flow and Conversion" (2 issues) and assigned both to Trinity as a coordinated narrative/UX pass.

**Issues Assigned:**
| Issue | Title | Owner | Sequence | Status |
|-------|-------|-------|----------|--------|
| #10 | Resequence homepage narrative spine | squad:trinity | PRIMARY | Ready to start |
| #11 | Make content visible by default; treat scroll-reveal as enhancement | squad:trinity | SECONDARY | Ready to start |

**Triage Rationale:** Both issues are pure page UX/information architecture work. Per `.squad/routing.md`, page UX and forms → Trinity. Form a coherent "flow and conversion" pass with shared context (homepage narrative spine), no cross-layer dependencies, and reduced review overhead when grouped.

**Sequencing:**
- **#10 (PRIMARY):** Resequence homepage to follow narrative spine (hook → method → economics → proof → book → author → CTA). Demote competing CTAs to secondary visual weight.
- **#11 (SECONDARY):** Make all sections visible by default (no scroll-reveal gating). Treat fade-in animations as progressive enhancement.

Both can start in parallel. #11 logically waits for #10 merge but can draft in parallel.

**Pattern Observation:** Phase 4 mirrors Phase 1 (Truth Pass), Phase 2 (Hero Discipline), and Phase 3 (Method in 60s) — grouped UI/content/narrative work by common concern reduces review overhead and ensures atomic verifiable completion. Grouping similar concerns into single coordinated passes improves velocity and coherence for UI/content work.

**Acceptance Criteria:**
- **#10:** Primary CTA identified per audience; homepage sections reordered to follow narrative spine; competing CTAs demoted; smooth transitions; mobile flow tested; "one story" thesis verified
- **#11:** All sections visible by default; scroll-reveal as progressive enhancement; tested with JavaScript disabled; no empty bands in static renders; prefers-reduced-motion respected

**Next:** Trinity picks up #10 immediately. Both available in parallel. Expect single coordinated PR on `squad/10-phase4-flow-pass` following pattern established by Phases 1–3.

### Decision: Brand Redesign Plan Decomposition into GitHub Issues
- **Author:** Neo (Lead)
- **Date:** 2026-06-05T12:13:24.493-04:00
- **Status:** Implemented

Decomposed the Simplicity-First Brand Redesign Plan (4 phases, 62 lines) into 11 GitHub issues, organized by phase. Milestones created as phase containers. Issues include concrete acceptance criteria, references to plan sections, and enough detail for implementation without constant plan re-reading.

**Phases & Issue Mapping:**
- **Phase 1 (Truth Pass):** 4 issues — fix pricing, book parts, banned words, site audit
- **Phase 2 (Hero Discipline):** 3 issues — strip generic copy, standardize templates, fix logo collision
- **Phase 3 (Method in 60s):** 2 issues — add filters card section, compress philosophy quotes
- **Phase 4 (Flow & Conversion):** 2 issues — resequence narrative, enable content visibility

**Key choices:** One issue per discrete user-visible outcome; acceptance criteria prioritize verifiability; phase dependencies and rationale documented in issues.

---

## Active Decisions

### Decision: Media Kit Review — REJECT (main 7b36150)
- **Reviewer:** Tank (Tester)
- **Date:** 2026-12-03 (recorded 2026-12-03T23-04-44)
- **Verdict:** REJECT (review only; no code changed)
- **References:** Tank, Trinity, PR #21, PR #22, PR #23, PR #25, PR #26

**Ship blockers:**
1. Six [TODO] placeholders plus "Placeholder" headshot alt text are live on simplicity-first.dev/media-kit (MediaKit.cshtml.cs:63-67, :155, :165-167).
2. Headshot files (wwwroot/media-kit/headshot-{1,2}[-hires].png) are blank #333 rectangles.
3. Past stages is empty while bios name NDC, VSLive, KCDC, CodeMash (MediaKit.cshtml.cs:49,54 vs :155).
4. site.js:80-90 smooth-scroll handler cancels anchor clicks without moving focus, breaking the skip link sitewide (WCAG 2.4.1).
5. Amazon short link https://a.co/d/02Ohqcuv unconfirmable via HEAD; needs a manual check or a canonical amazon.com/dp/ASIN link.

**Notable non-blockers:** live region outside the modal dialog (copy status likely not announced); sticky close button overlaps ~28px of text at 375px; .NET Foundation/INETA/PASS board claims need owner confirmation; personal live.com contact address; book-cover-hires.jpg is not high-res; homepage footer still says Christopher Woodruff instead of Woody Technology Studio LLC.

**Passed:** contrast on mono labels (>=5.3:1), heading order, modal aria-labelledby, alt="" on talk images, anchors, local files, ISBNs, page count, year, bio word counts, banned-words list.

**Revision routing (per reviewer lockout):** the original author may not self-revise. Suggested: Trinity for the page and copy fixes, and the owner (Woody) for the headshots, past stages, offers and board claims.

**Update (2026-12-03):** Headshot findings (placeholder captions/alt text and blank headshot downloads, ship blocker 2) were resolved by PR #28 (main 4cc8291), which replaced the placeholders with real headshots. Remaining blockers are in revision (Trinity, branch fix/media-kit-a11y) or awaiting owner content.

### Decision: Media Kit A11y Fixes Re-review — APPROVE (f35a6b9)
- **Reviewer:** Tank (Tester). **Author:** Trinity.
- **Date:** 2026-12-03
- **Verdict:** APPROVE. This is a static review: the sandbox blocked localhost, so nothing was tested in a browser.
- **References:** Tank, Trinity, f35a6b9, fix/media-kit-a11y

All six requirements are met on code reading:
1. Skip link and in-page anchors move focus and respect reduced motion (site.js:79-103, site.css:249-252).
2. A live region inside the dialog, outside the htmx swap target, announces "Copied".
3. The modal close button no longer overlaps text at small widths.
4. The bio copy buttons are named "Copy 50/100/200-word bio".
5. The homepage footer says Woody Technology Studio LLC.
6. The stale IsDraft comment is removed.

`dotnet build` passes and `node --check site.js` passes.

**Advisories, all pre-existing or optional:**
- Error.cshtml and Subscribers.cshtml have no #main-content skip target.
- The [tabindex="-1"]:focus outline rule is broad.
- Homepage section headings sit under the fixed nav (needs scroll-mt).
- The dialog live region text is not cleared on close.
- Links to other pages and Back-button focus are not covered.

**Manual checks before release:** skip link and VoiceOver on 5 pages; reduced motion; mobile menu at 375px; VoiceOver "Copied" in the modal; modal layout at 375, 640 and 1024px; focus return on Escape, X and backdrop (including Safari); bio button names in the VoiceOver rotor; homepage footer visual check.

**Media kit still blocked on owner content:** past stages, three offer descriptions, the Amazon link and the board claims.

**Update:** Merged to main via PR #29 (0250f5b).

### Decision: A11y Follow-ups Review — APPROVE (b242a39)
- **Reviewer:** Tank (Tester). **Author:** Trinity.
- **Date:** 2026-12-03
- **Verdict:** APPROVE. This was a static review; the user will check it in a browser.
- **References:** Tank, Trinity, b242a39, fix/a11y-followups

All four requirements are met:
1. Error.cshtml:7,28 and Subscribers.cshtml:4,40 now have main#main-content. There is no nested main, CRLF line endings and the BOM are preserved, and there is no churn beyond those lines.
2. The focus-outline suppression is narrowed to [data-anchor-target]:focus (site.css:244-248). site.js:100-103 sets the attribute only when it adds tabindex.
3. All homepage in-page targets have scroll-mt-20 (80px), which clears the nav at about 72px. #buy already has scroll-mt-24.
4. The live region is cleared on the dialog close event (site.js:187-192), which covers Escape, the X button and a backdrop click.

`dotnet build` passes with 0 errors (NU1903 warnings were already there) and `node --check site.js` passes.

**Advisories:**
- The 50ms announceCopy timer can re-set the text if the dialog closes inside that window.
- In-page targets on the AI, ArchAssessment and Manifesto pages have not been checked for scroll margin.
- NU1903 warning on System.Security.Cryptography.Pkcs 10.0.0.

### Decision: Media Kit Re-review — REJECT (main 32ddc77)
- **Reviewer:** Tank (Tester)
- **Date:** 2026-12-03
- **Verdict:** REJECT. Static review; localhost was blocked. `dotnet build` passes.
- **References:** Tank, Trinity, PR #28, PR #29, PR #30, PR #31, PR #32

**Original blockers:**
1. [TODO] placeholders: **OPEN**. 4 of 6 remain and they render: MediaKit.cshtml.cs:153 (past stages) and :163-165 (Complexity Audit, Simplification Sprint, Advisory Retainer).
2. Headshots: **RESOLVED** by PR #28. 1000x1000 and 1000x1500 PNGs in wwwroot/images; placeholders removed.
3. Past stages empty while the bios (:47, :52) name NDC/VSLive/KCDC/CodeMash: **OPEN**.
4. Skip link: **RESOLVED** by PRs #29 and #30.
5. Amazon link: **RESOLVED**. a.co/d/02Ohqcuv returns 404 to HEAD, but a GET redirects to amazon.com/dp/B0GT4N5MHS (softcover ISBN 9798868827754).

**Still blocking:** the offer [TODO]s and the empty past stages. main deploys on every push, so both are live.

**Medium:**
- Headshots are about 2 MB of RGBA PNG, and the same file is used for display and download (MediaKit.cshtml:98,101).
- The headshots have transparent backgrounds.
- 1000px is web-only, not print size.

**Low:**
- The "Full length" caption should say three-quarter length (MediaKit.cshtml.cs:65).
- New-tab links have no visible cue, and the sr-only cue is inconsistent across Amazon, Apress and the booklet (MediaKit.cshtml:225,266,269,310).
- Credential Url check should use IsNullOrWhiteSpace (MediaKit.cshtml:223).
- Prefer the canonical amazon.com/dp URL.
- GetAllSubscribersAsync is dead code after PR #31.
- Git history still holds one subscriber row (likely the owner's test signup) at commits d0f1093..7b36150.

**Non-blockers still open:**
- The contact address is a personal live.com address.
- book-cover-hires.jpg is identical to book-cover.jpg.
- The talk copy still has contrast lines.
- Ghost-button borders are about 1.7:1.
- There is no htmx fallback, and htmx loads from unpkg without SRI.
- System.Security.Cryptography.Pkcs 10.0.0 now triggers NU1903 and NU1902, likely via MailKit.
- The INETA and PASS claims are unconfirmed. The .NET Foundation claim is now confirmed (PR #32).

**Content needed from Woody:**
1. Past stages, with years.
2. The three offer descriptions.
3. Print-resolution headshots, and either a solid-background version or confirmation that transparent cutouts are intended.
4. A high-res cover from Apress.
5. Confirmation of INETA, PASS and the MVP category.
6. A decision on a business contact email.

### Decision: Media Kit Hide Placeholders — APPROVE (fix/media-kit-hide-placeholders, uncommitted)
- **Reviewer:** Tank (Tester). **Author:** Trinity.
- **Date:** 2026-12-03
- **Verdict:** APPROVE. Static review.
- **References:** Tank, Trinity, fix/media-kit-hide-placeholders

**Changes:**
- PastStages and NextSteps are now empty lists; their types and the Offer record are kept (MediaKit.cshtml.cs:152,159).
- The Past stages block (MediaKit.cshtml:162-173) and the "What follows the assessment" block (:199-213) are wrapped in `Count > 0` conditionals. When the lists have content, the markup inside is identical to HEAD.
- No ids sat inside the hidden blocks, and every anchor still resolves (including Index.cshtml:72 → /media-kit#speaking).
- No copy was invented.
- `lg:col-start-2` was added to the "Book me to speak" button (:175). It is a needed, minimal layout fix.
- `dotnet build` passes and the TODO grep is empty.

**Effect:** this clears the two remaining ship blockers from the 32ddc77 re-review. The overall /media-kit release verdict becomes APPROVE once this lands. The medium and low items from the re-review stay open as non-blockers.

**Still needed from Woody:** past stages with years, and the three offer descriptions. Both sections reappear automatically once these are filled in.

**Update (2026-12-04):** Shipped as PR #34, merged to main at 8a24b9e.

**Supersedes:** the /media-kit release verdict REJECT recorded in "Media Kit Re-review — REJECT (main 32ddc77)". The current /media-kit release verdict is APPROVE. Medium/low items from that re-review remain open as non-blockers.

### Decision: Gated Book Download — Contact Capture in SQLite
- **Author:** Neo (Lead)
- **Date:** 2026-06-04T19:11:30.363-04:00
- **Status:** Proposed (planning only — no code written)

**Storage:** Introduce SQLite via EF Core (`Microsoft.EntityFrameworkCore.Sqlite`).
**Separation of concerns:** Add NEW `IContactStore` + `Contact` entity (separate from email-only `ISubscriberStore`).
**Gating model:** Capture-then-reveal. Download link served after successful contact submission.
**Phased delivery** with explicit acceptance criteria.

**Open Questions:**
- Book title spelling: "Ecomnomics" (not auto-corrected)
- Different book from "Software Architecture Made Simple" or retitled?
- Where is the book file? (no asset in wwwroot yet)
- Migrate email-only CSV subscribers to SQLite or leave as-is?

### Decision: Copilot Onboarding Instructions
- **Author:** Neo
- **Date:** 2026-06-05T11:52:08.151-04:00
- **Status:** Implemented

**Outcome:** Created `.github/copilot-instructions.md` (295 lines) providing repository-specific guidance including Quick Start, Architecture, Conventions, Squad Context, Common Tasks, Troubleshooting, Philosophy Checklist, and Resources.

**Revised by:** Scribe (2026-06-05T11:52:08.151-04:00) per Tank's feedback — removed generic ASP.NET sections. Reduction: ~63% fewer words, ~52% fewer lines. Result: 141 lines of project-specific guidance.

**Status:** Applied — all generic material removed. Every section now justifies itself as repository-specific.

### Decision: Copilot Commands Discovery & Verification
- **Author:** Tank (Tester)
- **Date:** 2026-06-05T11:52:08.151-04:00
- **Status:** Documented

**Build:** `dotnet build` (or explicit: `dotnet build SimplicityFirst/SimplicityFirst.csproj --configuration Release`)  
**Publish:** `dotnet publish SimplicityFirst/SimplicityFirst.csproj -c Release -o ./publish`  
**Testing:** No test framework configured yet (test projects and xUnit/NUnit/MSTest required)  
**Linting:** `dotnet format` available; no `.editorconfig` or code style rules defined

**Recommendation:** Reference in copilot-instructions.md as-is; style enforcement and test infrastructure to be added separately.

### Decision: Playwright MCP Server Configuration
- **Author:** Switch (Backend Dev)
- **Date:** 2026-06-05T11:52:08.151-04:00
- **Status:** Implemented

Added Playwright MCP server entry to `.copilot/mcp-config.json`:
```json
"playwright": {
  "command": "npx",
  "args": ["-y", "@anthropic/playwright-mcp-server"]
}
```

Follows existing config pattern (npx, args array). No secrets required. Enables Copilot agents and developers to use Playwright MCP for browser automation without additional setup.

## Governance

- All meaningful changes require team consensus
- Document architectural decisions here
- Keep history focused on work, decisions focused on direction
