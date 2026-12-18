---
tags: [bozhan, pm-project, q2, research, social-listening, bimehbazaar]
status: working
created: 2026-12-11
method: observational / review-corpus analysis
---

# 05: Q2 User Research Plan

**Project:** Personalised insurance recommendation service (Recommender System), BimehBazaar
**Question status:** Q2 is **optional** in this course, but "comprehensiveness" is an evaluation criterion.

---

## 1. Methodological decision: why interviews were dropped

**Decision:** The exploratory interview is dropped and replaced by **review-corpus analysis**.

**The honest reason:** we had no access to a sample of actual BimehBazaar buyers. In the network around us, many people **know** BimehBazaar but **have never used it**; knowing the brand is not the same as having used the product. Interviewing "people who have heard the brand name" would not have produced data on real purchase behaviour; it would only have measured general attitudes toward the brand.

**This is a limitation, not a superior choice.** Interviews give you the "why"; review analysis gives you the "what". In section 5 we set out what this method cannot answer.

---

## 2. Method: corpus, sampling frame, and coding

### 2.1 Corpus

| Item | Value |
|---|---|
| Source | "Insurance companies as seen by customers" pages on bimebazar.com |
| Reviews collected | **737** raw rows → **714** valid reviews after cleaning |
| Companies covered | 9 companies (Tejarat-No 219, Iran 158, Taavon 127, Razi 66, Parsian 51, Alborz 30, Sina 23, Asia 21, Dana 19) |
| Review date range | 1398/06 (Aug 2019) to 1404/07 (Sep 2025) |
| Extraction date | 2026-12-11 |
| Raw file | `assets/sources/bimebazar-reviews/reviews_raw.jsonl` |

**Why these 9 companies?** They are all the companies with at least 15 reviews. Companies with 1–5 reviews were excluded because they were not enough to analyse patterns.

### 2.2 Sampling frame and its biases

This corpus **is not a random sample of BimehBazaar users.** It has three structural biases that must be stated plainly:

1. **Survivorship:** only someone who **completed** a purchase leaves a review. Someone who abandoned at the comparison stage is not in this data. That means **F2 (drop-off at comparison) cannot be measured with this data**, and that is exactly where it matters most.
2. **Platform hosting:** the reviews sit on a domain that earns commission on sales. 98.2% of reviews are "I recommend"; that rate is abnormal for any review platform and indicates that **filtering/moderation exists**. So the sentiment distribution cannot be generalised to all users.
3. **The unit being judged is the insurer, not the platform:** on this page the user is judging "which company", not "the comparison experience on BimehBazaar". So the data speaks to **selection criteria**, not to the comparison interface.

**Consequence:** this corpus is valid for "discovering decision dimensions"; it is not valid for "estimating rates".

### 2.3 Coding

Coding is **keyword-based**, not manual coding by two coders. We chose it for transparency and reproducibility, though it is less precise than systematic qualitative coding. The codes:

| Code | Keywords (sample) |
|---|---|
| `price` | price, cheap, discount, expensive, rate, cost |
| `claim` | claim, compensation, accident |
| `support` | support, responsive, call, advice, follow-up |
| `trust` | trust, official, Central Insurance, licence, transparent |
| `docs_problem` | document, letter, authentication, authenticity, postcode |
| `speed_online` | fast, online, urgent, same day |
| `installment` | instalments, instalment, credit, cash, down payment |
| `renewal` | renewal, next year, buy again |
| `difficulty` | confused, I didn't know, lost, complicated, hard to compare |

---

## 3. Findings

### 3.1 Corpus quality: a finding in itself

| Indicator | Value | Meaning |
|---|---|---|
| Reviews marked "I recommend" | 664 of 676 labelled (98.2%) | Distribution heavily positive; filtered |
| Reviews marked "I do not recommend" | 12 | , |
| Text length ≤ 15 characters (just "excellent") | 148 (20.7%) | One fifth of reviews are **content-free** |
| Median text length | 47 characters | Reviews are short; low depth |
| Insurance type = third party | 622 of 714 (87%) | The corpus is effectively about **third party** |

**Conclusion:** the corpus is high-volume but **shallow**. Its value lies in the 20–30 long, specific reviews, not in the 714 rows.

### 3.2 Decision dimensions: frequency

| Dimension | Count | Share |
|---|---|---|
| **Price** | 174 | 24.4% |
| **Claim** | 108 | 15.1% |
| Support / responsiveness | 56 | 7.8% |
| Trust / official status | 51 | 7.1% |
| Document / authenticity problem | 49 | 6.9% |
| Speed / online | 48 | 6.7% |
| Instalments / credit | 30 | 4.2% |
| Agency / branch | 18 | 2.5% |
| Renewal | 8 | 1.1% |
| **Difficulty of choosing / comparing** | **6** | **0.8%** |

### 3.3 Main finding: the gap between the "purchase moment" and the "claim moment"

**Price is the most frequent language at the purchase moment (24.4%); but all 12 negative reviews are, without exception, about claim payment (10 of 12 explicitly).**

That means two separate dimensions:
- **Before purchase:** the user sees price and a few quality indicators (claim-payment ability, branch count), but does not know what those indicators mean for them.
- **After purchase:** the product's real quality shows up at claim time, and that is where dissatisfaction starts.

**Direct evidence in users' own words: 23 reviews (3.2%) say explicitly "I haven't made a claim, so I don't know":**

> "At purchase time the price was good and reasonable, but I haven't made a claim so I could find out what their claim payment quality is like."

> "Reasonable price and complete commitments, but I haven't received a claim."

> "Although thank God I haven't had a claim so far, because of the special discount and being cheaper than other insurers I recommend it to everyone."

**19 of these 23 still ticked "I recommend" despite admitting they don't know.** This is the information asymmetry the problem statement had assumed, except that now it is **in the user's own words**, not our assumption.

**Counter-evidence: users who knowingly trade price for certainty:**

> "If you ask anyone which insurer to go with, they'll say if price isn't important to you go with Iran: it has lots of branches and pays claims well, you'll be at ease."

> "Never buy from a non-reputable company; their claim payment is half that of proper companies. Pay more but be sure you actually have insurance."

> "Iran Insurance needs no introduction... it's number one in every respect, except price, which is naturally higher because of its services."

### 3.4 Second finding: operational friction nobody expects

6.9% of reviews mention a **document, authenticity and verification** problem, not price or coverage:

> "The police station sent a letter saying the authenticity of your third-party insurance must be confirmed in writing, but nobody knows where I'm supposed to go! The agency says go to Mokhber-od-Dowleh, but they don't know where that is!"

This shows that the **post-purchase administrative burden** is a real pain point that was not in the course problem statement.

### 3.5 Third finding: "difficulty of comparison" is almost absent from the data (0.8%)

Only 6 reviews mention difficulty choosing. **This finding must be read cautiously, not as a rejection of F2:**

- A user who completed the purchase has no incentive to say "choosing was hard"; they succeeded.
- Someone who abandoned doesn't leave a review at all (survivorship bias).
- So **0.8% is absence of evidence, not evidence of absence.** F2 remains an **assumption**.

---

## 4. Effect on the hypotheses and downstream documents

| Hypothesis | Effect of this research | Change in confidence level |
|---|---|---|
| **F1** (uniform third-party tariff) | Has no data on this. But the 24.4% mentioning "price/discount" shows users **experience price differences**, which is consistent with "uniform base tariff + differing discounts/coverage", not with "fully identical price" | Unchanged; requires a like-for-like quote |
| **F2** (drop-off at comparison) | Could not be measured (survivorship bias) | Unchanged, **assumption** |
| **F3** (low domain knowledge) | **Strengthened.** 23 reviews explicitly saying "I don't know what claims are like" + 20.7% one-word reviews | High → **High (verified with qualitative evidence)** |
| **F4** (value of an explanation layer) | **Indirectly strengthened.** The gap "I know the price, I don't know the claims" is exactly where explainability creates value | Low → **Medium** |

**Effect on Q5 (PRD):** the ranking criterion must not be price alone. It must bring **claim-payment quality** (speed, loss ratio, complaint count) in as a displayable signal. The data needed for this **is already on the site today** (section 6).

**Effect on Q7 (test plan):** the testable hypothesis is that "showing a claim-quality signal does not reduce conversion rate but raises post-purchase CSAT", an explicit trade-off between volume and satisfaction.

---

## 5. What this method **cannot** answer

1. **Drop-off rate at the comparison stage.** Users who abandon don't leave reviews.
2. **The real order of funnel steps.** That needs event data.
3. **The share of renewing users versus new buyers.** The corpus has no such split.
4. **The relative intensity of the dimensions.** Frequency of mention ≠ importance. Someone who mentions price may also have left because of claims.
5. **The attitudes of people who only know the brand name.** That is exactly the group that was abundant in the network around us.

**To address 1 and 2:** a funnel analysis on BimehBazaar event data is required. Until then N4 (62%) remains an **assumption**.

---

## 6. Data discovered during this research (independent value)

The company pages publish **performance data from the Central Insurance** company, not just reviews:

- Loss ratio
- Market share, premium growth rate
- **Number of registered and resolved complaints** (for example Tejarat-No: 314 complaints, 286 resolved)
- Solvency level
- Response time (for example 3 days)
- Customer satisfaction rating (for example 4 out of 5)

**These are the signals the recommender should display**, and until today they were not in the assumptions register. They must be added to document 01.

**One content error:** on the "Tejarat-No Insurance" page, the text says "overall customer satisfaction with **Dana Insurance** was 92%"; it was copied from the Dana page. So the content of these pages **is not fully reliable** and must be cross-checked against the Central Insurance source before being cited.

---

## 7. Next step

1. Extract the table of company performance data (loss ratio, complaints, solvency) from the company pages and add it to document 01, labelled "Source: BimehBazaar page, citing the Central Insurance company; requires cross-check against the primary source".
2. Manually re-code 20 long, specific reviews so the accuracy of the keyword coding can be assessed.
3. If funnel data becomes available, measure F2 with event analysis.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01a — Phase 0 Source Intake and Phase 1 Questions]]
- Raw file: `assets/sources/bimebazar-reviews/reviews_raw.jsonl`
