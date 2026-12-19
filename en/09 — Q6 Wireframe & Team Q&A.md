# Q6: Wireframe and Team Questions

## Decision and scope

The chosen path is an optional guide for comparing third-party motor insurance. The user can return to the full list of offers. The current BimehBazaar third-party page, as seen in the Azar screenshot, already shows special offers, a suggested sort, installment terms on some cards, filters and claim information. The image does not show what logic produced those suggestions. This project's hypothesis is that asking about the user's priority and explaining how the answer relates to the offer can make the decision easier; that value has not yet been tested with users.

## Proposed flow

1. On the results page, an optional guide button sits beside the existing list; the user keeps access to every option without using it.
2. The guide says what it will ask and what it does with the answers. Going back and answering "I don't know" are both available.
3. The user picks a priority, for example price or confidence in how a claim is handled.
4. The recommendation appears with its reason, its data limitations, and a path to the details. The full list, editing answers, and reaching support all remain where they were.
5. If there is not enough information or no qualifying offer, the screen shows an explanatory message and a way back to the comparison instead of claiming a fit.

## State of the clickable prototype

`prototype.html` is a demonstration of the flow, not the real product. Some insurer names are real, but prices, installments, coverage ceilings and rules are illustrative.

The guide asks four questions, and each one changes something specific:

| Question | Effect |
|---|---|
| Priority | Sets the weight of the four ranking criteria |
| Payment | If "installments, 6+" is chosen, insurers offering fewer than 6 installments are removed from the list |
| Budget | If the monthly installment exceeds the budget, the offer carries a warning label |
| Coverage ceiling | If a higher ceiling is requested, an insurer offering only the minimum scores lower on fit |

Four other questions (car use, parking, province, claim history) were removed. We have no defensible per-insurer data for them, and in the previous version they had no effect on ranking.

The prototype proves neither suitability nor the correctness of a recommendation, since prices and ceilings are illustrative. Entry from the real page, the no-result state, and the support path are not yet complete in the prototype.

## Design and technical questions

| Question | Proposed answer or open decision |
|---|---|
| Is using the guide mandatory? | No; the full list stays available at all times. |
| Is BimehBazaar's existing suggestion the same as this guide? | Unknown; its logic and criteria need review with the team. |
| Where do the data and prices come from? | In the real product, from a valid offers service; source, freshness and access need technical agreement. |
| What happens with incomplete data or an expired price? | Show the data status and the reason; a stale offer must not be presented as a valid quote. The final decision rests with product and insurance teams. |
| How is the conflict of interest controlled? | Ranking rules and data are documented and independently reviewed. Showing a special offer alone proves neither bias nor neutrality. |
| Does ranking mean a definitive insurance recommendation? | No; an explanation of the limits, the policy details and a route to advice are required. |

## Launch readiness

Before release, the accuracy of the insurance content and the data has to be verified, and design and accessibility reviewed. Then come usability testing, the event tests, and a comparison of the control version against the existing experience. Someone has to own monitoring and the stop threshold, and the release starts small with a rollback path. Baseline figures and final thresholds must be set against real data before the experiment.
