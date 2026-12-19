---
tags: [bozhan, pm-project, phase-0, bimehbazaar, source-intake]
status: working
created: 2026-12-08
---

# Phase 0: BimehBazaar Intake and the Bridge to Phase 1

**Project:** Design of a personalized insurance recommendation service (Recommender System)
**Source:** BimehBazaar homepage snapshot on 2026-12-08; the original MHTML file and extracted text are in `assets/sources/2026-12-08-bimebazar-homepage.*`
**Limitation:** this source is only the homepage. We do not have the comparison page, the price quote, the purchase funnel, or internal company documentation.

## 1. What does Phase 0 add to the dataset?

### Verified observations from the snapshot

- On its homepage BimehBazaar describes itself as "the online marketplace for comparing and buying the best insurance".
- The menu shows third-party, body, third-party motor, supplementary, life, travel, fire and elevator insurance, plus several liability/accident lines.
- 28 insurance company names are visible. There is also a "view other insurance companies" link, so the total cannot be read off this snapshot.
- On third-party and body there is a "credit, no down payment" message, but it is not clear which companies and policies it covers or what the credit terms are.
- The page promises same-day issuance for orders placed by 9 PM.
- "Policy renewal", "installment payment" and "order tracking" each have their own entry point on the page.
- The page also talks about partnering and earning income through partners, and mentions instant commission payout.
- The car selector offers a few common models and a "show all cars" option.

### Working interpretations, not proven fact

- Renewal, credit and the partner network need to be examined in research and in domain design. The homepage does not establish that any of them is a high priority for the user.
- Commission on its own does not prove a conflict of interest. It is a risk that has to be looked at in ranking design and recommendation governance.
- The slogan "best insurance" is a positioning claim. It is not evidence that the prices or offers are actually the best.

### What does this intake not answer?

- Is the base third-party tariff identical across companies? **F1 remains open.**
- At which step do users drop off? **F2 remains a hypothesis.**
- What coverages/exclusions/deductibles does the current comparison display?
- Is price, coverage, credit, issuance speed or trust the most important selection factor?
- How exactly do the credit and commission models work?

## 2. Bridge to Phase 1: problem statement and initial JTBD

### Problem statement (hypothesis version for validation)

A user buying or renewing insurance has several offers from different insurers in front of them. Weighing price, coverage, exclusions, payment terms and claims terms side by side is not easy. If the comparison criteria are not clear, they lean on price or brand, depend on support or an agent to decide, or put the purchase off. We still have no direct evidence of at which stage and with what intensity this happens at BimehBazaar; so the recommender and "drop-off at comparison" are for now a solution and a hypothesis, not a proven problem.

**People/parts probably affected:** the buyer/renewer takes the most direct hit. After that come support and sales operations, who answer the selection and follow-up questions, product and design, engineering/data, and insurers and the partner network. The intensity of impact for each has not yet been measured.

### Initial JTBD analysis

> When I have to buy or renew insurance and the offers differ in coverage, cost and terms, I want to understand the important differences according to my situation and priorities, so that I can confidently choose a suitable option, rather than just taking the cheapest one or getting stuck in comparison.

**Potential dimensions for research, not firm assumptions:**
- Functional: understanding the differences between offers, finding a suitable option, completing the purchase/renewal.
- Emotional: being confident that no important point was missed and that I will not be surprised later.
- Social: being able to explain my choice to family/colleagues.
- Context: policy near expiry, new car, prior claim, limited budget, installment purchase.

### Provisional Phase 1 decision

For now we limit the problem to "helping make an informed choice among insurance offers, with an explanation of the differences relevant to the user's need". Not "building an AI algorithm", and not "finding the cheapest insurance". The product has to clarify comparison and explainability first. Whether third-party, body or supplementary is the sole MVP domain can wait.

## 3. What must be answered for Phase 0 and Phase 1 to be defensible?

### Completing Phase 0: required data/evidence

1. A screenshot of the comparison page, including price, coverages, deductible/exclusions and display order.
2. A quote for one fixed case from 3 insurers to test F1; recording identical inputs, coverages, final amount and time/date.
3. The actual purchase path from entry to result, payment and issuance; plus the renewal path if it is available.
4. A reliable source for pricing/tariff rules and credit terms; the main site alone is not enough.
5. If we have no internal data, present interviews/exploratory research as the source of what we know, and keep the funnel sizes explicitly labeled "assumption".

### Answers needed in Phase 1: Q1

1. **Target user:** new buyer, renewer, or both? Which insurance type, and why?
2. **Event/context:** what starts the purchase, with what time and information constraints?
3. **Main pain and consequence:** confusion, distrust, unsuitable choice, support contact or drop-off; which of these have we actually observed?
4. **User success criterion:** what does "suitable choice" mean; coverage, total price, installments, insurer credibility, issuance speed, or a combination?
5. **Evidence and confidence:** did each statement come from the project brief, the snapshot, an external source, an interview, or internal data? What is still an assumption?
6. **Main organizational stakeholder:** which team/metric is most affected, and is it aligned with customer benefit?
7. **Job (JTBD) and current alternative:** how does the user get the job done today, with filters, a support call, an agent, family, or by leaving the site?
8. **Solution boundary and risk:** does the service merely recommend/explain, or does it rank? What disclosures and impartiality controls are needed?

## 4. Suggested next step

My suggestion is to gather evidence on the current flow and run the F1 test first, then hold 5–8 exploratory conversations with buyers/renewers from at least two context groups. After that, rewrite the problem statement, stakeholder map and JTBD with real evidence. The 5–8 figure is a qualitative suggestion for exploration, not a statistical estimate.

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- Raw source: `assets/sources/2026-12-08-bimebazar-homepage.mhtml`
- Searchable text: `assets/sources/2026-12-08-bimebazar-homepage.txt`
