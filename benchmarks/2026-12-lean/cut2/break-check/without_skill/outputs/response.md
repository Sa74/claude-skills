**Verdict: not engaging, and partly inaccurate. Fix the accuracy items before anything else.**

## Accuracy (checked against FACTS.md)

| Claim on page | Verdict |
|---|---|
| "3,400+ customers" | Mismatch. FACTS says 3,400 paying customers, not 3,400+. Say "3,400 paying customers" (the "+" is unsupported, and "customers" drops "paying"). |
| "9 currencies" | OK. Facts say invoices are sent in 9 currencies. |
| **"99.99% uptime"** | **Unsupported.** Not in FACTS.md. Remove it or get a sourced figure. This is the most serious problem: a specific, checkable number with no source. |
| Founded 2022 in Tallinn by two people | OK. |
| "Create invoices in seconds" | Vague but consistent with the 48-second average. Better to use the real figure: "48 seconds on average (product analytics, May 2025)". |
| "Today thousands of freelancers rely on it every day" | Overstated. 3,400 is customers, not daily users. "Every day" has no support. Use the actual number. |
| "No learning curve" | Unsupported absolute claim. |
| "Send invoices anywhere" | Overstated. Facts only support 9 currencies. |
| "started building in a small apartment" | Unsupported. Not in FACTS.md. |
| "tired of chasing payments" / "believed freelancers deserved better tools" | Invented motivation and backstory. Not in FACTS.md. Keep only if the founders confirm it. |
| "Join the movement that is changing how independent work gets paid" | Unsupported grandiose claim. |
| "reimagined" | Marketing language with no backing. |

Also unused: the 48-second figure, which is the strongest verified fact you have, is nowhere on the page.

## Engagement

- **Generic copy.** "Fast / Global / Simple" cards and "Our mission" could belong to any invoicing app. Nothing here is specific to Ledgerly.
- **The story section is filler.** "Over time the product grew", "We are proud of what we have built and excited about what comes next" say nothing. The only concrete facts are the year, the city and two founders.
- **Real facts are buried or missing.** 48 seconds, 9 currencies and 3,400 paying customers are the hooks. Only two of them appear, as stat tiles.
- **Motion adds nothing.** The stats fade in once, which is fine. The cards float up and down forever (`animation: float ... infinite`), which is distracting, adds no meaning and ignores `prefers-reduced-motion`. The keyframes are named `count` but nothing counts.
- **Layout.** The three-column grid has no mobile breakpoint, so it will cramp on phones. There is no call to action, no product screenshot, no demo and no invoice example. Nothing shows the product.

## Suggested fixes

1. Remove "99.99% uptime", or replace it with a sourced stat. Use "3,400 paying customers" and "48 seconds average to create an invoice".
2. Cut the unsupported narrative (apartment, "tired of chasing payments", "thousands rely on it every day", "movement") unless you can source it.
3. Turn the cards into proof: "48 seconds to an invoice (average, May 2025)", "Invoices in 9 currencies". Show an actual invoice or flow.
4. Make the story concrete: two founders, Tallinn, 2022, and what they built first. Ask them for real details.
5. Remove the infinite float animation, add `prefers-reduced-motion`, add a mobile breakpoint, and add a call to action.

## Questions for you

- Is there a source for the uptime figure? If not, it goes.
- Can the founders confirm the apartment/"tired of chasing payments" story, or should it be cut?
- Is "3,400+" intended (for example, a count that has since grown)? If so, FACTS.md needs updating.
