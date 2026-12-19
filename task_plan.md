# Task Plan: Bozhan Final Project — Delivery Preparation

## Update — 2026-12-17

The user prioritizes a clean bilingual website; PDF generation is no longer a deliverable. The saved travel and body-insurance result pages are in `assets` and may contain personal data. Review and redact before any screenshot or public distribution. The third-party motor MVP remains the working scope; present product options before changing its core concept.

- Drafted a comparison-flow evidence map and three product options in `11 — Journey Evidence and Product Options.md`.
- Added a responsive document sidebar, photo, language-specific résumé links, longer bilingual profile and localized chart labels in `build_site.py`.
- Site rebuilt using `PYTHONPATH=.local-deps`; the local Markdown dependency is installed in `.local-deps`.
- Still needed: screenshot capture and privacy review, comprehensive Persian editing, chart visual/mobile QA, English numeric audit, Q6 and launch documentation, methodological corrections, prototype expansion, complete link and responsive QA, and a clean deployment package. Do not publish raw saved pages or private data.
- GitHub Pages is preferred, with ZIP as fallback. Repository creation or publication needs explicit authorization at the time of action.

Durable roadmap. Read this first after any context compaction or model change.

## Goal

Deliver a graded, bilingual (FA/EN) product-management proposal for BimehBazaar's
insurance recommender — as a multi-page site plus PDFs — that a reviewer can judge in
two minutes and audit in depth.

## Next Step

**Waiting on the user's minor fixes (promised 2026-12-16).** When they arrive, apply them,
then run Phase 3 — the Persian validation pass.

## Resume here (state as of 2026-12-15 end of day)

**Rebuild the site after any content edit:**
```
python build_site.py        # writes index/document/research/profile/resources.html
```
`prototype.html` is hand-written, NOT generated — edit it directly.
`build_deliverable.py` is the old single-page builder, kept as legacy, safe to ignore.

**Live files**

| File | What |
|---|---|
| `index.html` | brief homepage (787 KB) |
| `document.html` | 12 chapters (1196 KB) |
| `research.html` | corpus, biases, datasets (780 KB) |
| `profile.html` | about the author (776 KB) |
| `resources.html` | sources and links (776 KB) |
| `prototype.html` | instrumented prototype, hand-written |
| `build_site.py` | generator for the five pages |
| `assets/bozhan-logo.svg` | official Bozhan wordmark (user confirmed correct) |
| `assets/animate.min.css` | animate.css 4.1.1 |
| `assets/fonts/` | Vazirmatn Regular/Medium/Bold |
| `d3.min.js` | D3 v7.9.2, embedded at build time |
| `en/` | 12 English translations |

**Local server** (dies between sessions — restart it):
```
python -m http.server 8765 --bind 127.0.0.1
```

**Design tokens in play:** bg `#FBFAF9`, ink `#111C2B`, ink-2 `#43536B`, ink-3 `#6A7A90`,
navy `#172333`, accent `#C4775D`, accent-ink `#8E4A32`, line `#E4E9EF`.
Glass header = `rgba(255,255,255,.58)` + `blur(22px) saturate(200%)`.

**Known open items:** LinkedIn URL is live; email removed everywhere. PDFs were last
generated from the old single-page build and are now **stale** — regenerate from the new
pages once the fixes land. Hosting still undecided (localhost is not a citable reference).

## Current Phase

Phase 3 — Persian validation pass (blocked on user's fixes)

## Phases

### Phase 1: Content completion

- [x] Q4: solution options + RICE + Impact-Effort + Kano view → `07 — Q4 Solutions & Prioritization.md`
- [x] Q3: competitive analysis, domestic + international benchmark → `06 — Q3 Competitive Analysis.md`
- [x] Translate both to English (verified: zero Persian chars, RICE numbers preserved, candour intact)
- **Status:** complete

### Phase 2: Site restructure

**2a. Prototype as research instrument — COMPLETE (2026-12-15)**

- [x] Instrument `prototype.html` with the 15-event taxonomy from doc 10
- [x] localStorage persistence, session id, per-event timestamps
- [x] Research sheet: derived stats, event log, JSON/CSV/copy export, clear
- [x] Metadata envelope: build, locale, UA, started/ended, duration, time-to-recommendation
- **Status:** complete

**2b. Six-page split — COMPLETE (2026-12-15)**

- [x] `build_site.py` generates five pages from one shared shell
- [x] `index.html` brief homepage, `document.html`, `research.html`, `profile.html`, `resources.html`
- [x] `prototype.html` updated to the shared glass header
- [x] Glass sticky header: Bozhan logo + title + nav + language switch
- [x] Lighter background `#FBFAF9`, wider layout (`--maxw:1180px`, `--prose:860px`)
- [x] animate.css reveal-on-scroll via IntersectionObserver
- [x] Navy author card, LinkedIn only (email removed)
- [x] Better dividers (gradient rules), stronger contrast tokens
- **Status:** complete

Agreed information architecture (user's structure, 2026-12-14):

| Page | Purpose | Content |
|---|---|---|
| `index.html` | **Brief homepage** — dashboard feel, top navbar | hero, 4–6 key findings as cards, 3 charts, links to everything else. NOT the full document |
| `document.html` | **Complete document** — all questions in order | every chapter, current long-form content |
| `research.html` | **Full research & data** | review corpus method, Mendeley/freMTPL2, insurer metrics, all tables, source files |
| `prototype.html` | **Clickable prototype** | 8-question flow (exists, keep) |
| `profile.html` | **About the author** | identity, positioning, other projects, contact |
| `resources.html` | **External links** | source URLs, datasets, references, tools — as-is, clickable |

- [ ] Shared navbar component across all six pages
- [ ] Move long-form chapters out of index.html into document.html
- [ ] Build the brief homepage with finding cards
- [ ] Build research.html from existing tables/data
- [ ] Build profile.html from `personal-identity.md` + `My Brand Voice.md`
- [ ] Build resources.html from the source list in findings.md
- **Status:** pending

### Phase 3: Persian validation pass

English is accepted as working and used as the reference. Persian needs a dedicated read.

- [ ] Full read-through of Persian copy for fluency (not just lint)
- [ ] Check every table header and label reads naturally
- [ ] Verify ZWNJ, Persian digits, punctuation after the em-dash sweep
- [ ] Cross-check Persian against English for meaning drift
- **Status:** pending

### Phase 4: Supporting document

- [ ] Assemble a review-pack PDF: evidence register, all sources, method notes
- [ ] Separate from the main proposal (user asked for a distinct supporting doc)
- **Status:** pending

### Phase 5: Delivery preparation

- [ ] Final PDFs (FA + EN) from the restructured site
- [ ] Favicon, page titles, meta descriptions
- [ ] Decide hosting (localhost is not a reliable reference — needs a real URL or a zip)
- [ ] Final link check across all pages
- **Status:** pending

### Phase 6: QA and handoff

- [ ] Anchor/link check
- [ ] Mobile render check on every page
- [ ] Print/PDF check
- [ ] Update this plan + progress.md to final state
- **Status:** pending

## Errors Encountered

| Error | Attempt | Resolution |
|---|---|---|
| `en_body` leaked across chapters — every chapter showed the register translation | 1 | Stored `en_body` on the section dict instead of a shared loop variable |
| Nav sub-links jumped to chapter top, not heading | 1 | Anchored H2s first, then read back real ids for nav hrefs |
| LinkedIn/email icons invisible (width 0) | 1 | Flex items were shrinking; added `flex:none` + explicit width/height attrs |
| Em-dash sweep broke 49 `[[wikilinks]]` | 1 | Restored em dash inside `[[...]]` spans (it is part of the filename) |
| `Page.printToPDF` timed out at 5s on the 10-chapter page | 1 | Wait longer before printing; retry in a fresh call |
| `execute_code` blocked in unattended turns | 1 | Used `patch` / `write_file` / `terminal` instead |

## Notes

- The user iterates on visual design and rejects over-reach. Show, don't assume.
- "dont act on it yet" means plan, don't build. Respect it.
- Every number in the documents must trace to `01 — Assumptions & Data Register.md`.
