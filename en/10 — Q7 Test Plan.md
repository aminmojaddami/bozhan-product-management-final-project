---
tags: [bozhan, pm-project, q7, experiment, instrumentation, ab-test]
status: working
created: 2026-12-11
---

# 10: Q7 Test Plan & Instrumentation

**Objective:** to test the success/failure of the recommendation engine (Smart Pick) in the mobile purchase funnel.

One premise runs under this whole document: the baseline numbers (N1–N4) are **assumed**, not measured. The sample-size calculations derive from those assumptions. If BimehBazaar provides real data, **this document must be recalculated**. We repeat this point in the PRD as well.

---

## 1. Why F2 cannot be closed from the outside

I tried to measure F2 (drop-off at the comparison step) with public data. It failed, and the reason is structural:

| Route | Result |
|---|---|
| review corpus (document 05) | only successful buyers leave reviews → survivorship bias. 0.8% mention difficulty comparing = **absence of evidence** |
| live quote under identical conditions (document 01b) | without a real license plate + Sanhab, it does not reach the price step |
| funnel data | not public; internal to the company only |

The methodological conclusion is that F2 is an **intra-organizational hypothesis**, and the only way to close it is instrumentation on the real product. So Q7 has two jobs: **define telemetry** so that F2 becomes measurable, and **define the experiment** so that the product hypothesis gets tested.

---

## 2. Event Taxonomy

### 2.1 Naming principles

- `snake_case` naming, past tense (`quote_started`, not `start_quote`).
- One event = one user action. System events (`recommendation_computed`) are separated with the `sys_` prefix.
- Every event carries at least `session_id`, `user_id_hash`, `variant`, `device_type`, `ts`.
- **No raw PII is logged:** plate, national ID and phone number are hashed. (Requirement of document 01, section 7)

### 2.2 Main funnel

| # | Event | Where | Key properties | Why it is needed |
|---|---|---|---|---|
| 1 | `quote_started` | entering the insurance page | `insurance_type`, `entry_point` | funnel denominator |
| 2 | `vehicle_selected` | vehicle selection | `vehicle_type`, `usage`, `brand`, `model`, `production_year` | F2: time spent per step |
| 3 | `policy_history_submitted` | insurance history | `had_prior_policy`, `prior_insurer`, `days_since_expiry` | **step suspected of drop-off** (document 01b §5) |
| 4 | `coverage_ceiling_selected` | ceiling selection | `ceiling_toman` (70M…1.4B), `time_on_step_ms` | tests the "the ceiling is confusing" hypothesis |
| 5 | `comparison_viewed` | comparison table | `offer_count`, `price_min`, `price_max`, `price_spread_pct`, `sort_order`, `default_sort` | **heart of F2** |
| 6 | `offer_expanded` | opening details | `insurer_id`, `list_position`, `coverage_ceiling` | which offer gets examined |
| 7 | `sort_changed` | changing the sort | `from_sort`, `to_sort` | does the user flee the default sort? |
| 8 | `filter_applied` | applying a filter | `filter_type`, `filter_value` | complexity-reduction behaviour |
| 9 | `recommendation_shown` | Smart Pick display (variant B) | `recommended_insurer_id`, `score`, `reason_code`, `position` | test group only |
| 10 | `recommendation_reason_viewed` | opening "why?" | `reason_code`, `dwell_ms` | tests F4 |
| 11 | `recommendation_accepted` | choosing the recommended offer | `recommended_insurer_id`, `rank_of_chosen` | acceptance rate |
| 12 | `checkout_started` | payment start | `insurer_id`, `premium`, `discount_pct`, `payment_method` | , |
| 13 | `payment_method_selected` | cash/installments | `method`, `installment_count` | the missing column in comparison (document 01b §4) |
| 14 | `purchase_completed` | successful purchase | `insurer_id`, `premium_final`, `discount_pct`, `coverage_ceiling` | **primary metric** |
| 15 | `quote_abandoned` | anywhere in the funnel | `last_step`, `dwell_ms_at_step`, `exit_reason` (if captured) | **F2 directly** |

### 2.3 System events

| Event | Properties |
|---|---|
| `sys_recommendation_computed` | `score_components` (coverage, claim quality, price, installments), `model_version`, `latency_ms` |
| `sys_ranking_applied` | `ranking_policy`, `commercial_weight` (did the commercial discount affect the rank?) |
| `sys_offer_ingested` | `insurer_id`, `quote_source` (API/manual), `stale_flag` |

Logging `commercial_weight` is not optional. Document 01b showed that the platform's tiered discount shifts price by up to 14.5%. If this weight affects ranking and is not logged, **conflict of interest cannot be ruled out**. Logging it is a necessary condition for provable neutrality.

---

## 3. Metric definitions

### 3.1 Primary metric

Quote-to-purchase rate (`quote_to_purchase_rate`) = `purchase_completed` ÷ `comparison_viewed`

> I set the denominator to `comparison_viewed`, not `quote_started`. F2 concerns drop-off **after seeing the comparison table**; with `quote_started` as the denominator, drop-off in the steps before comparison would dilute the metric.

We keep one primary metric, no more (skill checklist).

### 3.2 Secondary metrics

| Metric | Definition | Desired direction |
|---|---|---|
| `comparison_abandonment_rate` | `quote_abandoned` with `last_step=comparison` ÷ `comparison_viewed` | ↓ |
| `time_to_decision` | median interval `comparison_viewed` → `purchase_completed` | ↓ |
| `support_contact_rate` | support contacts on the topic "which insurance" ÷ `purchase_completed` | ↓ |

### 3.3 Guardrail metrics

These are the most important part of the plan.

| Metric | Definition | Stop threshold | What it catches |
|---|---|---|---|
| `price_paid_vs_median` | median price purchased ÷ median price of all offers | > 1.05 | the recommender pushes the user toward the more expensive option |
| **`insurer_concentration_HHI`** | Herfindahl-Hirschman index over each insurer's purchase share | change > 15% versus control | signal for investigation, not proof of commercial bias |
| `coverage_downgrade_rate` | share of purchases at the 70M (minimum) ceiling | increase > 10% | the recommender drags the user toward lower coverage |
| `post_purchase_complaint_rate` | complaints in the first 30 days ÷ purchases | increase > 20% | misaligned choice |
| `recommendation_override_rate` | purchases other than the top recommendation ÷ purchases | > 80% | the recommendation is worthless |

**The insurer concentration index (`insurer_concentration_HHI`) is a guardrail.** Concentration may change because user needs or offer attributes differ, and cannot establish commercial bias or its cause by itself. A change above the assumed 15% threshold triggers an independent review of ranking rules, data and commercial terms before a launch decision.

---

## 4. Test pyramid: measure cheaper things before A/B

An A/B test is the most expensive rung. If the hypothesis is rejected at lower rungs, the A/B budget is wasted. Execution order:

| Rung | Method | Cost | What it rejects |
|---|---|---|---|
| 1 | **usability test** (5–8 users) | 3 days | does the user understand "why this?"? |
| 2 | **Fake Door**, a "selection assistant" button with no product behind it | 1 week | is there any demand at all? |
| 3 | **A/B test** (section 5) | 2 weeks+ | is the effect real and measurable? |

We run the Fake Door before building anything, because if the click-through rate on the button is below 5%, the problem is demand, not design, and building the engine is pointless.

---

## 5. Experiment design

### 5.1 Hypothesis

> **We believe** that showing a top recommendation with a visible reason ("why this?") to mobile users at the third-party comparison step **increases the quote→purchase conversion rate**, as measured by `quote_to_purchase_rate`, **without** increasing `price_paid_vs_median` or `insurer_concentration_HHI`.

This hypothesis is testable. A concentration change warrants investigation even if conversion rises; it does not establish the cause.

### 5.2 Variants

| Arm | Experience |
|---|---|
| **Control (A)** | the existing comparison experience, including the observed Bimeh Bazar suggested sort and highlighted offers; confirm the live configuration before the test. |
| **Treatment (B)** | the same table + a "Smart Pick" card at the top of the list: insurer name, one sentence of reason, three badges (claim quality / installment terms / price versus median), a "why this?" button |

In B, the full list of offers, the order of the remaining rows and the prices stay as they are. The recommendation does not **replace** the table; it sits **above** it. (This design decision reduces the "magic recommender" risk and aligns with the transparency requirement of document 01 §7.)

### 5.3 Sample size: computed

Two-proportion formula, α=0.05 (two-sided), power=0.80, p₁=11% (N3, **assumption**):

| Target p₂ | Relative lift | n per arm | Total |
|---|---|---|---|
| 11.5% | +4.5% | 62,692 | 125,384 |
| 12.0% | +9.1% | 15,976 | 31,952 |
| **12.5%** | **+13.6%** | **7,234** | **14,468** |
| 13.0% | +18.2% | 4,144 | 8,288 |
| 14.0% | +27.3% | 1,907 | 3,814 |

I set the minimum detectable effect (MDE) at 11% → 12.5% (13.6% relative). T1 (14%) is optimistic and underpowers the test if the true effect is small; 12.5% is the minimum that still has commercial value.

### 5.4 Run duration

With N2=180,000 quotes per month and a mobile share of 78% → 140,400 mobile quotes per month.

- Need: 14,468 users (50/50) → **about 3 days** at 100% mobile traffic.
- But run duration is not set by sample size; the business cycle sets it: at least **2 full weeks**. Third-party insurance has a sharp weekly and seasonal pattern (year-end, holidays, due dates), and a 3-day test confounds day-of-week effect with variant effect.
- **No early stopping** unless a guardrail threshold is breached.

One explicit assumption about traffic: this estimate assumes that **all** 140,400 mobile quotes are eligible for the test. In reality only a portion of them reach a comparison table with at least 3 offers. If the eligibility rate is 30%, the required duration rises to roughly **10 days**, which is still under the 2-week floor but leaves less safety margin. **Before execution, the actual eligibility rate must be read from funnel data.**

### 5.5 Assignment and targeting

| Item | Value |
|---|---|
| Randomization unit | `session_id` (not the user, because purchase is often without login) |
| Ratio | 50/50 |
| Eligibility | third-party liability insurance, mobile device, at least 3 offers in the table |
| Exclusions | internal traffic, users with an empty `prior_insurer` (invalid insurance date), bot visits |
| Stratification | by `price_spread_pct` (because in a table with low spread, a recommendation means something different) |

---

## 6. Success criteria (set before execution)

| Outcome | Condition |
|---|---|
| **Win** | `quote_to_purchase_rate` ↑ at least 13.6% relative, with p<0.05 **and** no guardrail breached |
| **Conditional win** | conversion ↑ but `recommendation_override_rate` > 80% → not a real effect, a "visual salience" effect; needs a second test |
| **Loss** | conversion with no significant change, or guardrails increase |
| **Investigation required** | `insurer_concentration_HHI` changes > 15%, even if conversion rises → pause the launch decision pending independent review; the cause is unknown. |
| **Inconclusive** | confidence interval includes zero and the sample reached target → hypothesis neither confirmed nor rejected |

Anti-tampering rule: criteria do not change after seeing the data. If needed, a new test with a new hypothesis.

---

## 7. Risks and mitigations

| Risk | Mitigation |
|---|---|
| stale quote data contaminates the results | `sys_offer_ingested.stale_flag`; exclude stale offers from the analysis |
| novelty effect | two weeks + daily trend review; if the effect collapses in week two, it is a novelty effect |
| selection bias in assignment | pre-test balance check on device, hour, `price_spread_pct` |
| incomplete event logging | QA test: all 15 events must fire in staging; loss rate < 1% |
| **hidden conflict of interest** | `sys_ranking_applied.commercial_weight` mandatory; review by a team independent of sales |

---

## 8. What this plan proves and what it does not

**Proves:**
- whether showing a recommendation with a reason moves conversion (F4).
- which funnel step has the most drop-off (F2), **after instrumentation**.
- whether purchase concentration changes (HHI); determining the cause requires independent review.

**Does not prove:**
- that the user's choice was "right"; the plan only says they bought more satisfied or faster.
- that the effect persists three months later (needs a long-term test on renewal).
- that it also works for body or supplementary insurance (scope: third-party mobile only).

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01b — F1 Tariff Verification]]
- [[05 — Q2 User Research Plan]]
- [[07b — Smart Pick Scoring Spec]]
