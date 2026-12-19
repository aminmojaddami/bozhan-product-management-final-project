---
tags: [bozhan, pm-project, q5, prd, smart-pick]
status: draft
created: 2026-12-14
version: 1.0
---

# 08: Product Requirements Document (PRD)

**Product:** Smart Pick insurance selection assistant
**Version 1 scope:** Third-party motor insurance, mobile web
**Case study:** BimehBazaar
**Author:** Mohammadamin Mojadami

---

## 1. PRD approach and why we chose it

There are three common approaches to writing a PRD:

| Approach | What it provides | What it leaves out |
|---|---|---|
| **Traditional, heavyweight PRD** (IEEE-style) | Comprehensive coverage, legally referenceable | Slow to produce, rarely read, avoided by engineering teams |
| **One-pager / Lean** (Amazon PR-FAQ, Shape Up pitch) | Fast decisions, stakeholder alignment | Leaves out technical detail and edge cases |
| **Hybrid** (one-pager up front + technical appendix) | A decision document for leadership, detail for the team | Requires discipline to keep both aligned |

We chose the hybrid approach because this product has two audiences with opposing needs. The product manager and business stakeholder need to decide in two minutes whether to build it; the engineering and design teams need data contracts, event taxonomy, and edge cases. There is no single document that can satisfy both audiences equally well.

Sections 2–6 are written for decision-makers. Sections 7–12 are for the delivery team.

---

## 2. One-page summary

Today, BimehBazaar shows the full list of offers with platform sorting and highlighted "special offer" cards. A user without specialist knowledge can still take away mainly one thing: which option is cheapest. The review corpus points the same way:

- Price is the most common axis at the point of purchase: 174 of 714 user reviews (24.4%) mention price (V27).
- Claims quality is the main source of dissatisfaction: all 12 negative reviews are about claims settlement (V28).
- Users know what they don’t know: 23 reviews explicitly say, “I haven’t filed a claim, so I don’t know what the claims service is like,” and 19 of those users still selected “I recommend it” (V29).

In other words, the current product leaves users in an information asymmetry: price is measurable at the point of purchase and matters less, while claims quality matters more and is invisible.

The proposed solution is an assistant that asks users about their priorities before showing prices, ranks offers with explanations, and turns claims quality into a visible signal.

This product is not a personalized pricing engine: base rates are approved (F1 [verified]), and the platform is an intermediary, not an insurer.

---

## 3. Goals, non-goals, and OKR

### Goals

1. Enable users without specialist knowledge to make a defensible choice in under two minutes.
2. Make claims-settlement quality a visible criterion at the point of purchase.
3. Reduce drop-off during comparison.

### Non-goals (version 1)

| Non-goal | Reason |
|---|---|
| Personalized pricing | Rates are approved; the platform is an intermediary |
| Risk prediction with machine learning | There is no input data before login (document 07b, decision 3) |
| Comprehensive, supplemental, and other insurance coverage | Version 1 is limited to third-party insurance |
| Removing offers from the list | Users must be able to see the whole market; recommendations are additive, not a replacement |
| Standalone app | Mobile web is sufficient |

### First-quarter OKR

| Objective | Key result | From | To |
|---|---|---|---|
| More informed choices | Quote-to-purchase conversion rate | 11% | 12.5% |
| Less decision friction | Drop-off during comparison | 62% | 50% |
| Confidence in the choice | Post-purchase satisfaction (CSAT) | 3.4 out of 5 | 4.0 out of 5 |

All three baseline figures are assumptions (N3, N4, T4 in document 01). If BimehBazaar provides actual data, this table will be recalculated.

---

## 4. Metrics

### North Star metric

**Share of need-fit purchases:** The share of purchases where users rate their choice as “a good fit for my needs” in a post-purchase survey.

I preferred this metric to conversion rate because conversion can be raised with bigger discounts without improving users’ choices. The North Star metric should measure something whose deterioration would mean the product has failed. Conversion alone does not meet that bar.

### Primary metric

Quote-to-purchase rate (`quote_to_purchase_rate`) = successful purchases ÷ comparison table views

I set the denominator to "table viewed" rather than "quote started" because the problem occurs during comparison. Using quote starts as the denominator would dilute the metric with drop-off in earlier steps.

### Secondary metrics

| Metric | Definition | Direction |
|---|---|---|
| Drop-off during comparison | Abandonment with `last_step=comparison` ÷ table views | ↓ |
| Time to decision | Median time from table view to purchase | ↓ |
| Support contact rate | Contacts about “which insurance?” ÷ purchases | ↓ |

### Guardrail metrics

| Metric | Stop threshold | What it detects |
|---|---|---|
| Price paid relative to median | More than 1.05 | The recommender is steering users toward more expensive options |
| **Insurer concentration (`insurer_concentration_HHI`)** | Change greater than 15% | Signal for investigation, not proof of commercial bias |
| Coverage reduction rate | Increase greater than 10% | The recommender is steering users toward less coverage |
| First-30-day complaints | Increase greater than 20% | Poor-fit choices |

**Insurer concentration is one product guardrail.** A change alone does not establish the existence or cause of commercial bias. Investigate changes independently alongside ranking rules, offer attributes and commercial terms.

---

## 5. Scope and user journey

### In scope

- Third-party motor insurance, passenger cars, personal use
- Mobile web
- At least three offers in the comparison table
- A questionnaire with 6–8 questions
- Recommendation card with an explanation
- Full list of offers (none removed)

### Out of scope

- Automatic renewal
- Comprehensive, supplemental, life, and travel insurance
- Installment payments within the assistant flow (terms are display-only)
- Native app

### User journey

```
Enter third-party insurance page
      ↓
[Smart Pick assistant card]  ← before prices are shown
      ↓
Questions 1–8  (with “I don’t know” and “Why do we ask?” options)
      ↓
Score calculated (server-side)
      ↓
Comparison table + Smart Pick card above it
      ↓
“Why this?” → show score components
      ↓
Select ← Pay ← Issue policy
      ↓
[Documents companion]  ← after purchase
```

I put the card before the prices. If users see the price list first, the cheapest option becomes their anchor, and every recommendation afterward looks "more expensive." The order of presentation sets the decision anchor.

---

## 6. User stories and acceptance criteria

### Story 1: A user without insurance knowledge

> As someone who doesn’t know what a deductible is, I want to answer a few simple questions so I can find out which insurance is right for me, without having to compare 15 rows of coverage myself.

**Acceptance criteria:**

- Answering “I don’t know” to any question does not stop the flow; a recommendation is still provided with lower confidence.
- Every question includes a “Why do we ask?” explanation.
- The questionnaire has no more than 8 questions.

### Story 2: A user who looks only at price

> As someone who always buys the cheapest option, I want to understand why a more expensive option might be better for me so I can justify my decision.

**Acceptance criteria:**

- The recommendation card shows at least two reasons in plain language.
- The “Why this?” button shows the score components and the weight of each one.
- If the top recommendation is not the cheapest, the price difference is shown in toman.

### Story 3: An expert user

> As someone who knows what I want, I want to see the full list with my own filters so the assistant doesn’t get in my way.

**Acceptance criteria:**

- The full list of offers is always available.
- User-selected sorting works.
- The assistant can be dismissed, and the dismissal choice is saved.

### Story 4: A user who doesn’t know what a claim is like

> As someone who has never filed a claim, I want to know each company’s track record for claims settlement so I don’t rely on price alone.

**Acceptance criteria:**

- Every offer has a claims-quality badge.
- The data source (Central Insurance) and its date appear next to the badge.
- If a company’s data is incomplete, that is stated explicitly, not hidden.

### Story 5: A user after purchase

> As someone who has bought a policy, I want to know which documents I need and where to take them so I don’t get stuck in bureaucracy.

**Acceptance criteria:**

- A personalized document checklist appears immediately after purchase.
- The status of each document (pending, submitted, approved) is visible.
- A “Contact an agent about this document” button includes the case number.

I added this story because 49 of 714 reviews (6.9%) mention problems with documents and authentication (V27). Example: “The police station gave me a letter saying the policy’s authenticity must be confirmed in writing, but nobody knows where I should go.”

---

## 7. Questionnaire specification

| # | Question | Options | What it determines |
|---|---|---|---|
| 1 | What do you mostly use your car for? | City driving / intercity / ride-hailing / light use | Hard filter (usage) |
| 2 | Where is your car parked at night? | Garage / street / yard | Theft-risk weight |
| 3 | Which province? | 31 provinces | Regional weight |
| 4 | What is your main concern? | Cost / claims / speed / I don’t know | Priority weight |
| 5 | Have you ever filed a claim? | Yes / no / I don’t know | Adjusts claims-quality weight |
| 6 | How do you prefer to pay? | Cash / installments / no preference | Affordability weight |
| 7 | What is your monthly budget? | Ranges | Soft filter |
| 8 | Do you know what coverage limit you want? | 70M / higher / I don’t know | Determines recommended limit |

**Rule:** Any question that does not affect the result must be removed. This rule has been applied in version 1, which is why the questionnaire was reduced from 12 initial questions to 8.

---

## 8. Recommendation logic (summary)

Full details are in document 07b. Summary:

```
smart_pick_score = 0.40 × CR + 0.35 × Fit + 0.15 × Affordability + 0.10 × Access
```

| Component | Data source | Weight |
|---|---|---|
| `CR` claims quality | Solvency, satisfaction rating, response time, complaint resolution rate (Central Insurance) | 40% |
| `Fit` | Coverage limit relative to vehicle value + user-stated priority | 35% |
| `Affordability` | Premium relative to median + installment availability | 15% |
| `Access` | Number of branches and claims centers | 10% |

The platform discount (`discount_pct`) does not enter the formula. It is shown alongside the recommendation as a clearly labeled value. If it were included in the score, the engine would promote companies with which BimehBazaar has better commercial agreements.

Missing data scores zero, not the average. In the first calculation I filled missing data with the median, and the result was that a company with less data ranked first. I corrected that flaw: each missing component scores zero, and a "data coverage" label is shown.

---

## 9. Functional requirements

| # | Requirement | Priority |
|---|---|---|
| F1 | Show the assistant card before the first price | Must |
| F2 | 8-question questionnaire with an “I don’t know” option | Must |
| F3 | Server-side score calculation with model versioning | Must |
| F4 | Recommendation card with at least two reasons | Must |
| F5 | “Why this?” page with score components | Must |
| F6 | Show claims-quality badge with source and date | Must |
| F7 | “Incomplete data” label for companies with limited data | Must |
| F8 | Full list of offers always available | Must |
| F9 | Ability to dismiss the assistant and save the choice | Must |
| F10 | Post-purchase document checklist | Must |
| F11 | Show installment terms in the comparison table | Should |
| F12 | Save answers for the next purchase | Should |

---

## 10. Non-functional, data, and legal requirements

### Performance

| Metric | Target |
|---|---|
| Score calculation time | Under 150 milliseconds |
| Card load time | Under 300 milliseconds |
| Accessibility | WCAG 2.2 AA |

### Data

- Company performance data is updated monthly from Central Insurance.
- Every value is stored with its date and source.
- One warning about data quality: company pages contain errors. The Tejarat-No page quotes Dana Insurance's satisfaction data (V32). Data must therefore be cross-checked against the original source before use.

### Legal and privacy

| Constraint | Implication |
|---|---|
| Rates are approved | The system cannot create personalized prices |
| The platform is an intermediary, not an insurer | An explicit disclaimer is required |
| Sensitive personal data | Minimize storage; hash license plates and national ID numbers |
| Misleading advertising is prohibited | Every reason must be defensible |

**Disclosure requirement:** Wherever the platform discount is shown, it must be clear that the discount comes from BimehBazaar, not the insurer.

---

## 11. Event tracking plan

The full taxonomy is in document 10. Summary of the 15 funnel events:

Order of events: `quote_started` ← `vehicle_selected` ← `policy_history_submitted` ← `coverage_ceiling_selected` ← `comparison_viewed` ← `offer_expanded` ← `sort_changed` ← `filter_applied` ← `recommendation_shown` ← `recommendation_reason_viewed` ← `recommendation_accepted` ← `checkout_started` ← `payment_method_selected` ← `purchase_completed` ← `quote_abandoned`

For neutrality, `sys_ranking_applied` must record `commercial_weight`. If this weight affects ranking and is not logged, a conflict of interest cannot be ruled out.

---

## 12. API contract (draft)

```
POST /api/v1/recommendations
{
  "session_id": "string",
  "vehicle": { "type": "sedan", "usage": "personal", "model": "206", "year": 1400 },
  "answers": { "parking": "street", "province": "tehran", "priority": "claim", ... },
  "coverage_ceiling": 70000000
}

200 OK
{
  "model_version": "v1.0",
  "recommended": {
    "insurer_id": "alborz",
    "score": 0.813,
    "components": { "cr": 0.813, "fit": 0.79, "affordability": 0.62, "access": 0.71 },
    "reasons": ["CR_TOP", "CR_RESOLVE", "FIT_COVERAGE"],
    "data_coverage": 1.0
  },
  "offers": [ ... ],
  "disclosure": { "discount_source": "bimebazaar", "discount_pct": 2.0 }
}
```

---

## 13. Dependencies, risks, and open questions

| Risk | Impact | Mitigation |
|---|---|---|
| **Commercial bias in ranking** | User trust and platform credibility | Exclude discounts from the score + HHI metric + independent review outside the sales team |
| Incomplete or outdated Central Insurance data | Incorrect recommendation | “Incomplete data” label + monthly updates |
| Users select “I don’t know” too often | Meaningless scores | Reduce weights + conservative default |
| The assistant frustrates expert users | Lose part of the market | Make it dismissible + keep the full list |
| Conflict with partners’ sales network (V14) | Internal resistance | Publicly disclose ranking logic |

**Open questions:**

1. Will BimehBazaar allow Central Insurance data to be shown in the ranking?
2. How will `ceiling_recommended` be calibrated? (Requires actual claims data)
3. Is `installment_max` available for each company through the API?
4. Where did the 40% weight for CR come from? **The honest answer: it is a design judgment, not an optimization.** It should be tested as an experimentable parameter in an A/B test.

---

## 14. Timeline (engineering estimate, not a commitment)

| Phase | Duration | Output |
|---|---|---|
| Technical discovery | 1 week | Confirm access to the Central Insurance API |
| Design | 2 weeks | Wireframes and clickable prototype |
| Build version 1 | 4 weeks | Questionnaire + engine + card |
| Usability testing | 1 week | 5–8 users |
| A/B test | 3 weeks | 2 weeks running + 1 week analysis |
| Launch | 1 week | Gradual rollout |

These figures are engineering estimates, not a commitment. They must be validated with the engineering team.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01b — F1 Tariff Verification]]
- [[05 — Q2 User Research Plan]]
- [[07b — Smart Pick Scoring Spec]]
- [[10 — Q7 Test Plan]]
