**Short verdict:** accurate on most numbers but with one fabricated claim and several unsupported ones. Engagement is weak: it is a generic template page.

## Accuracy (against FACTS.md)

Matches the facts:
- "3,400+" customers. FACTS says 3,400 paying customers. "+" is a small stretch, and the page does not say "paying".
- "9 currencies". Correct.
- "Founded in 2022 in Tallinn by two people". Correct.

Not supported or wrong:
1. **"99.99% uptime"** appears in the hero stats. It is not in FACTS.md. It is the most serious problem: a specific, checkable reliability claim with no source. Remove it, or get a verified number and a date range.
2. **"Create invoices in seconds"** is vague. FACTS has a real figure: 48 seconds on average (product analytics, May 2025). The page should use that number, with its source and date. "Seconds" for 48 s is defensible but weak.
3. **"Today thousands of freelancers rely on it every day"** is unsupported. FACTS gives 3,400 paying customers, with no daily-usage data. "Every day" is invented. Say "3,400 paying customers".
4. **"They started building in a small apartment"** is not in FACTS.md. It is an invented detail. Remove it, or confirm it with the founders.
5. **"Join the movement that is changing how independent work gets paid"** is an unsupported grand claim.
6. **"No learning curve"** is an unsupported absolute claim, and "Send invoices anywhere" slightly overstates 9 currencies.
7. **"Two people who were tired of chasing payments"** is a motive that is not in FACTS. Confirm it, or cut it.

## Engagement

Weak. Reasons:
- The headline and the cards ("Fast / Global / Simple") are interchangeable with any SaaS page. Nothing here is specific to Ledgerly.
- The Story and Mission sections are generic filler ("proud of what we have built and excited about what comes next", "we believe..."). There are no names, no moment, no concrete detail.
- The page has three of the same card and a wall of text. The real specifics are never used: 48 seconds, 9 currencies, Tallinn, a two-person start.
- The count animation is named `count`, but it only fades in. It does not count up.
- Cards bob up and down forever (`float` is infinite). That is distracting and ignores `prefers-reduced-motion`.
- Layout and accessibility: the 3-column grid has no responsive breakpoint, so it will break on mobile. White text on the #ec4899 end of the gradient has marginal contrast. There is no call to action, no link to sign up or try it.
- Stats read as decoration, not as proof. Nothing says what each number means or where it comes from.

## What I would do
- Cut 99.99%, the apartment, "thousands", "every day" and "movement".
- Lead with the true, specific facts: "An invoice in 48 seconds on average", "3,400 freelancers pay for it", "sent in 9 currencies", "built in Tallinn by two founders".
- Replace the three generic cards with these facts, each with its source or date (48 s: product analytics, May 2025).
- Rewrite Story and Mission around one concrete, confirmed detail.
- Add a CTA, a mobile breakpoint, and `prefers-reduced-motion`; drop the infinite float.

## Open questions (they change the rewrite)
1. Is there a verified uptime figure? If so, what is the source and period?
2. Can the founders confirm the apartment detail and the "tired of chasing payments" motive?
3. Is "3,400" paying customers as of today, or only as of a certain date?
