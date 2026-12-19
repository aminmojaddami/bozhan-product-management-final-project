---
tags: [bozhan, pm-project, assumptions]
status: working
created: 2026-12-03
---

# 01: Assumptions & Data Register

**Project:** Design and implementation of a personalized insurance recommendation service (Recommender System) on an online insurance purchase platform
**Path:** `D:\education\bouzhan school\final project`

> **This document is the single source of truth for numbers.** Every number used in Q1 through Q7 comes only from here. If a number is not here, add it here; do not rewrite it in another document.

---

## 1. Why this document exists

The seven-question proposal carries a specific risk: contradictory numbers across documents. If the PRD says "62% abandonment" and the test plan says "55%", the reviewer reads that as a weakness in rigor, and rigor is one of the explicit evaluation criteria.

The solution is to define one table of numbers once, with a confidence-level label on each value.

---

## 2. Verified Data (Verified)

These items were read from live sources, not guessed.

| # | Finding | Source | Date |
|---|---|---|---|
| V1 | Azki product taxonomy: third-party, body, motor, home (fire/earthquake/elevator), supplementary (individual/family/corporate), life, mobile, implant | azki.com homepage | 2026-12-03 |
| V2 | In addition to insurance, Azki has three side business lines: Azki-Vam (credit), Azki-Club (loyalty), car services (fines) | azki.com | 2026-12-03 |
| V3 | Azki offers installment purchase over 3 to 11 months without a check/guarantor | azki.com | 2026-12-03 |
| V4 | Azki explicitly lists "under Central Insurance supervision" as a trust signal | azki.com | 2026-12-03 |
| V5 | BimehBazaar positioning: "online insurance purchase with comparison of all companies and **best price**" | search result, site title | 2026-12-03 |
| V6 | Bimeh.com: "consultation, comparison, price quote and purchase" from "more than 20 reputable insurance companies" | search result | 2026-12-03 |
| V7 | All three domestic platforms follow the same pattern: choose insurance type ← quote ← compare ← purchase | direct observation | 2026-12-03 |
| V8 | **BimehBazaar taxonomy from the homepage:** third-party (sedan/pickup/truck), body (sedan), third-party motor (single/twin cylinder), supplementary (individual/family/corporate), life (life and investment), travel (domestic/foreign/pilgrims), fire (apartment/villa), elevator (residential/commercial/office), physician liability, building manager liability, employer liability, personal accidents | homepage snapshot, `assets/sources/2026-12-08-bimebazar-homepage` | 2026-12-08 |
| V9 | **Positioning on the live site:** "the online marketplace for comparing and buying the best insurance"; V5, which had come from a search result, is now confirmed from the page itself | same snapshot | 2026-12-08 |
| V10 | Credit sales model: "credit, no down payment" for third-party and body, i.e. installment payment with no down payment, not just cash payment | same snapshot | 2026-12-08 |
| V11 | Operational promise: "if you order by 9 PM, your policy is issued today"; same-day issuance is announced as a competitive advantage | same snapshot | 2026-12-08 |
| V12 | Three independent entry points on the homepage: **policy renewal**, **installment payment**, **order tracking**; renewal is a first-class path, not a sub-item of purchase | same snapshot | 2026-12-08 |
| V13 | **28 insurance company names** are listed on the homepage; there is also a "view other insurance companies" link, so the total count cannot be determined from this snapshot | same snapshot | 2026-12-08 |
| V14 | **Partner sales channel:** "earn income / BimehBazaar partners / instant commission payout"; the platform has a seller/agent network whose income is commission | same snapshot | 2026-12-08 |
| V15 | The car selector on the homepage shows only the 13 most frequent models (Tara, Tiggo 7, Tiggo 5, Pars, Samand, Pride, 405, Tiba, Dena, 206, 207, L90, Rana) + "show all cars" | same snapshot | 2026-12-08 |
| V25 | **User review corpus:** 714 valid reviews across 9 company pages (Tejarat-No 219, Iran 158, Taavon 127, Razi 66, Parsian 51, Alborz 30, Sina 23, Asia 21, Dana 19), range 1398/06 (Aug 2019) to 1404/07 (Sep 2025) | direct extraction from bimebazar.com/companies/*, `assets/sources/bimebazar-reviews/reviews_raw.jsonl` | 2026-12-11 |
| V26 | **Strongly positive and filtered sentiment distribution:** 664 "recommend" versus 12 "do not recommend" (98.2%); 148 reviews (20.7%) are ≤15 characters; median text length 47 characters | same corpus | 2026-12-11 |
| V27 | **Price is the most frequent axis at the moment of purchase:** 174 reviews (24.4%) mention price/discount; claims 108 (15.1%); support 56 (7.8%); trust 51 (7.1%); document/authenticity problems 49 (6.9%) | same corpus, keyword coding | 2026-12-11 |
| V28 | **All 12 negative reviews are about claims payment (10 of 12 explicitly)**, and no negative review about price or the site interface was found | same corpus | 2026-12-11 |
| V29 | **23 reviews (3.2%) explicitly say "I have not had a claim, so I don't know what the payment quality is like"; 19 of those nevertheless clicked "recommend"**, direct evidence of information asymmetry | same corpus | 2026-12-11 |
| V30 | **Difficulty of comparison is almost absent from the corpus (6 reviews, 0.8%)**, but this absence is evidence, not evidence of absence, because a user who abandons does not leave a review | same corpus | 2026-12-11 |
| V31 | **Company pages publish performance data quoted from the Central Insurance:** loss ratio, market share, growth rate, number of complaints filed/resolved, solvency level, response time, satisfaction rating. Example (Tejarat-No, 1404): loss ratio 58.24%, 314 complaints filed / 286 resolved, solvency 4 of 5, response time 3 days | company pages, quoted from the Central Insurance | 2026-12-11 |
| V32 | **Content error on the site:** the "Tejarat-No Insurance" page says "overall customer satisfaction with **Dana Insurance** was 92%"; the text was copied from the Dana page. The content of these pages cannot be cited without cross-checking against the primary source | direct observation | 2026-12-11 |
| V33 | **Retraction of an old claim:** `bimebazar.com` **is reachable** from this network (307/301 response, then full load in the browser). The "DNS blocked" claim in the previous version of this document was wrong; curl hit a redirect loop because of bot protection, not because of missing DNS | direct test with a browser | 2026-12-11 |
| V34 | **F1 confirmed:** "the base rate for Peugeot 206 insurance in 1405 is **10,513,200 toman**, and this rate **is calculated identically across all insurance companies per the Central Insurance directive**" | BimehBazaar Peugeot 206 third-party page (revised 1405/09/10 = 1 Dec 2026) | 2026-12-11 |
| V35 | **Cross-company price table (1404 model):** the "price" column is exactly **12,209,383** toman in 5 of 6 groups; Iran **12,522,444**. The "BimehBazaar price" column ranges from **10,660,000** (Saman) to **12,209,383** (Asia/Parsian/Novin/Kosar), i.e. a **14.5% difference** | same page | 2026-12-11 |
| V36 | **Platform's tiered discount structure:** 0% (Asia, Parsian, Novin, Kosar) / 2.00% (Dana, Alborz, Ma) / 5.01% (Iran) / 7.01% (Pardis) / 12.60% (Razi, Sina, Moallem, Day, Hooshmand Farda, Mihan) / 12.69% (Saman). A tiered pattern = commercial agreement, not actuarial calculation | computed from V35 | 2026-12-11 |
| V37 | **Financial liability cap:** minimum **70 million**, maximum **1 billion 400 million** toman; "identical for all vehicles". **The premium increase coefficient per cap is not published** | same page | 2026-12-11 |
| V38 | **Payment terms:** up to **11 installments**, **no down payment**, **no check or promissory note**; same-day issuance for orders placed by 9 PM | same page + V10/V11 | 2026-12-11 |
| V39 | **The platform's admission of a product gap:** "price comparison alone is not enough... also check the **service quality of the insurance company**", yet the user interface has no tool for measuring service quality | same page | 2026-12-11 |
| V40 | **Method limitation (recorded):** the live same-condition quote (Peugeot 206 model 1400, 3-year discount, 70M versus 140M, three companies Iran/Dana/Tejarat-No) **was not performed**. The "with plate" path requires a real plate + national ID and a Sanhab quote; the "without plate" path stalled at Jalali date validation. **Tejarat-No is also not in the published table.** So there is no comparative number for 70M/140M in this project, and none should be fabricated | direct attempt, documented in [[01b — F1 Tariff Verification]] | 2026-12-11 |
| V16 | **Analogue data (Spain):** Mendeley motor portfolio, 105,555 rows, 30 columns, 53,502 policyholders, 2015-11-05 to 2018-12-31. Includes premium, claim cost, vehicle value, Lapse, renewal, channel and history | `assets/sources/mendeley-motor-portfolio/motor_vehicle_insurance_data.csv` | 2026-12-11 |
| V17 | **Key findings on the V16 data:** overall Lapse rate 20.41%; 81.39% of policy-years without a claim; the top 1% of claimants account for 26.6% of total claim cost. Lapse correlation with premium is weak (+0.066) and with vehicle value close to zero (−0.011); it is positive with claim history (+0.062) and number of active policies (+0.116). Lapse by premium decile runs from 17.6% (cheapest) to 24.2% (most expensive). 95.8% of policyholders hold only one policy | same analysis, `analysis_output.txt` + `lapse_vs_price_output.txt` | 2026-12-11 |
| V18 | **V16 limitations:** the data is Spain and 2015–2018, not Iran. There is no column for quote, conversion, click, session, funnel, competitor, coverage or rider, so it confirms neither F1, nor F2, nor F4 | schema review in `profile_dataset.py` | 2026-12-11 |
| V19 | **Analogue data (France):** freMTPL2freq, 678,013 third-party policies, 12 columns, roughly 2011–2013. 94.98% without a claim; mean Exposure 0.529 years; frequency 0.1007 claims per exposure-year. **Dispersion of claim frequency across different groups:** by BonusMalus: 0.0802 (BM=50, 56.7% of portfolio) → 0.1133 → 0.1582 → 0.3705 (BM 101–150) → 0.5677 (BM 151+). Region: A rural 0.0817 → F urban 0.1391. Vehicle age: 0–3 years 0.1256 → 16+ years 0.0648. This file has no price/tariff; therefore we cannot say these differences were observed "within an identical tariff" | `assets/sources/fremtpl2freq/` (`analysis_output.txt`) | 2026-12-11 |
| V20 | **V19 limitations:** **no premium/price column at all** → price sensitivity, dynamic pricing and willingness to pay cannot be computed with this file. No coverage/rider/commission/quote/conversion/funnel column → segmentation based on purchase motivation is not possible. It carries no insurer identity. It is France 2011–2013. Observed BonusMalus range 50–230 (documentation: 50–350) | same analysis, sections 2 and 5 | 2026-12-08 |

### Rejected Sources: a decision, not an oversight

| # | Source | Reason for rejection | Date |
|---|---|---|---|
| R1 | Kaggle: "Motor Insurance Premium Data India (2016-2023)" (`bhanageviraj`) | Kaggle's own listing: **1 CSV file, 4 kilobytes**, i.e. about 30 rows, not an aggregation of 30 companies over 8 years. Worthless for market benchmarking; the correct substitute: Central Insurance annual statistics | 2026-12-08 |
| R2 | Claims in the docx brief at the project root (Tier 1/2) | The brief was generated by a model; its numbers do not enter the register until the primary source has been seen | 2026-12-08 |

**Conclusion from V5 and V7 (important):** the main competitor, BimehBazaar, has defined itself on the **price** axis. That is precisely the axis we go on to argue is the wrong one.

**Conclusion from V8 to V15 (important):** three findings from this snapshot bear directly on recommender design and were not in document 01 before:

1. **Renewal (V12) is the main path for user return.** So the recommender should not optimize only for "first purchase"; the renewal scenario for third-party/body should be examined within the research scope. That renewal is in fact the highest-volume path is still a hypothesis and must be measured with data.
2. **Credit sales (V10) is an axis relevant to affordability, but not necessarily an input to the recommender.** This capability should be taken into account in comparing flows and the value proposition; we need to test whether the user should declare payment capacity directly, and whether installments are available for all policies/companies.
3. **The partner channel (V14) shows that the sales network is also a stakeholder.** The possibility of conflict between commission and impartial advice should be raised as a risk/research question; the snapshot confirms the existence of the network, not the occurrence of conflict.

**Source limitation:** this file is only a snapshot of the homepage; it does not contain the comparison page, the quote form, the actual funnel or the prices of three companies. Seeing the homepage does not confirm F1 (uniform tariff) or F2 (drop-off at comparison).

**About the analogue data (V16–V18):** this dataset is used for three things and not for the rest:

1. **What it does:** it shows "stay/leave" (Lapse) behavior at portfolio level and tells us that the assumption "the user responds only to price" is overstated: the correlation between price and Lapse is weak, and claim history and number of active policies have a larger effect.
2. **What it does not do:** it contains no funnel, quote, conversion or competition data; so **F2 and F4 remain assumptions** and no funnel number in Q5/Q7 should come from this file.
3. **How it is used in the document:** only as "analogue evidence" in Q3 (competitive/market analysis) and as support for the argument that "non-price factors matter", with explicit mention of the country and time range. Direct transfer of the ratios to the Iranian market is not permitted.

---

## 3. Key Hypotheses (Hypotheses)

Each hypothesis has three things: a claim, a confidence level, and a validation method.

> One thing to be clear about first: the analogue data V16 tests **none** of F1 through F4 (reason: V18). Any confidence level you see below comes from Iranian evidence, not from this dataset.

### Hypothesis F1: Uniform third-party tariff; confidence: **Verified** (2026-12-11)

> **Claim:** the base third-party insurance tariff is set by the Central Insurance and issued identically to all companies. Differences in final price between companies come mainly from three sources: no-claims discount (incentive discounts), late-payment penalty, and optional coverages.

**Confirmed, direct evidence:** the BimehBazaar Peugeot 206 third-party page states explicitly that "the base rate ... is 10,513,200 toman and this rate **is calculated identically across all insurance companies per the Central Insurance directive**" (V34). The cross-company price table on the same page also shows that the "price" column is exactly 12,209,383 toman in 5 of 6 groups (V35). Details: [[01b — F1 Tariff Verification]]

**Important correction relative to the previous version of this document:** the sentence "the best price in third-party is effectively an illusion because the price is identical" **was wrong.** The base rate is identical, but **the final price on BimehBazaar differs by up to 14.5%** (10,660,000 to 12,209,383), and the source of that difference is **the platform's own discount**, not the insurer. The discounts sit in tiers of 0%, 2%, 5%, 7%, 12.6%, 12.7% — the signature of a commercial/commission agreement.

**Sharper implication:** "cheapest" on BimehBazaar is a **commercial signal**, not a fit signal. This upgrades the conflict of interest in V14 from a theoretical risk to a **measurable risk**.

### Hypothesis F2: Drop-off at the comparison stage; confidence: low (working assumption)

> **Claim:** the biggest drop-off point in the funnel is the "comparison" stage, not "quote" or "payment", because the user faces 15+ coverage rows and technical terminology and suffers decision paralysis.

**How to validate:** funnel analysis on real event data. Until then, this number is an **assumption**.

### Hypothesis F3: Low user domain knowledge; confidence: high (now with qualitative evidence)

> **Claim:** the majority of users do not know the meaning and significance of the differences between "deductible", "exclusions" and "additional coverage". This appears directly in the course problem-statement text, so it is a course-level assumption, not ours.

**Supporting evidence (V29):** 23 reviews (3.2%) explicitly say "I have not had a claim, so I don't know what the payment quality is like", and 19 of those same people still clicked "recommend". That is, the user **knows that they do not know** and decides anyway.

### Hypothesis F4: Value of the Explanation Layer; confidence: medium (upgraded from low)

> **Claim:** if the system gives a **reason** alongside the recommendation ("we recommend this because X"), trust and purchase rates go up.

**Indirect evidence (V28 and V29):** the gap "I know the price, I don't know the claims quality" is exactly where explainability creates value. All 12 negative reviews are about claims, not price, so the explanation should be about **service quality**, not just price logic.

**Not yet confirmed:** we have no evidence that an explanation raises the purchase rate. This must be tested in Q7.

---

## 4. Baseline Numbers: Single Source of Truth

> All numbers below are **Assumed** unless stated otherwise. Scale: monthly.

| ID | Metric | Value | Unit | Type |
|---|---|---|---|---|
| N1 | Monthly platform sessions (Sessions) | 1,200,000 | sessions | assumption |
| N2 | Monthly quote requests (Quote requests) | 180,000 | requests | assumption |
| N3 | Quote → purchase conversion rate | 11% | percent | estimate-assumption, anchored to E3 (15–25% international) and deliberately lower |
| N4 | Drop-off at the comparison stage | 62% | percent | estimate-assumption (F2), anchored to E4 (70.2% global average) |
| N5 | Support calls on the topic "which insurance suits me" | 4,200 | calls/month | assumption |
| N6 | Average third-party premium | 8,500,000 | rial | assumption |
| N7 | Mobile share of traffic | 78% | percent | assumption |
| N8 | Number of insurance company names visible on the homepage | 28 | names | verified from V13; the total number of companies purchasable from this snapshot is not determinable and is probably higher |

### 4-a. Trend-anchored estimates

> **Rule for this section:** these are neither "facts" nor "baseless guesses". They are estimates anchored to a published international benchmark so that they are defensible. In documents they are cited with the label **[estimate-assumption]**, not **[verified]**.

| ID | Quantity | Value | Anchor and source | Why it can / cannot be used for Iran |
|---|---|---|---|---|
| E1 | Quote form completion rate on an insurance landing page | median 18.2% (all industries 6.6%, financial services 8.3%) | Unbounce 2024, 41,000 landing pages, 464 million visits | Usable as an optimistic ceiling; the Iranian market, with lower trust and installment payment, is probably lower |
| E2 | Visitor → lead rate at an insurance aggregator | p25 3% / median 6.2% / p75 12% | WordStream 2024 (reflected in ConversionBench) | The closest benchmark to BimehBazaar's business model |
| E3 | Quote → issuance rate, car insurance | 15–25% | Astoria Company (cited in theonrep, 2026); home 20–30%, life 10–20% | **Our N3 (11%) is deliberately below this range**, because: lower trust, manual document review, and installment payment which defers the decision. If real data came in higher, the thesis would not be weakened; only the size of the opportunity would shrink |
| E4 | Shopping cart abandonment rate | global average 70.19–70.22% (average of 50 studies, 2006–2025); mobile 85.65% versus desktop 73.07% (older Barilliance data; newer version 80.8% versus 73.9%) | Baymard Institute; device breakdown from Barilliance | **Our N4 (62% drop-off at the comparison stage) is below the global average**, which makes sense, because a user requesting a quote has higher purchase intent than a "shopping cart". The direction mobile > desktop transfers; the exact number does not |
| E5 | Engineering estimate of time and latency | rule-based engine: 2–4 sprints (4–8 weeks); ML model: 3–6 months; target latency under 150 milliseconds at quote time | **an engineering estimate, not a measurement**, based on the common microservice and feature flag pattern | Used in Q4/Q5 as a defensible estimate; the document must explicitly say "estimate", not "commitment" |

**How to use:** wherever we refer to an international rate in Q3 through Q7, we cite the E identifier and write "anchored estimate". None of E1–E4 has been measured for the Iranian market.

### Targets: for Q7

| ID | Metric | From | To | Type |
|---|---|---|---|---|
| T1 | Quote → purchase conversion rate | 11% | 14% | target (+27% relative) |
| T2 | Comparison-stage drop-off | 62% | 50% | target |
| T3 | Support calls "which insurance" | 4,200 | 3,200 | target (−24%) |
| T4 | Satisfaction with the choice (post-purchase CSAT) | 3.4/5 | 4.0/5 | target |

**Consistency rule:** T1 and T2 are interdependent. Reducing drop-off from 62% to 50% must logically explain part of the conversion increase. In Q7 we make this relationship explicit.

---

## 5. Product Taxonomy

Based on V1, the scope of phase one:

| Category | Subcategory | In phase 1? | Reason |
|---|---|---|---|
| Third-party | sedan, pickup, truck | Yes | high volume, uniform tariff (F1), obvious pain |
| Body | sedan, pickup | Yes | requires inspection, coverage complexity |
| Supplementary medical | individual, family | Yes | high coverage variety, hard decision |
| Life | — | No | long decision cycle, different regulation |
| Home | fire, earthquake | Phase 2 | — |
| Travel | — | Phase 2 | seasonal |
| Mobile / implant | — | No | simple products, low recommendation value |

**Scope decision:** phase one focuses on the three categories that involve a "hard decision". Mobile and implant are excluded because choosing them is nearly obvious and the recommender's value is zero. This is itself a defensible product decision.

---

## 6. Personas: Draft

### Persona 1: "The Uninformed Buyer"
- 28–45 years old, owns a personal car, renews third-party annually
- Does not know what a deductible is; looks for "the cheapest" because that is the only criterion they understand
- **Job:** "When my insurance is due, I want to be sure my choice is right without reading 15 pages of terms"
- Risk: price-based choice → dissatisfaction at claim time

### P2: "The Anxious Comparer"
- 30–50 years old, highly educated, a researcher by nature
- Stays 40 minutes on the comparison page, opens 6 tabs, and ultimately abandons
- **Job:** "I want to be sure I am not missing anything"
- Risk: decision paralysis → drop-off (this is N4)

### P3: "The Small Business Owner"
- Small fleet (2–10 vehicles), employee supplementary insurance
- Needs multi-item comparison and documentation
- **Job:** "I want to decide for 8 vehicles in 2 hours, not 2 weeks"

---

## 7. Regulatory Constraints

> **This section is critical in the PRD.** An insurance recommender in Iran cannot do just anything.

| Constraint | Consequence for the product |
|---|---|
| The tariff is issued by the Central Insurance (F1) | The system cannot create a "personalized price"; only ranking and explanation |
| The platform is an intermediary, not an insurer | Legal liability for advice must be clarified; disclaimer needed |
| Sensitive personal data (vehicle, health) | Privacy compliance; minimal storage |
| Misleading advertising is prohibited | The "why this recommendation" explanation must be defensible, not marketing |

**Design consequence:** the product must be a "transparent advisor", not a "magic engine". This constraint makes the product better: explainability comes from a legal requirement, not from taste.

---

## 8. Open Questions

1. Will BimehBazaar give the product team funnel data? (If not, F2 remains an assumption)
2. Is the quote API available for all listed companies (28 visible names, V13), or are some of them manual?
3. Does the regulator allow "algorithmic ranking", or must it be rule-based?
4. What is the phase-one budget? (direct effect on Q4)

---

## 9. Links

- [[00 — Master Index]]
- [[02 — Q1a Problem Statement]]
- [[06 — Q3 Competitive Analysis]]

---

*Status: working draft. Numbers will be updated after F1 confirmation and access to funnel data.*
