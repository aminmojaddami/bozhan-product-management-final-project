---
tags: [bozhan, pm-project, q3, competitive-analysis, benchmark]
status: draft
created: 2026-12-14
---

# 06: Competitive Analysis and Benchmarking

**Course question:** Analyse competitors and benchmark comparable domestic and international examples in the field of buying insurance online.

**Evidence rule for this document:** every claim carries a label. `[direct observation]` means I have seen the site myself and read its copy. `[secondary research]` means it comes from general knowledge and **has not been verified in this project**. I have drawn that line on purpose: an international benchmark I have not seen myself should not be weighted the same as domestic evidence.

---

## 1. The competitive map: who actually does the job of "choosing the right insurance"?

Three groups of players exist in this market, and none of them does exactly what this project proposes:

| Group | Example | What it does | What it doesn't do |
|---|---|---|---|
| **Online aggregator** | BimehBazaar, Azki | A complete list + platform sorting and "special offer" badges | Does not explain the recommendation logic; leaves the choice to the user |
| **Direct insurer** | Iran Insurance, Pasargad, Dana | Sells its own product | Cannot compare across companies |
| **In-person agent** | Local agencies | Human advice, but for one company only | Not neutral; the agent represents one insurer |

**Structural gap:** aggregators have access but do not choose. Agents choose but have no access. **Nobody has both.** That is precisely where this project's product sits.

---

## 2. Domestic benchmark

### 2.1 BimehBazaar (case study) `[direct observation]`

| Item | Status |
|---|---|
| Categories | Third-party, body, third-party motor, supplementary, life, travel, fire, elevator, medical, building manager, employer, personal accident |
| Number of insurers | 28 names on the homepage + an "other companies" link |
| Pricing | Regulated, uniform base rate (F1); platform discount in bands from 0% to 12.7% |
| Payment | Up to 11 instalments, no down payment, no cheques |
| Issuance | Same day, until 21:00 |
| Separate entry points | Renewal, instalment payment, order tracking |
| Quality data | Loss ratio, complaints, solvency, response time, satisfaction (sourced from the Central Insurance of Iran) |
| **Selection tool** | Has a "special offer" badge and a suggested sort; does not explain the logic and does not ask the user's priority |

### 2.2 Azki `[direct observation]`

| Item | Status |
|---|---|
| Categories | Third-party, body, motor, home, supplementary, life, **mobile**, **dental implants** |
| Expansion beyond insurance | **Azki Club** (customer club), goods and services, gold and silver, car services |
| Differentiated offer | "Your car insurance penalty is now zero" for third-party renewals |
| Payment | Instalment purchase on several products |
| Issuance | Same day, until 21:00 (the same promise as BimehBazaar) |
| Renewal reminder | Listed as an explicit advantage |
| **Selection tool** | **None.** The phrase "impartial advice" appears only in the corporate insurance section |

### 2.3 Three meaningful differences

| Axis | BimehBazaar | Azki | Implication for us |
|---|---|---|---|
| **Growth model** | Depth within insurance | **Ecosystem** (goods, gold, cars) | Azki retains the user; BimehBazaar only captures the moment of purchase |
| **Price lever** | Tiered platform discount | **Zeroing the late-payment penalty** | Both manipulate price, not choice |
| **Decision tool** | Platform suggestion, unexplained | None | **An empty product space** |

### 2.4 Domestic conclusion

**Neither main player ties the choice to the user's need.** BimehBazaar has a "special offer" badge and a suggested sort, but its logic is not visible from outside and it never asks the user what they prioritise. Azki has no such tool. Both compete on "what exists" and "how much it costs".

Which means this project's product has **no substitute**, but it does have a **functional substitute**: today the user performs the act of choosing by calling support, asking family, or abandoning the purchase.

**Caveat:** the absence of a tool on the homepage is not proof of its absence in the product. There may be something inside the purchase flow or the app that cannot be seen from outside. This is a **methodological limitation** and should be stated plainly.

---

## 3. International benchmark `[secondary research]`

**This section has not been verified.** The figures and details come from general knowledge, not direct observation. They are useful for design decisions, not as evidence.

| Player | Market | Model | Transferable lesson |
|---|---|---|---|
| **PolicyBazaar** | India | Large aggregator, publicly listed company | Scale comes from content and SEO, not from a selection tool |
| **Check24** | Germany | Multi-industry comparison portal | Comparison on its own has been commoditised; differentiation lies in after-sales service |
| **The Zebra** | USA | Car insurance comparison | Heavy educational content as the entry funnel |
| **Lemonade** | USA | Direct insurer built on AI | **Explainability at the moment of decision** (chatbot) builds trust, not a complex algorithm |
| **EverQuote** | USA | Lead generation | Users anchor on price if they see no other criterion |

### The main lesson from the international benchmark

The global pattern has two halves:

1. **Aggregators** have focused on **price comparison** and drifted towards content and SEO. A fit-based selection tool is a scarce commodity even in mature markets.
2. **Direct insurers** (Lemonade) have invested in **explainability**, but only for their own product. They cannot say "another company is better for you".

**Conclusion:** the combination of "aggregation + explainability + neutrality" is a global gap, not merely an Iranian one. That is a big claim and should be put cautiously: perhaps the reason is that it is economically hard, not that nobody has thought of it.

---

## 4. Capability matrix

| Capability | BimehBazaar | Azki | PolicyBazaar | Lemonade | **This project** |
|---|:---:|:---:|:---:|:---:|:---:|
| Price comparison across companies | Yes | Yes | Yes | No | Yes |
| Complete online purchase | Yes | Yes | Yes | Yes | Yes |
| Instalment purchase | Yes | Yes | Yes | No | Yes (display) |
| Loss-quality data in the decision | No | No | No | — | Yes |
| Need-based recommendation | No | No | No | Partial | Yes |
| Explanation of why a recommendation was made | No | No | No | Yes | Yes |
| Neutral with respect to commission | No | No | No | — | Yes (testable) |
| Support after purchase | No | Partial | No | Yes | Yes |

**Reading the matrix:** the "this project" column is the only column that holds all three of loss quality, need-based recommendation and neutrality at once.

---

## 5. Positioning map

Two axes that genuinely move the user's decision:

```
                    Strong selection tool
                          ▲
                          │
        Lemonade ●        │        ● This project
      (own product only)  │      (all insurers)
                          │
   ───────────────────────┼───────────────────────►
   One insurer            │              All insurers
                          │
        Branch agent ●    │   ● BimehBazaar   ● Azki
                          │
                          ▼
                    Price list only
```

**Interpretation:** the top-right quadrant is empty. Lemonade sits top-left (a good tool, but only one product). BimehBazaar and Azki sit bottom-right (all products); BimehBazaar has a platform suggestion but does not explain its logic, so it is not yet a selection tool. Agents sit bottom-left.

---

## 6. SWOT for BimehBazaar against this opportunity

| | |
|---|---|
| **Strengths** | Central Insurance performance data is already on the site; 714 user reviews exist; a network of 28+ insurers; a recognised brand |
| **Weaknesses** | The "best price" positioning is in tension with the reality of uniform tariffs; tiered discounts put neutrality in question |
| **Opportunities** | No domestic competitor ties the choice to the user's priority; loss-quality data exists but the link between it and the choice is missing |
| **Threats** | Azki retains users through a broader ecosystem; if Azki builds this first, the advantage is lost; internal resistance from the partner sales network (V14) |

---

## 7. Lessons that feed directly into the design

| Lesson | From where | Where it is applied |
|---|---|---|
| Price on its own has been commoditised | Check24, EverQuote | The recommendation must carry a second criterion |
| Explainability builds trust, not complexity | Lemonade | The "Why this?" panel (S3) |
| Content is the entry funnel | PolicyBazaar, The Zebra | A research and resources page, not just the product |
| An ecosystem retains the user | Azki | Document support (S7) as a return hook |
| A price lever does not improve choice | BimehBazaar, Azki | Discount is removed from the fit score (D-05) |

---

## 8. What this analysis cannot tell us

1. We do not have the **actual market share** of either domestic player.
2. We do not have the **conversion rate** of either, so we cannot say which flow works better.
3. **What sits behind the login** is invisible; Azki or BimehBazaar may have a tool inside their app.
4. **The international benchmark has not been verified** and should not be used as definitive evidence.

**Implication:** this analysis is valid for "discovering the empty space", not for "sizing the opportunity". The size of the opportunity still comes from N2 and N3, which are themselves assumptions.

---

## Links

- [[00 — Master Index]]
- [[01 — Assumptions & Data Register]]
- [[01b — F1 Tariff Verification]]
- [[05 — Q2 User Research Plan]]
- [[07 — Q4 Solutions & Prioritization]]
