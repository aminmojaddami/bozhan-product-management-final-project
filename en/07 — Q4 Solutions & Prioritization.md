---
tags: [bozhan, pm-project, q4, rice, prioritization, kano]
status: draft
created: 2026-12-14
---

# 07: Solutions and Prioritization

**Course question:** Present several solutions to the problem and prioritise them using methods such as RICE and impact-effort, and state your assumptions.

---

## 1. Solutions

I have written ten solutions, all of them grounded in the evidence from documents 01, 01b and 05. None of them starts from the assumption "the user doesn't know" without evidence.

| # | Solution | The problem it solves | Evidence |
|---|---|---|---|
| S1 | **Smart Pick card with a reason** | The user doesn't know which option fits them | V27, V29 |
| S2 | **Loss-quality badge (CR)** | Claims quality is invisible at the point of purchase | V28 |
| S3 | **"Why this?" panel** | The user can't see why something was recommended and doesn't trust it | F4 |
| S4 | **Card before the price is shown** | The user's mind anchors on the cheapest option | V27 |
| S5 | **Coverage-limit guide** | The user doesn't know what limit they need | V37 |
| S6 | **Instalment terms in the comparison table** | There is no instalment column in the comparison | V38 |
| S7 | **Document support (after purchase)** | The user gets stuck in paperwork | V27 (6.9%) |
| S8 | **Summary of insurer reviews** | 714 reviews exist but never appear in the decision | V25 |
| S9 | **Save answers** | The user starts from zero every time | — |
| S10 | **Renewal reminder with a recommendation** | Renewal is a tier-one journey but carries no advice | V12 |

---

## 2. Prioritization with RICE

### Calculation assumptions

Every number in this table is an assumption. If we leave these assumptions unwritten, the table is just a sorted list, not an analysis.

| Parameter | Value | Source or rationale |
|---|---|---|
| **Reach** (effective users per month) | 140,400 | N2 = 180,000 quotes per month × 78% mobile share (assumption) |
| Reach for S7 | 15,444 | Buyers only: 140,400 × 11% conversion (N3, assumption) |
| Reach for S10 | 29,484 | 21% of users near expiry (assumption) |
| **Impact** | 0.25 / 0.5 / 1 / 2 / 3 | Standard RICE scale |
| **Confidence** | 50% / 80% / 100% | 100% = we have direct evidence; 50% = inference |
| **Effort** | Person-weeks | An engineering estimate, not a commitment |

### Result

| # | Solution | Reach | Impact | Conf | Effort | **RICE** |
|---|---|---:|---:|---:|---:|---:|
| S2 | Loss-quality badge | 140,400 | 2 | 0.8 | 2 | **112,320** |
| S4 | Card before the price | 140,400 | 1 | 0.5 | 1 | **70,200** |
| S6 | Instalment terms | 140,400 | 0.5 | 1.0 | 1 | **70,200** |
| S3 | "Why this?" panel | 140,400 | 1 | 0.8 | 2 | **56,160** |
| S1 | Smart Pick card | 140,400 | 2 | 0.8 | 6 | **37,440** |
| S5 | Coverage-limit guide | 140,400 | 1 | 0.8 | 3 | **37,440** |
| S9 | Save answers | 140,400 | 0.25 | 1.0 | 2 | **17,550** |
| S8 | Review summary | 140,400 | 0.5 | 0.5 | 4 | **8,775** |
| S10 | Renewal reminder | 29,484 | 1 | 0.5 | 6 | **2,457** |
| S7 | Document support | 15,444 | 2 | 0.5 | 8 | **1,930** |

---

## 3. Two places where RICE gets it wrong

This is the most important section of this document. If we apply RICE without critiquing it, we build the wrong product.

### 3.1 S1 ranks fifth, when it is the product itself

RICE gives S1 a score of 37,440 and places it below S4 and S6. The only reason is **Effort = 6 person-weeks**.

But S1 is the product's engine. S2, S3, S4 and S6 are all **components of S1**, or only make sense once S1 exists. Without a recommendation card, a loss-quality badge has nothing to sit on.

**Conclusion:** for the components of a single product, RICE produces independent build priorities that are logically impossible. This is an inherent limitation of the formula, not a calculation error.

### 3.2 S7 ranks last, when it has the highest impact

S7 (document support) has the highest impact at Impact = 2, yet RICE puts it **last**. Two reasons:

1. **Reach is small:** buyers only (15,444), not all visitors. RICE counts the top of the funnel.
2. **Effort is high:** 8 person-weeks.

But S7 is exactly the point that 49 reviews out of 714 (6.9%) refer to, and exactly the experience that connects to **renewal**. Renewal is a tier-one journey (V12). RICE cannot see the effect of a bad post-purchase experience on the next purchase, because it counts Reach in the first month.

**Conclusion:** for products with a retention loop, RICE ignores future effect.

---

## 4. Impact-effort matrix

| | **Low effort (≤2 person-weeks)** | **High effort (>2)** |
|---|---|---|
| **High impact** | **S2** loss badge · **S4** card before the price | **S1** Smart Pick card · **S7** document support |
| **Low impact** | **S6** instalment terms · **S3** "Why this?" · **S9** save answers | **S5** coverage-limit guide · **S8** review summary · **S10** renewal reminder |

**Reading the matrix:**

- **Top-left quadrant (quick wins):** S2 and S4. Low cost, high impact, deliverable in a single sprint. If we build only one thing, it's these two.
- **Top-right quadrant (the main project):** S1 and S7. Expensive, but the product doesn't exist without them.
- **Bottom-left quadrant (fillers):** cheap and not bad, but they don't solve the problem.
- **Bottom-right quadrant (avoid):** high effort, low impact. S8 is the example: we have 714 reviews, but summarising them doesn't build trust, because the user wants the review itself, not our summary of it.

---

## 5. A Kano view

RICE and impact-effort both measure "how much". Kano asks "what kind of value".

| Category | Solutions | Consequence |
|---|---|---|
| **Must-be** | S4 card before the price · S6 instalment terms | Their absence creates dissatisfaction; their presence creates no satisfaction |
| **Performance** | S2 loss badge · S1 Smart Pick card · S5 coverage-limit guide | The better they are, the more satisfaction. Linear |
| **Delighter** | S3 "Why this?" · S7 document support | Their absence is no problem; their presence differentiates |
| **Indifferent** | S9 save answers · S8 review summary | Users place no independent value on them |
| **Reverse** | Removing options from the list | Drives away sophisticated users. Rejected |

**Implication for the decision:** S3 ranks fourth in RICE and is a "delighter" in Kano. That means its value lies in **differentiation**, not in volume. If the budget is tight, S3 can move to phase 2 without leaving the problem unsolved. But S4, which is second in RICE, is a "must-be" and cannot wait.

---

## 6. Weighted scoring: what RICE doesn't see

Three things RICE cannot see: alignment with product direction, risk reduction and reversibility.

| Criterion | Weight | S1 | S2 | S4 | S7 |
|---|---:|---:|---:|---:|---:|
| Effect on the core problem | 30% | 5 | 4 | 3 | 3 |
| Alignment with the North Star metric | 25% | 5 | 5 | 3 | 4 |
| Reduction of conflict-of-interest risk | 20% | 4 | 5 | 2 | 1 |
| Speed of learning (testability) | 15% | 4 | 5 | 5 | 2 |
| Reversibility | 10% | 3 | 5 | 5 | 2 |
| **Weighted score** | | **4.45** | **4.70** | **3.30** | **2.60** |

**Note:** in this table S2 edges ahead of S1, because it is more reversible and more testable. This is consistent with RICE and reinforces the decision.

---

## 7. Final decision and rationale

### Version 1 (MVP): six solutions

**S2 + S4 + S6 + S1 + S5 + S3**

Build order:

| Order | Solution | Why this order |
|---|---|---|
| 1 | **S2** loss-quality badge | The cheapest way to test the core hypothesis (does claims quality matter?) |
| 2 | **S4** card before the price | A layout change, with no technical dependency |
| 3 | **S6** instalment terms | Filling an empty column in the table |
| 4 | **S1** Smart Pick card | The main engine, once S2 has shown that it has value |
| 5 | **S5** coverage-limit guide | Rides on top of S1 |
| 6 | **S3** "Why this?" panel | The trust layer on top of S1 |

**Rationale for the order:** S2 comes first, not S1. If we start with S1, we spend three weeks on the engine and only then discover that users don't care about the loss-quality badge. S2 tests the same hypothesis in two person-weeks. **Cheapest test of the hypothesis first, most expensive build after.**

### Phase 2: S7

**Document support**, even though RICE put it last, is built in phase 2. The reason:

- It has the highest Impact (2).
- It connects to renewal, and renewal is a tier-one journey (V12).
- RICE understates its effect because it counts Reach in the first month.

**This decision deliberately goes against RICE, and the reasoning is written down.** If the reviewer asks why, the answer is ready.

### Phase 3 or never: S8, S9, S10

| Solution | Decision | Reason |
|---|---|---|
| S8 review summary | Rejected | Kano: indifferent. The user wants the review itself |
| S9 save answers | Deferred | Low value, no evidence of demand |
| S10 renewal reminder | Deferred | Small Reach, dependent on notification infrastructure |

---

## 8. The assumptions this decision stands on

If any of these is wrong, the order changes:

1. **N2 = 180,000 quotes per month.** With no external anchor. If it is one tenth, all RICE scores fall to one tenth, but **the relative order holds**.
2. **N3 = 11% conversion.** This has a direct effect on Reach for S7. If it is 5%, S7 halves.
3. **The person-week estimates.** These are engineering estimates, not a team commitment. If S1 goes from 6 to 12 weeks, its rank drops further, but the decision does not change.
4. **Impact = 2 for S2.** This is the most optimistic assumption in this document. If the real Impact is 1, its RICE becomes 56,160 and it still ranks third. The decision is robust.
5. **The assumption that users care about claims quality.** This comes from V28 and V29 but is **not proven**. If it is refuted, the whole thesis of the project changes, not just the priorities.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01b — F1 Tariff Verification]]
- [[05 — Q2 User Research Plan]]
- [[08 — Q5 PRD]]
- [[10 — Q7 Test Plan]]
