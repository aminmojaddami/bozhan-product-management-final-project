---
tags: [bozhan, pm-project, q1, jtbd]
status: provisional-hypothesis
created: 2026-12-12
---

# 04: Jobs to be Done Canvas (JTBD Canvas): Q1c

## 1. Job Overview

**Job title:** "Choosing insurance that brings no regret"
**Date:** 2026-12-12
**Author:** M.A Mojaddami
**Research basis:** **No customer interview has been conducted.**

> **Methodological warning: this canvas is a "provisional hypothesis", not a validated canvas.**
> The JTBD rule says insights must be tied to customer research. We have none of that research yet, so this document is a **structured hypothesis for planning research**. The available evidence falls into three categories, and every claim carries a label:
> - **[observation]**, something seen on the live BimehBazaar or competitor pages (V1–V15)
> - **[analog]**, data from another country (V16–V19)
> - **[assumption]**, our inference, without direct evidence
>
> **What this canvas is not:** a description of the real behaviour of the Iranian user. Until Q2 (interviews), this document cannot be cited as a "proven customer need".

---

## 2. Job Performer

**Who:** someone whose policy is nearing expiry and who has to choose among several offers. Two main faces:

- Persona 1 (the uninformed buyer): owns a personal car, buys insurance once a year, and goes by "the cheapest" because it is the only criterion they understand. **[assumption]**
- Persona 2 (the anxious comparer): research-minded, opens several tabs, and looks for reassurance rather than the cheapest. **[assumption]**

**Key characteristics:**
- The decision is annual, not daily, so the opportunity to learn from experience is close to zero. Every year is like the first time.
- The decision is mandatory (third-party is legally required), not optional. There is also a late-payment penalty. **[observation, Pride page, section on factors affecting price]**
- Low specialist knowledge about deductible, liability cap and exclusions. **[assumption, F3]**

**What it is not defined by:**
- Age and gender. The JTBD persona is not about age; it is about situation.
- Income level. Low-income and high-income users can both do the same job, with a different success criterion.
- Car type. A Pride and a Tiggo both call for the same job.

---

## 3. The Circumstance

**When does this job come up?**
- 30 days before the policy expires (the renewal window). **[assumption, window length]**
- Buying a new or used car.
- After a claim, when the user realises their coverage was not sufficient.
- When the premium jumps because of losing the no-claims discount. **[observation, discount up to 70% and its reinstatement]**

**Where?** On mobile, usually at night, in the short gap between "I remembered" and "I have to get this done". **[assumption]**

**Frequency:** once a year for third-party/body. For P3 (a small business with several cars), several times a year.

**Urgency:** high and **artificial**; it is a legal deadline, not user interest. This distinction matters: the user is motivated to finish the job, but not motivated to do it well.

---

## 4. Job Statement

> **When** my policy is about to expire and I see several offers with different coverage, liability caps and payment terms,
> **I want to** understand which one suits my situation, not just which one is cheaper,
> **so that** I can finish the decision without fear of making the wrong choice and not think about it again until next year.

---

## 5. Functional Job

**Practical task:** getting from "I need to buy insurance" to "a policy issued, with coverage I understand".

**Definition of "done":**
- The policy is issued and available (digital or physical).
- The user can say what their financial liability cap is and why they chose it.
- The user knows what to do in the event of a claim.
- There is no subsequent financial surprise (hidden instalment, fee, penalty).

**Job steps:**

1. Recognising the need (the expiry is near / I have a new car).
2. Gathering offers, requesting a quote with plate number and national ID or by manual entry of specifications. **[observation, two paths on the Pride page]**
3. Comparing price, liability cap, payment terms, insurer credibility.
4. Choosing and deciding.
5. Completing documents, uploading the car registration card, driving licence, previous policy. **[observation]**
6. Paying (in cash or in instalments).
7. Receiving the policy and confirming it is correct.

**Functional pains:**
- The landing-page table shows only price, not differences in coverage. On the Peugeot 206 third-party page, six companies appear in the table and the columns are only "company price" and "BimehBazaar price". **[observation]** Coverages are described in generic text identical for everyone, not as a comparison row.
  Scope of this observation: the gap belongs to the landing-page table. On the results page after the vehicle is entered, the Azar screenshot shows cards carrying price, claim-payment ability, branch count and in some cases installment terms. So the whole experience cannot be described as price-only.
- The liability cap is a real choice that nobody explains. Minimum 70 million, maximum 1,400 million toman. **[observation]** Nowhere is there an example of what the difference between these two means for an ordinary user.
- Specialist terms without translation: deductible, financial liability, bodily liability, diya (blood money), no-claims discount.
- The document upload step is an operational stopping point: camera, lighting, file size. **[assumption; that it causes drop-off has not been measured]**
- The number of options is large, and the default sort does not help with fit. **[assumption]**

---

## 6. Emotional Job

**How do they want to feel?**

| Desired feeling | Why it matters |
|---|---|
| Peace of mind | Buying insurance is for "the day something doesn't happen"; if they are worried after buying, the job is not done |
| Confidence that they have not missed anything | The main fear is "finding out later that I wasn't covered" |
| Control | The sense that they decided themselves, rather than a seller deciding for them |

**What do they not want to feel?**

| Undesired feeling | What creates it today |
|---|---|
| Regret | Choosing the cheapest, then discovering an exclusion at claim time |
| Being deceived | The sense that the platform pushed forward an option that was better for itself |
| Embarrassment | Not understanding the terms in front of family or colleagues |
| Paralysis | A large table with no guidance on how to choose |

The decision load sits on the user's shoulders, even though they do not have the expertise, and nobody tells them so.

---

## 7. Social Job

**How do they want to be seen?**

| Desired perception | By whom |
|---|---|
| "They are a responsible person, they renew their insurance on time" | Family, spouse |
| "They do their research before deciding" | Colleagues |
| "They make documented decisions for their business" | Accountant, business partner (P3) |

**What perception do they not want?**

| Undesired perception | By whom |
|---|---|
| "They decide carelessly" | Family |
| "They threw the money away" | Spouse, partner |

**Social context:** the decision is often shared; a spouse or father takes part in the choice. That means the product has to be **explainable to someone else**, not only to the user. This bears directly on the design of the output.

---

## 8. Competing Solutions

| Type | Solution | Strength | Weakness |
|---|---|---|---|
| Direct competitor | Azki | Well-known brand, 3–11 month instalments without a cheque (V3), three adjacent lines of business (V2) | The same comparison problem; focus on credit and loans |
| Direct competitor | BimehDotCom | "More than 20 companies" (V6) | Weaker brand, less well-known experience |
| Direct competitor | The insurer's own site | Price without an intermediary, direct contact | Only one option; comparison impossible |
| Indirect alternative | Local agent / an acquaintance | Personal trust, verbal explanation, claims follow-up | Obvious conflict of interest; only their own company's product |
| Indirect alternative | The platform's phone support | A human answer, no need to understand the terms | Queueing, dependence on the operator's knowledge |
| Non-consumption | Not renewing / postponing | No effort required | Daily late penalty, driving without cover, legal risk |
| Manual | Excel, screenshots, notes on paper | Full control, comparison on your own terms | Time-consuming, error-prone, no updates |

**Why do they switch away from the current solution?** When the expiry is near and the penalty has started; or when they have realised after a claim that their coverage was insufficient. **[assumption]**

**Why do they stay despite the problem?** The decision comes once a year, so the pain is forgotten. A familiar agent feels trustworthy, and switching paths has its own cost.

---

## 9. Hiring Criteria

**Table Stakes:**
- Legal validity of the policy (actual issuance, under Central Insurance supervision, V4 for Azki).
- Acceptable price.
- Speed of issuance (same-day promise, V11).
- The insurer's ability to pay claims (company credibility).

**Decision Drivers:**
- Fit explanation, meaning an answer to "why this option for me?". None of the competitors explicitly offers this. **[assumption]**
- Comparing coverage, not just price (liability cap, deductible, exclusions in one row).
- The option of instalment payment without a down payment (V10).
- The ability to explain the decision to someone else (spouse/partner).

**Nice to have:**
- Automatic reminder before expiry.
- Access to the digital policy and claims follow-up.
- Comparison with the user's own previous policy ("what has changed compared to last year").

---

## 10. Insights and product implications

**Insight 1: this job is done once a year, so the user never becomes a "professional".**
- Implication: the product must not assume the user learns. Every year it must guide from zero. Gradual education is useless; explanation at the moment of need is what is required.

**Insight 2: the user's success criterion is not "the cheapest", it is "no regret", but they only understand price.**
- Implication: the gap between the real criterion and the understandable criterion is exactly where the product creates value. The output must reduce regret (reassurance), not merely lower the number.
- Analog evidence: in the Spanish portfolio, Lapse correlated weakly with price (+0.066) and more strongly with claim history, meaning the user's relationship with insurance is not purely price-based. **[analog, V17]**

**Insight 3: the decision is often shared; the product must be "explainable to someone else".**
- Implication: the output must have a shareable summary (screenshot/link) that the user can show to a spouse or partner. This is a standalone capability, not a UI detail.

---

## 11. Supporting Quotes

**We have no research quotes.** What is available is comments published on the platform itself, which is marketing content, not research:

> "I got third-party, body and also engineers' liability insurance from Saman Insurance and I'm satisfied, honestly both with their tariffs and with claim payment", a user comment on the Pride third-party page, BimehBazaar **[observation, content displayed by the platform, unverified]**

This sentence only shows that the platform displays this kind of content; it proves nothing about the user's real need. **Until Q2 there will be no valid quote in this section.**

---

## 12. Next research questions

- [ ] When the user says "most suitable", what exactly are they weighing? (coverage, total price, instalments, company credibility, speed of issuance)
- [ ] Does the user understand the difference between a 70 million and a 1,400 million toman liability cap? If not, what explanation would make it clear?
- [ ] In practice, how many offers does the user actually open, and how many minutes do they stay on the comparison page?
- [ ] Who takes part in the decision (spouse, father, colleague), and what should the product show them?
- [ ] Has the user ever felt regret after buying? What created it?
- [ ] Is anyone willing to give something for a "fit explanation": time, attention, or even money?

---

## 13. Decision of this document

**Decision:** the user's core job is not "buying insurance". It is **"closing the decision file with confidence"**, and the purchase is only the last step.

**Trade-off:** if we design the product around "faster purchase", we become an optimised checkout and compete with Azki on speed, a competition in which we have no advantage. If we design around "confidence in fit", the product becomes slower and more talkative, but we compete in a space that nobody has occupied. Our choice is the second, because it is the only choice consistent with the project thesis and with the regulatory constraint (notified tariff, F1).

**Condition of validity for this decision:** if the Q2 research shows that users really only want the cheapest and ignore the explanation, this decision must be revisited.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[02 — Q1a Problem Statement]]
- [[03 — Q1b Stakeholder Map]]
