---
tags: [bozhan, pm-project, q1, stakeholder-map]
status: draft
created: 2026-12-12
---

# 03: Stakeholder Map: Q1b

**Project:** Personalised insurance recommendation service at BimehBazaar
**Purpose of this document:** To establish who benefits from this change, who loses, who can stop it, and how each of them should be spoken to.
**Document owner:** M.A Mojaddami (role: Product Manager, course project)

> **Fundamental limitation of this document:** We are not BimehBazaar employees and we have no access to the organisational structure, OKR targets or company contracts. This map is therefore a **reconstruction** based on three things: public evidence (V1–V15), the usual structure of an insurance aggregator platform, and the economics of commission. Every statement about "inside the company" is marked **[assumption]**. This document is an organisational hypothesis, not a report of fact.

---

## 1. Overview

| Item | Value |
|---|---|
| Type of change | Adding a decision layer on top of the current comparison list |
| Phase-one scope | Third-party, body, supplementary health (document 01, section 5) |
| Primary source of change | Product and design team **[assumption]** |
| Biggest organisational risk | Conflict between commission and unbiased recommendation |

---

## 2. Influence / interest map

```
                          High interest
                             |
     Keep Satisfied          |        Manage Closely
     (medium interest)       |        (high interest)
                             |
   Insurers ─────────────────┼────────────── Customer (buyer/renewer)
   Central Insurance (regulator)          Product & design team
                             |              Engineering & data team
                             |              Partner sales network
                             |
 Low influence ──────────────┼──────────────────── High influence
                             |
     Monitor                 |        Keep Informed
                             |
   Media / insurance magazine        Support & sales operations
   Competitors (Azki, BimehDotCom)   Marketing & SEO
                             |        Finance & commission accounting
                          Low interest
```

---

## 3. Placement in the four quadrants

**Manage Closely (high influence, high interest):**
- The end customer, the new buyer and the third-party/body renewer
- Product and design team (owner of the comparison experience)
- Engineering and data team (owner of the quote API and ranking)

**Keep Satisfied (high influence, medium interest):**
- Insurance companies (suppliers of the product; they can change rates or API cooperation)
- Central Insurance as regulator (high legal influence, low direct interest until there is a complaint)

**Keep Informed (low to medium influence, high interest):**
- Support and sales operations (the first to feel the effect of the change)
- Marketing and SEO (the "best price" promise is part of the brand identity)
- Finance / commission accounting (platform revenue comes from commission)

**Monitor (low influence, low interest):**
- Competitors (Azki, BimehDotCom), observed from the outside
- The insurance magazine and specialist media

---

## 4. Profile table

| Stakeholder | Role | Influence | Interest | Alignment | Key need |
|---|---|---|---|---|---|
| Customer (P1/P2) | Buyer and renewer | Low (individually) / high (collectively) | High | Enthusiastic | A confident choice without reading 15 pages of terms |
| Product and design team | Experience owner | High | High | Supporter | A clear success criterion and a lighter decision load |
| Engineering and data team | API and ranking owner | High | High | Cautious | A defined scope, acceptable latency, data that actually exists |
| Insurance companies | Supplier | High | Medium | Neutral to resistant | Fair visibility; concern about algorithmic ranking |
| Partner sales network (V14) | Sales channel | Medium | High | **Resistant** | Preserving commission and the broker role |
| Support and operations | Execution | Low | High | Neutral | Fewer repeat calls, not a new workload |
| Marketing and SEO | Brand message | Medium | Medium | Cautious | Preserving the "best price" promise |
| Finance | Commission | Medium | Medium | Cautious | Commission revenue must not decline |
| Central Insurance | Regulator | High | Low | Neutral | No misleading advertising, transparency |
| Bozhan course team / evaluator | Assessor | High (over the grade) | High | Supporter | Depth, coherence, a defensible decision |

---

## 5. Detailed analysis of the four key stakeholders

### 5-1. Customer (buyer and renewer)

**Influence:** low individually, high collectively; if the experience is bad, the churn and reputational damage are collective too.
**Alignment:** enthusiastic. The only stakeholder who benefits directly from transparency.

**Needs:**
- To understand what the difference between coverages means for them, not a list of terms.
- To be sure they have not missed anything (this is the same Job as persona P2).
- To know why an option was recommended, not just that it is cheaper.

**Concerns:**
- "Is this recommendation for me, or for the platform's higher commission?" That question is the biggest trust risk.
- Too many recommendations = sales pressure; too few = uselessness.

**Motivation:** peace of mind at claim time, not saving a few hundred thousand toman.

**Communication:** through user research (Q2) and usability testing (Q6). Not a meeting, not email.

---

### 5-2. Engineering and data team

**Influence:** high. Any design that is incompatible with the available data will not be built.
**Alignment:** cautious. They agree with the idea, they oppose an ambiguous scope.

**Needs:**
- To know where the inputs come from: plate number and national ID (Sanhab quote) or manual entry of specifications.
- To know whether the output is a "score" or a "sorted list". The architectural difference between the two is large.
- To have a defensible time estimate (E5: rule-based engine 2–4 sprints, ML model 3–6 months).

**Concerns:**
- An ML promise without enough behavioural data (the cold start problem).
- Latency at quote time; the target under 150ms is an engineering estimate, not a commitment.
- Maintaining a ranking engine that nobody owns the rules for.

**Motivation:** building something that works and can be explained later.

**Communication:** weekly engineering meeting during the build phase, the PRD (Q5) as the reference document.

---

### 5-3. Partner sales network (V14): the resistant stakeholder

**Influence:** medium. It is a revenue and sales channel, not a product decision-maker.
**Alignment:** **resistant**, and this is the most important finding of this document.

**Why it is resistant:** V14 shows that the platform has a network of partners/agents who receive "instant commission payment". A recommendation layer that steers the user toward the "most suitable" option can shift partner sales away from a product with higher commission toward one with lower commission. This is a livelihood threat, not opposition to technology.

**Needs:**
- Assurance that ranking does not systematically destroy partner commission.
- Access to the "why this recommendation" explanation so they can explain it to their own customer.

**Concerns:**
- Too much transparency = erosion of the broker role. If the user can decide for themselves, why call the partner?

**Strategy:** we do not remove the network and we do not surrender to it. Proposed model: ranking based on need fit, with **commission disclosure** and the option for the user to apply a secondary sort. The partner must be able to see the same recommendation and explain it. If ranking is based on commission, the issue turns from "potential conflict of interest" into "proven conflict of interest", and after that the product has no credibility left.

**Communication:** a briefing session before launch + a one-page document on "how the ranking rule works".

---

### 5-4. Central Insurance (regulator)

**Influence:** high (legal), direct interest: low until there is a complaint.
**Alignment:** neutral.

**Needs:**
- No misleading advertising claim about "best" or "cheapest" without substantiation.
- The notified tariff must remain untouched (F1: the system cannot produce a personalised price).

**Concerns:**
- A recommendation that is in practice a sale of an unsuitable policy.
- Hidden ranking based on commission.

**Motivation:** market order and fewer complaints.

**Communication:** indirect. Through the platform's legal/compliance unit **[assumption]**, not direct contact from the product team.

---

## 6. Key relationships

### Dependencies

| From | To | Type of dependency |
|---|---|---|
| Product team | Engineering and data team | Feasibility and scheduling |
| Product team | Insurance companies | Access to the quote API and coverage terms |
| Support | Product team | The "why this recommendation" explanation for answering customers |
| Finance | Partner sales network | Commission flow |
| Marketing | Product team | Consistency of the "best price" message with the reality of ranking |

### Alliances
- **Customer + product team + design team:** all interested in reducing the decision load.
- **Finance + partner sales network:** both interested in preserving the current commission structure.

### Potential conflicts

| Parties | Subject of conflict | Risk |
|---|---|---|
| Customer ↔ partner sales network | Transparency versus preserving the broker role | **High** |
| Product team ↔ finance | Need fit versus commission maximisation | **High** |
| Marketing ↔ product team | The "best price" promise versus the "identical tariff" reality (F1) | Medium |
| Engineering ↔ product team | ML scope versus buildable scope | Medium |
| Insurance companies ↔ peers | Algorithmic ranking versus display quota | Medium |

---

## 7. Communication plan

| Stakeholder | Frequency | Channel | Content | Owner |
|---|---|---|---|---|
| Product and design team | Weekly | Meeting | Document progress, open decisions | PM |
| Engineering and data team | Fortnightly | Engineering meeting | Scope, API dependencies, E5 estimate | PM + Tech Lead |
| Support and operations | Before launch + monthly | Training session | Ranking rule, prepared answers | PM |
| Partner sales network | Before launch | Briefing session | Ranking rule and commission disclosure | PM + sales manager |
| Marketing | Monthly | Summary email | Revising the "best price" message to "most suitable" | PM |
| Finance | Monthly | Report | Effect of ranking on the commission mix | PM + finance |
| Central Insurance | Indirect | Through legal | Compliance of explainability | Legal |

---

## 8. Risks and their mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| Ranking based on (hidden) commission | Loss of customer trust and regulatory risk | A written, reviewable ranking rule; commission disclosure; decision log for every recommendation |
| Resistance from the sales network | Slower launch or sabotage in the channel | Early involvement; showing that a transparent recommendation produces repeat sales, not one-off sales |
| Absence of behavioural data | An unfounded ML promise | Rule-based phase one (E5); ML only after data collection |
| Brand message conflict | "Best price" inconsistent with "identical tariff" | Gradual revision of the message; F1 must be confirmed first |
| No access to funnel data | The problem remains unproven | Interviews (Q2) as an alternative source, with an explicit label |

---

## 9. Decision of this document

**Decision:** the stakeholder at the centre of the design is the **partner sales network**, not the customer. The customer is always enthusiastic; the party that can quietly kill the project is the sales channel and finance.

**Trade-off:** if we soften the ranking to satisfy the sales channel, the product becomes an ineffective filter. If it is fully transparent, the sales channel may resist. Our choice: **transparency with disclosure**, because without it the product has no value proposition at all, and it is the only decision consistent with the project thesis.

---

## 10. Next actions

- [ ] In Q2, at least one interview with someone who works in insurance sales (partner/agent) to test the resistance assumption
- [ ] In Q5 (PRD), define the ranking rule in writing and in a reviewable form
- [ ] In Q7, add the "commission mix" metric as a guardrail metric
- [ ] Confirm or reject F1 before any decision about the brand message

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[02 — Q1a Problem Statement]]
- [[04 — Q1c JTBD Canvas]]
