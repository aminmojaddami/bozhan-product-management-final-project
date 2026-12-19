---
tags: [bozhan, pm-project, q5, prd, scoring, recommender, smart-pick]
status: working
created: 2026-12-11
---

# 07b: Smart Pick Engine Spec (Scoring Logic)

**Output:** the algorithmic logic of version 1 of the recommendation engine, grounded in the evidence from documents 01, 01b and 05.
**v1 scope:** third-party liability insurance, mobile device. (Rationale for the restriction in §7)

---

## 1. Three design decisions that separate this engine from a price list

### Decision 1: The platform's commercial discount is separated from the "fit" score

Document 01b showed that the final price on BimehBazaar varies by up to 14.5%, and that this variation **comes from the platform's own discount** (tiers of 0%, 2%, 5%, 7%, 12.6%, 12.7%).

If that discount entered the fit score, the engine would systematically push up the insurers with whom BimehBazaar has a better commercial agreement. **This is exactly conflict of interest V14, merely hidden inside a formula.**

> **Rule:** `discount_pct` never enters `fit_score`. It appears alongside the recommendation as a **displayed value**, with the transparent label "BimehBazaar discount".

### Decision 2: "Claim quality" is a first-class score, not a filter

Document 05 showed that **all 12 negative reviews concern claim payouts**, and 23 users explicitly said "I haven't filed a claim, I don't know". That is, claim quality:
- is the most important axis of dissatisfaction,
- and is **invisible** at the moment of purchase.

The engine's job is to make this invisible thing visible. That is why `claim_reliability` enters the final score with a 40% weight.

### Decision 3: Version 1 is rule-based, not ML
**Rationale (not a matter of taste):** at the pre-login step, the engine has only a few vehicle fields. Real risk models (even the simplest ones) need claim history, no-claim discount and driver age, which are **only available after the Sanhab inquiry**. So ML has no input data in v1; any claim of "artificial intelligence" at this step is marketing, not engineering.

**Version 2 (after 3 months of data):** a learning model to predict offer acceptance rate, conditional on having at least 50,000 `recommendation_shown` events.

### Decision 4: The recommendation card comes **before** the prices are shown

**Problem:** document 05 showed that price is the most frequent language at the moment of purchase (24.4% of reviews). If the user sees the price list first, their mind anchors on the **cheapest** option, and any recommendation that comes afterwards looks "more expensive", even if it fits better.

**Solution:** the "selection assistant" card sits **before** the first price number. The full price list stays where it is and is not removed for the expert user; only the order of entry changes.

**This is a product decision, not visual layout:** display order determines the decision anchor. If the anchor is "price", the product reproduces the very problem it set out to solve.

**Testable:** `time_to_decision` and `price_paid_vs_median` (document 10) show the difference between these two layouts.

---

## 2. Data Contract

| Input | Source | Required freshness | If missing |
|---|---|---|---|
| `solvency_level` (1–5) | Central Insurance, as quoted on the insurer page | Monthly | score reduced, "incomplete data" label |
| `satisfaction_rating` (1–5) | same | Monthly | same |
| `complaint_resolution_pct` | same | Monthly | **zero, not the mean** (rationale in §4) |
| `response_days` | same | Monthly | fixed penalty |
| `loss_ratio_pct` | same | Quarterly | "unknown" flag, 5% penalty |
| `premium_final`, `discount_pct` | live quote | real-time | offer is not displayed |
| `installment_max` | quote | Daily | "unknown" |
| `branches`, `claim_centers` | insurer page | Monthly | removed from the access score |

**Data quality warning (V32):** the content of these pages contains errors: the Tejarat-No page quotes "Dana Insurance"'s satisfaction rating. So this data **must be cross-checked against the Central Insurance source before use**. Until then, the label "Source: platform quotation" is mandatory on every number.

---

## 3. Claim quality score (`CR`)

### 3.1 Components and weights

| Component | Weight | Direction | Logic |
|---|---:|---|---|
| `solvency` | 30% | ↑ | ability to pay, the precondition of any promise |
| `satisfaction_rating` | 25% | ↑ | customer perception of service |
| `complaint_resolution_pct` | 25% | ↑ | actual willingness to respond |
| `response_days` | 20% | ↓ | speed of response |

**Loss ratio is not in the score:** its interpretation is ambiguous. A ratio of 49% could mean "strict on payouts" or "good efficiency"; a ratio of 123% could mean "generous" or "financial strain". Because it has no direction, **it is used as a flag, not a score.**

### 3.2 Result computed on real data (7 insurers)

| Insurer | Raw CR | Flag penalty | **Final CR** | Data coverage | Flag |
|---|---:|---:|---:|---:|---|
| Alborz | 0.884 | 0.92 | **0.813** | 100% | possible strictness (ratio 49.3%) |
| Iran | 0.790 | 1.00 | **0.790** | 100% | balanced (60.1%) |
| Sina | 0.695 | 1.00 | **0.695** | 100% | balanced (77.6%) |
| Razi | 0.680 | 1.00 | **0.680** | 75% | balanced (52.0%) |
| Taavon | 0.797 | 0.85 | **0.677** | 100% | **financial warning (123.2%)** |
| Parsian | 0.690 | 0.95 | **0.655** | 75% | incomplete data |
| Tejarat-No | 0.435 | 1.00 | **0.435** | 75% | balanced (58.2%) |

**Notable point:** Taavon, with a raw CR of 0.797 (second), drops to fifth place because of its 123.2% loss ratio. This is precisely what a price list never does, and precisely what the 127 user reviews about Taavon pointed to (delay in claim payouts).

---

## 4. Explicit decision: missing data = zero, not the mean

In the first version of the calculation, missing data was filled with the **group median**. Result: Parsian ranked 1st, **only because it had published less data.**

This is a design flaw: averaging **rewards non-disclosure**. The fix:

> **Rule:** missing component = 0 + the label "data coverage X%". A score never sits higher than its evidence.

We record this decision in the PRD as a requirement, because any future revision will be tempted to put the mean back in.

---

## 5. Fit score (`Fit`)

The user selects their priority at input (or it is inferred from their behaviour):

| Stated priority | Fit weights |
|---|---|
| "Lowest cost" | price 60% / coverage 20% / installments 20% |
| "Most certainty" | CR 50% / coverage 30% / price 20% |
| "Easy payment" | installments 50% / price 30% / CR 20% |
| (no selection) | default "most certainty" |

**The default is "certainty", not "price",** because the platform's current positioning is price-centric (V5/V9) and the problem grew out of exactly that. A price-centric default reproduces the problem.

### Coverage score

```
coverage_fit = 1 - |ceiling_selected - ceiling_recommended| / (1.4B - 70M)
```
The recommended ceiling (`ceiling_recommended`) comes from vehicle value and usage, **and this is still an assumption, not a validated model.** In v1, as a simple rule:

| Vehicle value (toman) | Recommended ceiling |
|---|---|
| < 500 million | 70M (minimum) |
| 500M – 1 billion | 210M |
| > 1 billion | 700M or higher |

**This table is an expert assumption, not a finding.** The actual coefficient of premium increase per ceiling has not been published (V37). It must be examined in Q7 as a tested variable.

---

## 6. Final score and reason codes

```
smart_pick_score = 0.40 × CR + 0.35 × Fit + 0.15 × Affordability + 0.10 × Access
```

| Component | Weight | What it captures |
|---|---:|---|
| `CR` | 40% | claim quality (invisible at the moment of purchase) |
| `Fit` | 35% | fit of coverage/priority to the stated need |
| `Affordability` | 15% | premium relative to the median + availability of installments |
| `Access` | 10% | number of branches and claim payout centers |

**The value of `discount_pct` is not in the formula.** (Decision 1)

### Reason Codes: displayable copy

| Code | Card copy |
|---|---|
| `CR_TOP` | "Highest claim payout quality among your options" |
| `CR_FAST` | "Shortest response time: {n} days" |
| `CR_RESOLVE` | "{x}% of registered complaints resolved" |
| `FIT_COVERAGE` | "Coverage ceiling matched to your vehicle's value" |
| `PRICE_MEDIAN` | "{x}% below the median of today's offers" |
| `INSTALLMENT` | "Up to {n} installments with no down payment" |
| `ACCESS` | "{n} branches and {m} claim payout centers" |
| `DATA_GAP` | "This insurer's information is incomplete; compare with caution" |
| `LOSS_FLAG` | "This insurer's loss ratio is high; ask about its payout record" |

**Language rule:** no reason code may make a claim the data does not support. `CR_TOP` is only permitted when the insurer is genuinely ranked 1st on CR in that user's own list.

---

## 7. UX opportunity: document friction (6.9% of reviews)

### 7.1 Problem

49 of 714 reviews (6.9%) mention problems with **documents, authenticity and verification**. Example:

> "The police station gave me a letter saying the authenticity of my third-party insurance has to be confirmed in writing, but nobody knows where I'm supposed to go! The agency says go to Mokhber-od-Dowleh, but they don't know where that is!"

This pain is **post-purchase** and did not appear in the course's problem statement. But it is critical for the product, because:
- it happens at the very moment the user needs to renew,
- and a negative post-purchase experience hits renewal rate directly (V12: renewal is a first-class path).

### 7.2 Proposed solution: "Document Concierge"

| Component | Specification |
|---|---|
| **Trigger** | immediately after `purchase_completed` |
| **Content** | a personalized checklist based on insurance type and insurer: which document, where, on which form |
| **Status** | live status of each document (pending / submitted / confirmed) |
| **Fallback path** | if the user gets stuck: a "call an expert about this document" button with the case number |
| **Coverage** | only the three most frequent documents in v1; the rest in phase 2 |

**This is in the PRD, not the backlog,** because the same user who has "I don't know which insurance" also later has "I don't know where to take this document". These are one problem: **the user is alone inside the insurance bureaucracy.** If the recommender only solves the choice and then abandons them, half the problem remains.

### 7.3 Success criteria for this part

| Metric | Target |
|---|---|
| checklist usage rate | > 40% of buyers |
| support contacts on document topics | −30% |
| 12-month renewal rate, users vs non-users | +5 percentage points |

**These targets are assumptions** and must be examined in Q7 as the second test.

---

## 8. What v1 deliberately does not do

| Does not do | Why |
|---|---|
| personalized pricing | the tariff is regulated (F1); the platform is a broker, not an insurer |
| ML risk prediction | no input data exists at the pre-login step (Decision 3) |
| ranking based on commission | conflict of interest (V14/V36) |
| removing options from the list | the user must see the whole market; a recommendation is added, not substituted |
| promising "the best insurance" | an unprovable claim; the platform's current positioning makes exactly this mistake (V5) |

---

## 9. Open questions

1. Does BimehBazaar permit Central Insurance data to be displayed in the ranking, or only as page text?
2. On what basis is `ceiling_recommended` calibrated? (requires actual claim data)
3. Is `installment_max` available per insurer from the API?
4. Where did the 40% weight for CR come from? **Honest answer: it is a design judgement, not optimization.** It must be examined in Q7 as a testable parameter.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01b — F1 Tariff Verification]]
- [[05 — Q2 User Research Plan]]
- [[10 — Q7 Test Plan]]
- Raw data: `assets/sources/bimebazar-reviews/insurer_metrics.json`
