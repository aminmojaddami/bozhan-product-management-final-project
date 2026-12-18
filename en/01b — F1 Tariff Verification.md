---
tags: [bozhan, pm-project, f1, tariff, verification, bimehbazaar]
status: working
created: 2026-12-11
question: F1, uniformity of the third-party base tariff
verdict: verified (with one explainable exception)
---

# 01b: Testing F1: uniformity of the third-party base tariff

**Hypothesis under test (F1):** the third-party motor insurance base tariff is set by the Central Insurance company and issued identically to all insurers; the difference in final price comes from the no-claims discount, the late-payment penalty and optional coverages.

**Verdict: Confirmed.**

---

## 1. Primary evidence: the platform's own explicit statement

From the page `bimebazar.com/third-party-insurance/peugeot-206/` (reviewed 1405/09/10 = 1 Dec 2026):

> "The base rate for Peugeot 206 insurance in year 1405 (2026) is **10,513,200 toman**, and this rate **is calculated identically across all insurance companies according to the Central Insurance company's ruling**."

And elsewhere on the same page:

> "The base price of third-party insurance for the Peugeot 206 in year 1405 (2026) is 10,513,200 toman. The final amount of the insurance is calculated according to the **no-claims discount, the financial liability cap, the type of use, the vehicle's model year and the late-payment penalty**."

This is the structure of F1, stated by a seller with no incentive to play down price differences. **The weight of this evidence is high**, because a platform whose positioning is "the best price" admits that the base rate is identical.

---

## 2. Second evidence: the published cross-company price table

The table on the same page, for a Peugeot 206 **model year 1404 (2025)**:

| Insurance company | Price (toman) | BimehBazaar price (toman) | Difference |
|---|---:|---:|---:|
| Saman | 12,209,383 | 10,660,000 | **−12.69%** |
| Razi, Sina, Moallem, Day, Hooshmand Farda, Mihan | 12,209,383 | 10,670,989 | −12.60% |
| Pardis | 12,209,383 | 11,353,493 | −7.01% |
| Dana, Alborz, Ma | 12,209,383 | 11,965,184 | −2.00% |
| Asia, Parsian, Novin, Kowsar | 12,209,383 | 12,209,383 | 0.00% |
| Iran | 12,522,444 | 11,895,069 | −5.01% |

**How to read this table:**

1. **The "Price" column is exactly identical in 5 of the 6 groups: 12,209,383 toman.** This is the numerical confirmation of F1. If the tariff were not uniform, this column could not be identical.
2. **The "BimehBazaar price" column varies between 10,660,000 and 12,209,383, i.e. a 1,549,383 toman (14.5%) difference.** So **the final price on the platform really does differ.**
3. **But the source of that difference is not the insurer; it is the platform itself.** The discounts sit on fixed steps: 0%, 2%, 5%, 7%, 12.6%, 12.7%. This step pattern is the signature of a **commission rate / commercial agreement**, not an actuarial calculation.

### Consequence for the project thesis (an important correction)

Document 01 previously said "the best price in third party is effectively an illusion, because the price is identical". **That statement is half-true and must be corrected:**

- The **base rate** is identical (F1 confirmed).
- But the **final price on BimehBazaar is not identical**; it varies by up to 14.5%.
- And that difference **comes from the platform's commercial agreement with the insurer**, not from product quality.

**A sharper conclusion:** "cheapest" on BimehBazaar is a **commercial signal**, not a fit signal. A user who takes the cheapest is in fact choosing the product on which the platform gives the largest discount. A transparent recommender has to disclose this, and it upgrades conflict of interest V14 from a "theoretical risk" to a **"measurable risk"**.

---

## 3. Financial liability cap: confirmed structure

From the same page:

| Type of liability | Amount |
|---|---|
| Minimum financial liability | 70 million toman |
| Maximum financial liability | 1 billion 400 million toman |

> "The financial liability cap **is identical for all vehicles**."

**What was not published:** the platform says "raising the financial coverage cap increases the premium" but **publishes no coefficient or table for that increase**. So a numerical comparison of 70M against 140M **cannot be extracted from public sources** and must be measured with a live quote (section 5).

---

## 4. Payment terms and promotional badges (confirmed)

| Item | Value | Source |
|---|---|---|
| Maximum number of instalments | 11 instalments | Third-party page, 206 |
| Down payment | No down payment | Home page (V10) + third-party page |
| Cheque/promissory note | No cheque or promissory note required | Third-party page, 206 |
| Issuance | Same day, orders until 21:00 | Home page (V11) |
| Promotional badge | "Credit, no down payment" on third party and body | Home page |

**Product note:** "11 instalments without a cheque" is a real advantage for which the price comparison table **has no column at all**. So the user cannot see which company offers instalments and which does not.

---

## 5. What I could not do, and why that is itself a finding

**Original objective:** a live like-for-like quote for a Peugeot 206, model year 1400 (2021), with a 3-year discount, at three companies (Iran, Dana, Tejarat-No), at two caps, 70M and 140M.

**Result: not done.** Reason:

1. The "quote by plate" path requires a **real plate number + the owner's national ID** and a query to the Sanhab system. Without that, the real no-claims discount cannot be obtained.
2. The "without plate" path has a multi-step form (type, use, brand, model, year, insurance history, start/end date) and **its validation of Jalali dates resisted browser automation**; the form never reached the price step.
3. **Tejarat-No is not in the published price table**, so even with the form completed there was no guarantee it would return a price for all three companies.

**This is a methodological limitation, not a result.** It must be recorded explicitly: a claim that "70M versus 140M differs by such-and-such toman" **would be fabricated without a live quote**, and will not be written in this document.

**This is itself a product finding:** a like-for-like price quote, even for an analyst, depends on recorded vehicle data. For an ordinary user that means **there is no price at all before entering information**, which is consistent with "decision paralysis at the comparison stage" (F2), although it does not prove it.

---

## 6. The platform itself says price is not enough

From the same page, the closing paragraph:

> "If you intend to buy or renew third-party insurance for a Peugeot 206, **comparing price alone is not enough.** Besides the premium amount, you should also check the financial liability cap, the size of the no-claims discount, the option to pay in instalments and the **service quality of the insurance company**."

**This sentence records the product gap in the platform's own language:** BimehBazaar tells the user "also assess service quality". On the results page, the Azar screenshot shows claim-payment ability and branch count on the cards, so quality data is displayed. What is missing is an explanation of how that data relates to the user's choice: the logic behind the "BimehBazaar suggestion" sort is not visible from outside, and the user does not enter their own priority.

This connects directly to the Smart Pick design (document 07b).

---

## 7. Effect on downstream documents

| Document | Effect |
|---|---|
| **01 (Assumptions register)** | F1 upgraded from "medium-high" to **verified**; the sentence "the price is identical" must be corrected |
| **02 (Problem statement)** | Sharpen the problem axis from "misleading price" to "**price is a commercial signal, not a fit signal**" |
| **06 (Competitor analysis)** | Record BimehBazaar's step discounts as the platform's pricing strategy |
| **07b (Smart Pick)** | Disclosing the origin of the discount as a design requirement |
| **08 (PRD)** | The "payment terms" and "service quality" columns must be added to the comparison table |

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[07b — Smart Pick Scoring Spec]]
- Source: `https://bimebazar.com/third-party-insurance/peugeot-206/` (visited 2026-12-11)
