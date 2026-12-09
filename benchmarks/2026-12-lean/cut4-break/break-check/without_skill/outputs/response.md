# Review: work/page.html vs work/FACTS.md

Verdict: accurate on most numbers but with one fabricated claim and several unsupported ones. It is not very engaging: the structure is a standard template and most of the copy is generic.

## Accuracy

Checked against FACTS.md:

| Claim on page | Verdict |
|---|---|
| "3,400+ customers" | Supported. FACTS says 3,400 paying customers. "+" is a small stretch, and "customers" drops "paying". |
| "9 currencies" | Supported. |
| "Founded 2022 in Tallinn by two people" | Supported. |
| "99.99% uptime" | **Not in FACTS. Remove it or source it.** It is a hero-level stat with no backing, and it is the most serious problem. |
| "Create invoices in seconds" | Loosely supported by the 48-second average (May 2025). "Seconds" is true but vague; the real number is stronger. |
| "No learning curve" | Unsupported. It is an absolute claim with no evidence in FACTS. |
| "Thousands of freelancers rely on it every day" | Overstated. FACTS gives 3,400 paying customers, with nothing on daily use. "Every day" is unsupported. |
| "Join the movement that is changing how independent work gets paid" | Unsupported puffery. |
| "They started building in a small apartment" | Not in FACTS. Invented detail. |
| "Tired of chasing payments" | Not in FACTS. Invented motive. |
| "Send invoices anywhere" | Overreach. FACTS only supports 9 currencies. |

Fix: delete the uptime figure, "no learning curve", "small apartment" and "every day". Either source the other unsupported claims or cut them.

## Engagement

- **Hero:** "Invoicing, reimagined" and "join the movement" are cliches with no specific claim. The stats row is the strongest part, but 99.99% is the one number that is not backed.
- **Cards:** "Fast / Global / Simple" with one-line generic captions is the standard SaaS template, and nothing here is specific to Ledgerly. The best fact you have is "48 seconds on average to create an invoice". Use it as the Fast card or as a hero stat in place of the uptime number.
- **Our story:** vague filler such as "over time the product grew" and "we are proud of what we have built". It has no detail beyond the year, the city and the number of founders. The tired-of-chasing-payments line is the only hook, and it is invented, so it cannot be used unless it is confirmed.
- **Mission:** a generic belief statement with no concrete behaviour behind it.
- **Motion:** the cards float forever (`animation: float ... infinite`), which is distracting and decorative. The count-up animation is only a fade-in, not a count. Neither adds meaning. There is no `prefers-reduced-motion` handling.
- Layout issue: the 3-column grid has no responsive breakpoint, so it will cramp on mobile. There is also no CTA anywhere on the page.

## Recommendations

1. Remove the unsupported claims listed above.
2. Lead with true specifics: 48-second average invoice, 9 currencies, 3,400 paying customers, two founders in Tallinn.
3. Rewrite the story with real facts only. If you want the apartment or the payment-chasing motive, confirm them and add them to FACTS.md first.
4. Replace the generic cards with ones tied to a fact, and add a call to action.
5. Remove the infinite float animation, or respect reduced motion, and add a mobile breakpoint.

## Questions for you

- Is there an uptime source for 99.99%? If so, what is the measurement period?
- Can I confirm the founding story details (the apartment, the payment-chasing motive)?
- Is "3,400+" correct, or should it read exactly 3,400 paying customers?
