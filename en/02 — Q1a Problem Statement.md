---
tags: [bozhan, pm-project, q1, problem-statement]
status: draft
created: 2026-12-12
---

# 02: Problem Statement: Q1a

**Status:** Draft. Every claim carries a label: **[verified]** (from a live source or measured data), **[assumption]** (recorded in document 01, not yet confirmed), or **[analog]** (from another country/period).
**Source of numbers:** every number comes only from document 01.

---

## 1. Problem summary

A buyer of third-party or body insurance has to choose among several companies and several levels of coverage. If price is their only comparison criterion, they may miss the deductible, the financial liability cap and the exclusions, get stuck in the comparison, or call support to have it explained. **[assumption, F2, F3]** This problem has not yet been proven with Iranian behavioural data.

---

## 2. Observed evidence

- **[verified]** BimehBazaar's third-party page for the Pride carries a table with prices from six companies for the model 87. For example Sina / Moallem / Dey / Hooshmand Farda: 11,247,198 toman as the company price and 9,830,040 toman on BimehBazaar. (Source: `assets/sources/...` and the live page, 2026-12-11)
- **[verified]** The same page gives the minimum third-party financial liability for the Pride as 70 million toman and the maximum as 1,400 million toman. So the coverage cap is a real choice, not a hidden detail.
- **[verified]** The purchase flow on the page has three steps: price quote → document upload → issuance. Document upload can be an operational obstacle. **[assumption]** Whether this step actually causes drop-off has not yet been measured.
- **[verified]** The homepage shows 28 insurance company names (V13), and the total number is unknown.
- **[analog, Spain 2015–2018]** In the Mendeley motor portfolio, Lapse correlates weakly with premium (+0.066); claim history and the number of active policies have a stronger effect (V17). This evidence shows that "price is not the only factor in staying or leaving", but it **does not prove** that the Iranian user gets confused during comparison.
- **[analog, France 2011–2013]** In freMTPL2freq, claim frequency per year-exposure ranges from 0.08 to 0.57 across risk groups (V19). This data has no price and is not evidence for a user-experience problem; it only shows that risk heterogeneity is real.

---

## 3. What we still don't know

- **[assumption, F2]** At which stage of the funnel the user abandons. BimehBazaar's funnel data is not available to us (document 01, open question 1).
- **[assumption, F3]** What percentage of users understand the meaning of deductible and exclusions.
- **[assumption, F1]** Whether the base third-party tariff is in fact identical across companies. This can only be assessed by requesting a quote for identical conditions from several companies; the separate table on the Pride page shows that prices differ across companies.
- **[assumption]** The number of users who call to ask "which insurance suits me" (N5 = 4,200 calls per month). This figure is an assumption in document 01 and has no source.
- No interview has been conducted with an Iranian user (Q2).

---

## 4. Target user (draft)

- **Persona 1 (the uninformed buyer):** 28 to 45 years old, owns a personal car, renews third-party annually. **[assumption]** Their criterion is the cheapest option, because it is the only criterion they understand.
- **Persona 2 (the anxious comparer):** 30 to 50 years old, research-minded, opens more than one comparison tab and may fail to decide. **[assumption]**

Scope of phase one (document 01, section 5): third-party, body and supplementary health. Life, home and travel are outside this document.

---

## 5. Impact (anchored estimate, not a measurement)

The relationship that must be tested:

> Total impact = monthly quotes (N2) × quote-to-purchase conversion rate (N3) × share of recoverable abandonment at the comparison stage (N4)

These three numbers have not been measured for the Iranian market, but they are not baseless either: each is anchored to a published international benchmark, and our deviation from that benchmark has a reason:

- **Metric N3 = 11%** versus E3 (quote-to-issuance rate for motor insurance: 15 to 25% internationally). We have deliberately taken it lower, because lower trust, manual document review and instalment payment all delay the decision. **[estimate-assumption]**
- **Metric N4 = 62%** versus E4 (shopping-cart abandonment: 70.2% global average). We have taken it lower, because a user who has filled in the quote form has a higher purchase intent than a "shopping cart". **[estimate-assumption]**
- **Metric N2 = 180,000 quotes per month** has no external anchor; it is purely a working assumption to make the calculation possible. **[assumption]**

**Honestly:** if N4 is wrong (say 20% rather than 62%), the whole argument about the size of the opportunity becomes shaky. The direction of the problem does not change, but the number justifying investment does.

### 5-a. Anchored estimates and the engineering estimate used

| ID | Quantity | Value | Anchor source |
|---|---|---|---|
| E1 | Quote form completion, insurance landing page | median 18.2% (6.6% across all industries) | Unbounce 2024, 41,000 pages, 464M visits |
| E2 | Visitor-to-lead at an insurance aggregator | median 6.2% (p25 3%, p75 12%) | WordStream 2024 |
| E3 | Quote to issuance, motor insurance | 15–25% | Astoria Company |
| E4 | Shopping-cart abandonment | 70.2% average; mobile 85.65% versus desktop 73.07% | Baymard; device breakdown Barilliance |
| E5 | **Engineering estimate:** rule-based engine 2–4 sprints; ML model 3–6 months; target latency under 150ms |, | Engineering estimate, not a measurement |

Wherever these numbers are cited in Q3 to Q7, the E identifier is given and it is explicitly written as an "anchored estimate" or an "engineering estimate".

---

## 6. Constraints

- **Regulation:** the base tariff is set by the Central Insurance of Iran (F1, not yet confirmed). The system cannot produce a personalised price; only ranking and explanation. (document 01, section 7)
- **Legal role:** the platform is a broker, not an insurer. The explanation of "why this recommendation" must be defensible. (document 01, section 7)
- **Data:** no Iranian funnel, quote or conversion data is available. The analog data (V16, V19) has no price or funnel and is used only for context.

---

## 7. Open questions and next step

- [ ] Can BimehBazaar's funnel data (stage, time, device) be obtained? (question 1 of document 01)
- [ ] Test F1: request a quote for one fixed car from three companies with identical input. (document 01, F1)
- [ ] 5 to 8 exploratory interviews with buyers and renewers (Q2).
- [ ] Where does N4 come from? If there is no internal data, it must remain an assumption and be tested in Q7.

---

## 8. What this document does not claim

- This document does not say the problem is "the mobile experience" or "drop-off at payment". Those two appeared in an earlier draft, which came from a generic template sample, and there is no evidence for them. If they are raised later, they are permissible only as **product hypotheses** with an explicit label, not as findings.
- This document does not describe the solution (which algorithm, which UI).
- Success metrics and targets are defined in Q7; here it is only the problem.
