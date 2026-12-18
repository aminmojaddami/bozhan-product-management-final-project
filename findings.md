# Findings & Decisions — Bozhan Final Project

The process record. If you are an AI picking this project up mid-stream, read this
before touching anything. It explains what was decided, what was rejected, and why.

Last updated: 2026-12-14

---

## 1. What this project is

A graded final project for Bozhan Product Management School (Spring 1405). The brief:
act as PM at BimehBazaar (Iranian insurance aggregator) and design a personalised
insurance recommendation service. Deliverable is a proposal covering seven questions,
of which Q2, Q3, Q4 are optional but graded on comprehensiveness.

Evaluation criteria stated in the brief: attention to detail, comprehensiveness, depth.
Explicitly: "there is no single right answer."

**Consequence adopted:** every document must contain a defensible decision with a stated
trade-off. Description alone is incomplete.

---

## 2. Decisions and rationale

### D-01 — MVP scope is third-party motor (ثالث), not body insurance (بدنه)

**Why:** F1 (the uniform-tariff finding) only holds for third-party, where the base rate
is set by the Central Insurance. Body insurance is priced on vehicle value, so the entire
tariff analysis — uniform base rate, tiered platform discount, 14.5% spread — becomes
irrelevant if the scope switches.

**Rejected:** body insurance. A peer submission used it and it is defensible (richer
coverage choices), but it would invalidate our strongest original evidence and introduces
a vehicle-inspection dependency we have not solved.

### D-02 — Evidence register with ID labels and confidence tags

Every claim is `[verified]`, `[assumption]`, `[analogue]`, `[analysis]` or `[estimate]`,
and carries an ID: V1–V40 (verified findings), F1–F4 (hypotheses), N1–N8 (baseline
numbers), T1–T4 (targets), E1–E5 (external benchmarks), P1–P3 (personas).

**Why:** the brief rewards depth and punishes sloppiness. A reviewer who finds one
unlabelled invented number discounts the whole document. The register is the single
source of truth; no number may appear elsewhere without coming from it.

### D-03 — Interviews replaced by a review-corpus analysis

**Why:** no access to real BimehBazaar buyers. People in the user's network recognise the
brand but have not used it, so interviews would have measured brand attitude, not purchase
behaviour.

**Method:** 737 reviews scraped from BimehBazaar's own insurer pages → 714 valid, across
9 insurers, 1398/06–1404/07. Keyword-coded.

**The three biases, stated in the document:** survivorship (only completed purchases
review), host incentive (the platform earns commission on those purchases), and judged
object (users judge the insurer, not the comparison UI).

**Consequence:** the corpus can reveal decision axes and vocabulary. It can never produce
abandonment or conversion rates. A near-zero theme count is absence of witness, not
witness of absence.

### D-04 — F1 closed with published data, not a live quote

**Why:** the live like-for-like quote failed. The plate path needs a real plate + national
ID + Sanhab lookup; the manual path stalled on Jalali date validation; Tejarat-No is not
in the published price table anyway. Recorded as V40 — an honest method limitation, not
hidden.

**What closed it instead:** BimehBazaar's own page states the base rate is identical across
all insurers by Central Insurance ruling, and publishes a cross-insurer table where the
"price" column is byte-identical (12,209,383) in 5 of 6 groups.

**The finding that changed the thesis:** the platform's own discount creates a 14.5% spread
in tiers of 0 / 2 / 5 / 7 / 12.6 / 12.7%. So "cheapest" on BimehBazaar is a *commercial*
signal, not a fit signal. This upgraded the conflict-of-interest risk (V14) from
theoretical to measurable.

### D-05 — Platform discount is excluded from the fit score

**Why:** if `discount_pct` enters the score, the engine systematically promotes insurers
the platform has better commercial terms with. That is the conflict of interest laundered
through a formula.

**Instead:** discount is displayed as a labelled value beside the offer, never scored.

### D-06 — Missing data scores zero, not the median

**Why:** the first version imputed missing values with the group median. Result: Parsian
ranked #1 purely because it published less data. Median imputation rewards
non-disclosure. Missing components now score 0 and the offer carries a "data coverage"
label.

**Kept in the document deliberately** — it is the kind of decision that gets silently
reverted later.

### D-07 — Version 1 is rule-based, not ML

**Why:** before login the engine only has a few vehicle fields. Even simple actuarial
models need claim history, no-claims discount and driver age, which only arrive after a
Sanhab lookup. ML has no input at that step; claiming "AI" there would be marketing.

### D-08 — The recommendation card sits before the prices

**Why:** price is the most frequent purchase-time language (24.4% of reviews). If the user
sees the price list first, the decision anchors to cheapest and every recommendation after
that reads as "more expensive". Display order sets the anchor.

### D-09 — Palette: navy primary, terracotta accent

**User's palette:** navy `#172333`, ivory `#F5F1ED`, terracotta `#C4775D`, slate `#64748B`,
cool-slate `#E8EDF1`. Style: "editorial 3D illustration".

**First attempt was wrong:** terracotta was made the brand colour, which made it compete
with navy. User rejected it. Corrected: navy does all structural work (headings, nav,
icons, active states); terracotta appears once per section as the number badge plus one
thin rule.

### D-10 — Bilingual via parallel markdown bodies, not a CSS toggle

**Why:** a CSS toggle can only swap chrome. The English version needed real translated
prose. A half-switched document (English chrome over Persian bodies) looks broken.

**Implementation:** `en/<same filename>.md` beside each source; the build emits both bodies
per chapter and the toggle switches `lang`/`dir`.

**Verified:** zero Persian characters across all ten English files; table and heading
counts match source.

### D-11 — Jalali dates get Gregorian annotation in English only

**Why:** `1405/09/10` is opaque to an international reader and reads like a typo.
Persian keeps Jalali (correct for the audience).

**Method:** wrote a Jalali converter and validated it against three known anchors
(1400/1/1→2021-03-21, 1399/1/1→2020-03-20, 1402/1/1→2023-03-21) before applying.

### D-12 — Local machine paths stripped from rendered output

**Why:** `assets/sources/...` and `D:\education\...` mean nothing to a reader who is not
the author, and citing them is not a verifiable reference. Only filenames survive.

### D-13 — Kashi design system, not DIG or Sonnat

**Evaluated:** DIG docs are dead (design.digikala.com redirects to a corporate page, no npm
package). Sonnat's docs site is DNS-dead and its package was last published 2023-09-13.
Kashi is live, MIT, v2.32.3, published 2026-12-14, and has exactly the Persian components
an insurance flow needs (NationalIdInput, Jalali DatePicker, Province, Money, Stepper).

**Caveat recorded:** Kashi is a one-developer project with ~71 stars — fine for a course
deliverable, a bus-factor risk for production.

### D-14 — Prototype uses real insurer names and real CR scores, illustrative prices

**Why:** the CR scores are computed from real Central Insurance data — that is a genuine
result worth showing. Prices are fabricated to demonstrate behaviour and are labelled as
such in the prototype footer.

### D-15 — Bozhan logo taken from the school's own site

**Source:** `bozhan.school/wp-content/uploads/2021/08/logo-svg.svg` — the header logo of
the site titled «مدرسه محصول بوژان». Confirmed as the correct school by page title and
keyword counts, and confirmed as the right mark by the user (2026-12-15).

**Verified against the user's own image** by pixel sampling: identical five-colour palette
(`#FFFFFF`, `#0883BC`, `#373636`, `#939393`, `#FEE000`), same roles.

**Note:** the stylized wordmark is not machine-readable — four vision attempts produced
three different readings. Do not "correct" the logo text based on OCR; the file is right.

### D-16 — Six pages, not one

**Why:** the single-page document was too long to process as a homepage. Split into a brief
homepage (hero, four finding cards, three charts, three entry paths), the full document,
a research page, a profile, and a resources page — one shared glass header, one build script.

**Consequence:** `build_site.py` is now the builder; `build_deliverable.py` is legacy.
`prototype.html` stays hand-written and is not generated.

---

## 3. Rejected alternatives

| Rejected | Why |
|---|---|
| Metronic dashboard template | See §5 — licence, bundle size, and a corporate visual language that fights the editorial palette |
| CSS-only language toggle | Cannot translate prose |
| Median imputation for missing data | Rewards insurers that publish less |
| Including platform discount in the score | Launders the conflict of interest |
| Copying the peer submission's numbers (3.0% baseline) | Different scope; would import an unanchored number into a register built on anchoring |
| Em dashes in Persian prose | Banned by the `persian-writing` skill; replaced with «،»/«؛»/«:» |

---

## 4. Resources and sources

| Source | Used for |
|---|---|
| `bimebazar.com/third-party-insurance/peugeot-206/` | F1 base tariff, cross-insurer price table, coverage caps, installment terms |
| `bimebazar.com/companies/*` (9 pages) | 714 user reviews; Central Insurance performance metrics |
| Mendeley motor portfolio (Spain, 105,555 rows) | Analogue: lapse rates, claim concentration, premium dispersion |
| freMTPL2freq (France, 678,013 policies) | Analogue: claim frequency dispersion, Exposure |
| `personal-identity.md` (Obsidian vault) | Author identity and positioning |
| `Brand discovery/My Brand Voice.md` | Voice rules for the author card and copy |
| `Resume APM 2026 - Project Evidence.md` | Positioning rule: contractor on 3–5 person teams, never inflated titles |
| Kashi design system | RTL components, duotone icons, theme scale |

---

## 5. Metronic question — answered, not acted on

**Question asked:** would a dashboard codebase like Metronic help, and can you work with
just the HTML?

**Answer: technically yes, practically no for this deliverable.**

- **Licence:** Metronic is commercial. Redistributing it inside a public portfolio needs a
  licence. This alone is a blocker for a public submission.
- **Bundle:** its full CSS/JS is ~1 MB+ before our fonts and D3. Our current single file is
  1.1 MB *including* embedded fonts and D3 — it would roughly double.
- **Visual language:** Metronic is a corporate admin panel. Our palette is editorial
  (ivory ground, navy ink, one terracotta accent). Importing Bootstrap 5 means either
  adopting its look or fighting its specificity on every component.
- **RTL:** Metronic does ship RTL CSS, so that part would work — but Kashi is already
  RTL-first and installed.

**Where it *could* help:** if the brief homepage is meant to read as a genuine product
dashboard (KPI cards, sparklines, a data table), a dashboard template is the right idiom.
In that narrow case the cleanest path is to take Metronic's *markup patterns* and re-skin
them with our tokens — not to ship its CSS bundle.

**If the user insists:** yes, plain HTML works. I would extract only the components used,
strip the build pipeline, and check the licence terms first.

---

## 6. Open questions

1. Where will this be hosted? `file://` and `127.0.0.1` are not reliable references — the
   deliverable needs a real URL or a self-contained zip.
2. LinkedIn URL — still a dead placeholder `https://www.linkedin.com/in/`.
3. Does the reviewer see the Persian or the English version first?
4. Is Q3/Q4 worth the time, or is depth on Q5/Q6 worth more?
