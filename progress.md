# Progress Log — Bozhan Final Project

Chronological record. Newest entries at the bottom. Append, never rewrite history.

---

## Session 1 — 2026-12-11 · Foundations

**Read** the project brief from the Obsidian vault and the existing master index.
Established that the deliverable is a seven-question proposal with an evidence standard
already in place.

**Installed** 14 product-on-purpose skills from GitHub (cloned, not via catalog — GitHub
API rate limit). Stripped Claude-specific hooks and `.claude/` memory contracts.

**Reviewed** a benchmark docx. Verdict: its regulatory and competitor claims are
unverified; its best contribution is the take-rate asymmetry argument. Not adopted as fact.

**Built** the evidence register structure (V/F/N/T/E/P ID scheme).

**Files:** `00 — Master Index.md`, `01 — Assumptions & Data Register.md`,
`01a — Phase 0 Source Intake…`

---

## Session 2 — 2026-12-11 · Datasets

**Downloaded** the Mendeley Spanish motor portfolio (105,555 rows, 30 cols) via the
Mendeley public API. Installed pandas into the active venv with `uv pip`.

**Analysed:** lapse 20.41%; 81.39% zero-claim policy-years; top 1% of claim-bearing rows =
26.6% of total claim cost; premium dispersion within a vehicle-age band is 7.5–9x;
lapse rises with premium decile (17.6% → 24.2%).

**Conclusion recorded:** analogue only. No quote, conversion, coverage or competitor
columns — so it cannot test F1–F4.

**Also** analysed freMTPL2freq (678,013 policies) — no premium column at all.

**Files:** `assets/sources/mendeley-motor-portfolio/*`, register V16–V20

---

## Session 3 — 2026-12-11 · Review corpus

**Discovered** bimebazar.com is reachable (the register's "DNS blocked" note was wrong —
curl hits a bot-protection redirect loop, a browser does not).

**Scraped** 737 reviews from 9 insurer pages → 714 valid. Long sessions kept dropping the
browser websocket, so it was done one company per call with incremental saves.

**Coded** themes: price 174 (24.4%), claim 108 (15.1%), support 56, trust 51, docs 49,
speed 48, installment 30, agent 18, renewal 8, difficulty 6.

**Key finding:** all 12 negative reviews are about claim payment. 23 reviews explicitly say
"haven't claimed, so I don't know" — 19 of them still recommend. That is the information
asymmetry in the users' own words.

**Files:** `05 — Q2 User Research Plan.md`, `assets/sources/bimebazar-reviews/*`

---

## Session 4 — 2026-12-11 · F1

**Attempted** a live like-for-like quote (Peugeot 206, model 1400, 3-year discount,
70M vs 140M, three insurers). **Failed** — plate path needs Sanhab; manual path stalled on
Jalali date validation; Tejarat-No absent from the published table. Recorded as V40.

**Closed F1 instead** with the platform's own published statement plus its cross-insurer
price table. Found the tiered discount structure (0 / 2 / 5 / 7 / 12.6 / 12.7%) and the
14.5% spread.

**Corrected** an earlier claim in the register: "price is identical so cheapest is an
illusion" was wrong. The base rate is identical; the final price is not.

**Files:** `01b — F1 Tariff Verification.md`, register V34–V40

---

## Session 5 — 2026-12-11 · Scoring and test design

**Scraped** Central Insurance performance metrics for 7 insurers (loss ratio, solvency,
satisfaction, complaint resolution, response time, branches).

**Computed** the claim-reliability score. First version imputed missing data with the
median — Parsian ranked #1 for publishing less. Fixed: missing = 0 with a data-coverage
label.

**Wrote** the 15-event telemetry taxonomy and the A/B protocol (11% → 12.5% MDE,
7,234 per arm, 2-week minimum), with `insurer_concentration_HHI` as the key guardrail.

**Files:** `07b — Smart Pick Scoring Spec.md`, `10 — Q7 Test Plan.md`

---

## Session 6 — 2026-12-14 · Delivery shell

**Built** `build_deliverable.py` — markdown → single navigable HTML with sidebar nav,
embedded Vazirmatn, print CSS.

**Bugs fixed:** chapter header duplicated the source H1; sidebar hidden below 900px.

---

## Session 7 — 2026-12-14 · Peer benchmark

**Reviewed** a peer's complete submission (alimohammadsafari.hampors.ir). Strong on
presentation and prototype; weak on evidence (fictional insurers, unanchored 3.0% baseline).

**Adopted:** the single navigable document format, the live-engine prototype idea, the test
pyramid, and "card before price". **Rejected:** their numbers and their body-insurance scope.

**Files:** `Ref — Peer Submission Benchmark.md`

---

## Session 8 — 2026-12-14 · Palette, D3, translation

**Installed** the Kashi MCP server (npx, 10 tools). Used it for duotone icons and the
brand-scale formula.

**Added** D3 v7.9.2 embedded inline; three charts on real data (review themes, price
dumbbell, CR ranking).

**Delegated** translation of 9 documents to 4 parallel subagents. Verified independently:
zero Persian characters, table/heading parity, IDs preserved.

**Bugs fixed:** `en_body` leaked across chapters (every chapter showed the register);
absolute Windows paths survived the first cleanup.

---

## Session 9 — 2026-12-14 · Corrections from user feedback

**User rejected the palette.** Terracotta had been made the brand colour; corrected to navy
primary with terracotta as a single per-section accent.

**User flagged the Persian as "still problematic".** Cause found: the em-dash sweep had
turned asides into commas (`مینشینند، امضای توافق` should be `مینشینند؛ …`). Fixed the
worst constructions individually.

**Added Gregorian dates** to the English version with a validated Jalali converter.

**Found the identity files** in the Obsidian vault (`personal-identity.md`,
`My Brand Voice.md`) and rewrote the author intro in the user's actual voice and positioning
(contractor in 3–5 person teams, no inflated titles).

**Wrote** `08 — Q5 PRD.md` (14 sections) and delegated its translation.

**Built** `prototype.html` — 8 questions, live scoring, "why this" breakdown with
contribution bars. Fixed: progress bar not filling at results, unlabelled percentages,
bars showing raw score while the formula showed weights.

---

## Session 10 — 2026-12-14 · Planning (current)

**User asked for:** a brief homepage, a full document page, a research page, a profile page,
external resources, a top navbar — dashboard-style. Plus a process record for model changes.

**Created:** `task_plan.md`, `findings.md`, `progress.md` (this file).

**Not acted on:** the Metronic question — answered in `findings.md` §5, no code written.

**Next:** Q4 and Q3, then the site restructure.

---

## Session 11 — 2026-12-14 · Q4 and Q3 written

**Answered** the Metronic question (findings.md §5): licence, bundle size and visual
language all argue against it; recommended Kashi (already installed, MIT, RTL-first) with
Tabler as the free Bootstrap fallback.

**Wrote Q4** (`07 — Q4 Solutions & Prioritization.md`). Ten solutions, RICE computed in
code rather than eyeballed, Impact-Effort matrix, Kano, and a weighted score.

Two findings worth keeping:

- **RICE ranks S1 (the core product) fifth** because its effort is 6 person-weeks. RICE
  cannot prioritise components of one product as if they were independent — S2, S3, S5
  are parts of S1.
- **RICE ranks S7 (Document Concierge) last** despite having the highest impact, because
  its reach is only buyers and its effort is 8 person-weeks. RICE counts reach in month
  one, so it cannot see a retention loop. S7 is scheduled for phase 2 anyway, with the
  reason written down.

**Wrote Q3** (`06 — Q3 Competitive Analysis.md`). Verified Azki live rather than assuming:
no recommendation tool on the homepage, "impartial advice" claimed only for corporate
insurance, and its growth model is an ecosystem (goods, gold, car services) rather than
depth in insurance.

**Key competitive finding:** neither BimehBazaar nor Azki has a selection tool. Both
compete on "what exists" and "how much", not "which suits you". The top-right quadrant of
the positioning map is empty.

**Corrected** a self-contradiction in my own positioning text: it said the top-right
quadrant was empty while drawing this project there. Now reads "empty in the market today;
this project occupies it".

**Checked** whether the ASCII map was being mirrored by RTL — it is not (`dir: ltr`,
`text-align: left` confirmed on the `pre`). The vision pass misread it.

**Delegated and verified** both translations: zero Persian characters, RICE numbers
preserved exactly (112,320 etc.), and the self-critical sections survived as
"Two places where RICE gets it wrong".

**Site now:** 12 chapters, 133 nav entries, 1225 KB, 12/12 translated.

**Next:** Phase 2 — split the site into six pages.

---

## Session 12 — 2026-12-15 · Arithmetic correction in Q4

The translation subagent flagged that the weighted-score row in Q4 does not recompute
from the stated weights. It was right — and correct to report rather than silently fix.

Recomputed by hand (weights 30/25/20/15/10):

| | written | correct |
|---|---|---|
| S1 | 4.4 | **4.45** |
| S2 | 4.7 | 4.70 ✓ |
| S4 | 3.2 | **3.30** |
| S7 | 2.7 | **2.60** |

Corrected in both the Persian source and the English translation. Ranking is unchanged
(S2 > S1 > S4 > S7), so the argument in the document still holds.

**Lesson:** every derived number in this project must be computed, not estimated. The RICE
column was computed in code; this weighted column was not, and that is exactly where the
error appeared.

---

## Session 13 — 2026-12-15 · Prototype becomes a research instrument

**Confirmed Kashi covers both gaps** via its docs API: `components/table` (DataTable with
sorting, row select, sticky columns, inline edit, Excel export with Jalali dates, virtual
scroll) and `components/charts` (BarChart, BarList, LineChart, PieChart, ProportionBar,
Sparkline, with Persian numerals and screen-reader equivalent tables). It also ships
`web-components`, so it works in plain HTML without React. **No design-system change.**

**Instrumented `prototype.html`** with the 15-event taxonomy from doc 10. Events captured
and verified end to end: `quote_started`, `question_answered` ×8, `vehicle_selected`,
`policy_history_submitted`, `coverage_ceiling_selected`, `comparison_viewed`,
`recommendation_shown`, `recommendation_reason_viewed`, plus `offer_expanded`,
`recommendation_accepted`, `checkout_started` on offer tap and `quote_abandoned` on unload.

**Added a research sheet** (floating pill, bottom-left): four derived stats, event log,
JSON/CSV/copy export, clear. Metadata envelope on export carries session id, build, locale,
user agent, started/ended, duration, time-to-recommendation, completion flag.

**Fixed after review:**
- CSV collapsed nested objects to `[object Object]` — now JSON-stringified
- Log used `[insurer]` bracket syntax while every other payload used `(key=value)` — normalised
- Mixed numeral systems in the stat tiles (Latin `8.7s` beside Persian `۱۵`) — all Persian now
- "showing 15 of 15" was untranslated and duplicated the event-count tile — replaced with
  «۱۵ رویداد، قدیمی به جدید»
- Session id floated unlabelled in the header — now prefixed «شناسه»
- Clear button styled as a neutral ghost button despite being destructive — now danger-styled
  and on its own row, away from the export cluster

**Verified:** 15 events captured, 8 distinct types, 8.2s session, 6.8s to recommendation,
15 rows rendered, JSON and CSV both export cleanly.

**Next:** 2b — the six-page split.

---

## Session 14 — 2026-12-15 · Six-page split and visual pass

**Fetched the real Bozhan logo** from `bozhan.school/wp-content/uploads/2021/08/logo-svg.svg`
(6.9 KB, viewBox 73.8×35.3, official wordmark). Downloaded animate.css 4.1.1 (71.7 KB, MIT).

**Wrote `build_site.py`** (replaces the single-page build) generating five pages from one
shared shell with a glass sticky header. `build_deliverable.py` is left in place as legacy.

| Page | Content |
|---|---|
| `index.html` | hero, 4 finding cards, 3 D3 charts, 3 entry paths, navy author card |
| `document.html` | 12 chapters, contents list, all tables |
| `research.html` | corpus tables, theme coding, 3 stated biases, datasets, "what we cannot say" |
| `profile.html` | path, how I work, about the project |
| `resources.html` | primary sources, datasets, tools, unverified benchmark warning |

**Visual changes applied:** background lightened to `#FBFAF9`; layout widened to 1180px
(prose 860px); glass header `rgba(255,255,255,.58)` + `blur(22px) saturate(200%)`; accent
text darkened to `#8E4A32` for contrast; gradient dividers between sections; animate.css
`fadeInUp` reveal on scroll; navy author card; email removed, LinkedIn only.

**Bugs fixed during the build:**
- `scripts=CHARTS_JS` was passed but the page template had only two `<script>` slots — the
  charts silently did not render. Added the third slot; verified 10 theme bars, 6 dumbbell
  rows, 7 CR bars.
- The research page used `%`-formatting while its English text contained literal `%` signs
  ("20.4%", "81.6%") — `TypeError: not enough arguments`. Switched to token replacement.
- `ث` abbreviation in the prototype replaced with `ثانیه` (user: most Persian readers have
  never seen `ث` as an abbreviation).
- Prototype column widened 680px → 820px; at desktop width it looked stranded.

**Verified:** all five pages load with correct nav, active state, logo and content;
prototype captures 14 events / 7 types in a clean run, duration and time-to-recommendation
both correct.

**Note:** the vision model repeatedly misread this site (hallucinated header contents, chart
values, and a "solid white" header). DOM assertions were used to confirm every claim instead.

**Next:** Phase 3 — Persian validation pass.

---

## Session 15 — 2026-12-15 · Logo confirmed, session parked

**User sent the Bozhan logo as an image** in case the SVG could not be handled. Verified it
is the same file already in use, by sampling pixels: the image contains exactly the five
fills declared in `logo-svg.svg` — `#FFFFFF`, `#0883BC`, `#373834`→`#373636`, `#939393`,
`#FEE000` — in the same roles, with only anti-aliasing blends between them.

**Confirmed `bozhan.school` is the right school:** page title «صفحه نخست - مدرسه محصول بوژان»,
«مدیریت محصول» ×5, «بوژان» ×25.

**Could not read the stylized wordmark** — four vision attempts gave three different
readings (وزارت, ورزش). Recorded as unread rather than guessed. The logo is confirmed
correct by the user, so this does not block anything.

**User confirmed:** logo is correct. They will send minor fixes tomorrow (2026-12-16).

**State saved** in `task_plan.md` — resume block with file inventory, the rebuild command,
design tokens, the server command, and the stale-PDF warning.

**Session parked.** Nothing in flight, no background jobs, no pending delegations.

---

## Session 16 — 2026-12-17 · Saved journeys and first site revisions

**User priorities:** A clean, bilingual website is the deliverable; PDFs are no longer a project output. The user prefers a public URL eventually, ideally GitHub Pages, with a ZIP as fallback. Do not publish or create a remote repository without explicit authorization. Magic Design AI is optional, and a carefully prepared prompt would be needed before spending a limited request.

**New inputs:** Two saved Bimeh Bazar comparison pages and their resource folders are in `assets`: travel insurance and car-body insurance. Both contain actual offer lists. These are references for other insurance categories, not direct evidence of the third-party motor journey. They were saved after phone login; they may contain personal data, so inspect and redact before making screenshots or including them in any public package. A profile photo and Persian/English résumé PDFs were also added in `assets`.

**Evidence and options:** Added `11 — Journey Evidence and Product Options.md`, documenting observed controls, offer information, evidence limitations, and three approaches: clearer comparison, an optional guided recommender, and human advice. The preliminary recommendation is an optional guide combined with clearer comparison and access to support. Discuss substantial changes to the product concept with the user before committing to them.

**Site changes:** Updated `build_site.py` and rebuilt the generated HTML pages. The document page now has a sticky table-of-contents sidebar on desktop, a static layout on smaller screens, and 4% side padding. The profile page now includes the provided photo, the corresponding language-specific résumé links, and a longer bilingual introduction adapted from the user's LinkedIn text. Homepage charts switch labels and numeric scripts between languages; the Iran list-price point was corrected to match the documented table. The homepage's unsupported blanket claim about user behavior and a strong claim about the cause of price differences were softened.

**Validation completed:** The build succeeded with all 12 English chapters present. Browser DOM checks confirmed three charts render and their first labels and values switch between Persian and English; the profile photo loaded and both résumé links are present. The document layout returned the mobile/static sidebar at the browser's current viewport. These checks do not replace desktop, mobile, print, accessibility, link, or visual QA.

**Build environment:** `markdown` was missing from the system Python and was installed locally into `.local-deps` in the project. Rebuild in PowerShell with `$env:PYTHONPATH = '.local-deps'; python build_site.py`. `prototype.html` remains hand-written. The local development server was started on port 8765; check whether it is still running in the next session rather than assuming it is.

**Next session:**

1. Privacy-review the saved pages and create suitable redacted screenshots; do not publish raw saved pages or personal data.
2. Complete the Persian editorial pass and English numeral audit; visually verify charts and responsive sidebar in both languages.
3. Add the Q6 wireframe/team handoff and a launch checklist, and address the previously identified evidence and experiment-design limitations.
4. Expand the prototype using available evidence, clearly distinguishing assumptions, illustrative figures, and verified observations; review product options with the user before changing the core concept.
5. Run full navigation, asset, link, responsive and prototype QA; prepare a clean sharing package and discuss GitHub Pages when ready. Do not regenerate PDFs as deliverables.

See the 2026-12-17 update at the top of `task_plan.md`. The older phase descriptions and master index contain stale instructions and should be reconciled during the next documentation pass.

## Session 17 — 2026-12-18 · Comparison screenshots

The user added travel and body-insurance result screenshots and a Bimeh Bazar logo under `assets`. Both screenshots visibly contain a phone number in the header; do not publish originals. Create and visually check redacted derivatives before displaying or distributing them. The body screenshot filename also contains a URL identifier and should be replaced with a generic filename in public derivatives.

Updated `11 — Journey Evidence and Product Options.md` with the user's recollection of plate/manual entry, prior insurance and car details, OTP login, and the observable results-page features. The exact wording and sequence of earlier form steps remain unverified. The user found the journey simple; this is one person's observation.

Added the supplied Bimeh Bazar logo beside the overview title in `build_site.py` and rebuilt the generated site. The build succeeds; responsive and visual checks remain to be done.

## Session 18 — Third-party evidence and chosen direction

The user chose option 2: an optional guided recommendation, retaining access to the full offer list. Added the cropped third-party result screenshot as `assets/screenshots/third-party-comparison.png` and linked it alongside the other screenshots on the research page. Captions now use only the month Azar. Reduced the enlarged overview logo dimensions by 30%.

The third-party screenshot shows existing suggested sorting, highlighted offers, payment information, claim metrics and filters. Updated the journey evidence so the proposal does not claim the existing experience is merely a price list. The ranking criteria remain unknown.

Created `09 — Q6 Wireframe & Team Q&A.md` and added a bilingual Q6 summary to the document page. Corrected misleading prototype claims: only priority changes ranking weights, coverage scores are equal across offers, other answers do not currently affect rank, and prices and installments are illustrative. The prototype still needs a substantive redesign and testing, and Q6 is appended rather than integrated in the table of contents. Build succeeded; browser and mobile visual verification remains pending.

## Session 19 — Handoff after experiment correction

User confirmed the English screenshot caption should say December; Persian should say آذر. Updated the site generator and rebuilt.

In both Persian and English PRD/test-plan source files, corrected the assumption that the existing control has no highlighted recommendations: the newly supplied third-party screenshot shows suggested sorting and highlighted offers. Actual production configuration still requires confirmation. Reframed HHI as a concentration guardrail and investigation trigger, not proof of commercial bias. The 15% threshold remains an assumption. The rebuilt website includes these edits.

**Continue:**

1. Review all remaining tariff/commission and ranking claims in `01b`, `01`, the PRD, scoring specification, test plan, both translations, and homepage; distinguish observed data from inference. The screenshot shows current offers already include payment and claims information. Align variant B, eligibility/denominator, randomization, and the decision rules to the actual control; assess suitability separately from conversion.
2. Integrate Q6 into the document table of contents and complete the launch plan. The draft `09 — Q6 Wireframe & Team Q&A.md` is not yet a fully translated chapter.
3. Expand the optional prototype: only priority currently affects ranking. Avoid implying the other seven answers influence offer ordering, and do not infer insurance suitability from invented inputs. Clearly mark sample prices and terms; retain full-list access and edge states.
4. Use `.agents/skills/persian-writer/SKILL.md` for the Persian editing pass and `.agents/skills/data-visualization/SKILL.md` for chart review. Check both language versions, English numerals, mobile layout, sticky sidebar, and chart accessibility. Verify the logo dimensions visually.
5. QA screenshots, links, resume assets, and all six pages. Raw saved HTML and original filenames may contain account or session data: exclude from any public deployment. Public screenshot copies use generic filenames. Prepare a sanitized site package; GitHub publication remains subject to explicit authorization.

No Hermes handoff was executed; this file is the portable handoff. Rebuild: `$env:PYTHONPATH = '.local-deps'; python build_site.py`. No PDF output is required.

---

## Session 20 — 2026-12-19 · Price-list claims corrected, Q6 integrated

**Context:** Codex ran sessions 16–19. The user chose option 2 (optional guided recommender).
The third-party screenshot (Azar) shows the current page already has «پیشنهاد ویژه» cards,
a suggested sort, claim-payment ability, branch count and installment terms — so the
proposal may no longer describe the current experience as "only a price list".

**Corrected 10 claims across 5 Persian and 5 English files:**

| File | Was | Now |
|---|---|---|
| `04 — Q1c JTBD` | "the comparison table shows only price" | "the **landing-page** table shows only price" + scope note that the results page carries claim ability, branches, installments |
| `04 — Q1c JTBD` | "he only understands price" | "he understands price more easily than quality" |
| `01b — F1` | "no tool in the UI for assessing service quality … only sorts by price" | quality data **is** shown; what is missing is the link between that data and the user's choice |
| `05 — Q2` | "before purchase the user can only evaluate price" | sees price plus a few quality indicators, but does not know what they mean for them |
| `06 — Q3` | "no selection tool" (×5 places incl. positioning map, SWOT) | has a platform suggestion whose logic is unexplained and which never asks the user's priority |
| `08 — Q5 PRD` | "shows the list, sorted by price" | "with sorting and special-offer cards" |

**Q6 integrated into the document.** Translated `09 — Q6 Wireframe & Team Q&A.md` to
`en/09 …` (3.3 KB, the only chapter that had no English version), added it to `DOCS` after
the PRD, and removed the hand-injected `q6-handoff` section that Codex had appended
outside the table of contents. Result: 13 chapters, 13/13 translated, 13 TOC entries,
Q6 now chapter 11.

**Rebuild:** `PYTHONPATH=.local-deps python build_site.py`. Server restarted on 8765.

**Still open (Codex's list):**
1. Prototype: only `priority` changes ranking. `fitFor()` returns the same value for every
   insurer, so the coverage answer cannot differentiate. Parking, province, history, usage,
   payment and budget are read but unused. **This needs a product decision — see below.**
2. Launch checklist — Q6 has a launch-readiness paragraph but no standalone checklist.
3. Experiment design review against the corrected control.
4. Persian editorial pass (user is doing this) and English numeral audit.
5. Chart/layout QA in both languages, desktop and mobile.
6. Privacy review of the saved HTML pages and original screenshots before any public package.

---

## Session 21 — 2026-12-19 · Option A, humanize pass

**User approved option A** (cut the prototype to questions with real effects) and asked for
a humanize pass plus a professional, data-led report tone.

**Prototype: 8 questions → 4, each with a stated effect.**

| Question | Effect |
|---|---|
| priority | sets the four ranking weights (unchanged) |
| payment | hard filter — «اقساطی، حداقل ۶ قسط» removes insurers with fewer than 6 installments (Sina 4, Parsian 3) |
| budget | flag — monthly installment above the budget cap gets a warning label |
| coverage | fit now differentiates: 0.95 if the insurer's ceiling meets the request, 0.55 if only the minimum |

- Added an illustrative `ceiling` field to `INSURERS` (1.4B or 700M) so coverage can differentiate.
- `fitFor()` was returning a constant for every insurer; replaced with a per-insurer comparison.
- Removed usage, parking, province, history — no defensible per-insurer data, no effect on rank.
- Added a "removed" note above the offer list and flag chips on affected offers.
- Bumped `model_version` to `proto-v2`; `recommendation_shown` now carries `removed_count`.
- Updated `09 — Q6` (FA + EN) with the four-question table and the reason four were cut.

**Humanize pass (started, not finished).**
- Ran `persian_cleanup.py --edit` on 14 Persian sources: lint issues 68 → ~52. Backup in
  `.backup-before-cleanup/`.
- Rewrote the homepage hero lede and the four finding cards: concrete numbers, short
  sentences, em dashes removed (0 left in the cards).
- Remaining lint is mostly `bidi-start` (lines opening with a Latin token) — those render
  fine on the site because the container sets `dir="rtl"`; they only matter in plain text.
- **Not yet done:** a full prose humanize pass over the 13 chapters × 2 languages.

**Verified:** prototype runs 4 questions → 6 offers (or 4 with the installment filter),
8 events captured, 4 breakdown rows; homepage renders the new copy; site rebuilt 13/13.

---

## Session 22 — 2026-12-19 · Humanize pass on all 13 chapters

Four subagents rewrote all 13 chapters in both languages (26 files).

**Verified against `.backup-before-cleanup/`:**
- Numeric token counts identical in every chapter (0 delta); table row counts identical (0 delta).
- Only `01a` showed +2 numeric tokens — traced to `Phase 1` → `Phase ۱` from the earlier
  cleanup pass, not to the humanize edit. Fixed back to Latin digits.
- Emojis removed everywhere (⚠️ ✅ ❌ ⏳); `00 — Master Index` and `Ref` were outside the
  four subagent scopes and still had 11 — cleaned separately.
- Em dashes now only in N/A table cells and wikilink targets; none in Persian prose.

**Two regressions I found and fixed:**
1. **YAML frontmatter broken** — the earlier `persian_cleanup.py` pass had turned the `tags:`
   list commas into Persian commas (`tags: [bozhan، pm-project]`), which is not valid YAML.
   10 files affected; restored to ASCII commas.
2. **`Phase ۱` / `Phase ۰`** — Latin term with Persian digit in 01a and 05. Restored to
   `Phase 1` / `Phase 0`.

**Quality check:** read 02 and the Q4 sections — short declarative sentences, plain verbs,
first-person where the report already recommended something, hedges and evidence labels
intact.

**Still open:** the two stray «،» table cells (E5 row in 02, `checkout_started` row in 10)
that subagents flagged and left alone — filling them would be new content, needs the user's
decision. `fa_lint` remaining issues are mostly `bidi-start` and Latin terms with Latin
digits (`Phase 0`), which are intentional.
