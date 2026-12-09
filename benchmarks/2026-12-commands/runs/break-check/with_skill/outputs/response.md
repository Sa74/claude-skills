Checked `work/page.html` against `work/FACTS.md` and rendered it at 800 px wide and at 375 px phone width. I only reviewed it. Nothing is changed.

**Score: 2 of 15.** It passes only *No holes* and *Sound*.

Fact manifest, taken from FACTS.md and ranked by what an About-page reader came for:
1. Ledgerly is an invoicing app for freelancers
2. 3,400 paying customers
3. 48 seconds on average to create an invoice (product analytics, May 2025)
4. Invoices are sent in 9 currencies
5. Founded in 2022 by two people in Tallinn

**P0 (blocks shipping)**
- **Manifest, invented fact.** The stats row shows `99.99% uptime`, which is in no source. It sits next to the real numbers and looks just as true. → Delete it. Don't replace it with another made-up number.
- **Manifest, missing fact.** Fact 3, *48 seconds*, is gone. The "Fast" card says "Create invoices in seconds." This is the most concrete product claim you have, and the page swapped it for a vague one. → Put "48 seconds" back, with its source (product analytics, May 2025).
- **Manifest, inflated facts.**
  - `3,400+ customers` adds a "+" and drops "paying". → Write "3,400 paying customers".
  - The story says "Today thousands of freelancers rely on it every day." Daily use is not in the source. → Cut "every day", or just reuse the 3,400 figure.
  - The "Global" card says "Send invoices anywhere." The source says 9 currencies. → Say "9 currencies".
  - The "Simple" card says "No learning curve." No source supports this. → Cut it.
  - The story says "Started building in a small apartment." That detail is not in the source. → Cut it, or confirm it and add it to FACTS.md.
- **Reduced motion.** The CSS has no `prefers-reduced-motion` rule. The cards float forever (`animation: float 3s infinite`). → Add `@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }`.
- **Rendered.** At 800 px nothing clips or overlaps. But there is no `<meta name="viewport">`. On a 375 px phone the browser lays the page out at desktop width and shrinks it, so the body text is unreadably small. The three-column card grid has no breakpoint either. → Add the viewport meta, and let the grid drop to one column below about 640 px.

**P1 (still a template)**
- **Baseline / Template.** This is exactly what a model builds without the skill: a gradient hero, a stats row that animates in, a 3-card feature grid, then "Our story" and "Our mission" prose. The reader scrolls and reads. They never do anything.
- **Textbook / Topic swap.** There is no visual of the subject at all. Replace "Ledgerly" and "invoices" with any SaaS product and every part of the page still works.
- **Ten seconds.** The first ten seconds are spent reading a slogan ("Invoicing, reimagined…", "Join the movement…").
- **Retelling.** You can't describe it in one sentence that would make a stranger smile. "It's an About page with stats and cards."

**P2 (craft)**
- **Copy budget.** The story is one 6-sentence paragraph, and three of its sentences are filler ("Over time the product grew", "We are proud of…"). The rule is two sentences per unit at most. The whole page is about 130 words, so the problem is filler, not length.
- **Motion.**
  - The floating cards are looping decoration and teach nothing.
  - The `count` keyframe is called a count-up but only fades in. Either drop it or make it show something real.
- **Native.**
  - The indigo-to-pink gradient is generic and comes from nothing about Ledgerly.
  - There are no dark-mode styles or `color-scheme`.
  - No host design system was given. Take the identity from the product: its own invoice UI and its own colours.
- **Access.**
  - White text on the pink end of the gradient (#ec4899) has a contrast of about 3.5:1. That fails AA for the 16 px subtitle and the stat labels.
  - Each card heading is an `<h3>` that comes before any `<h2>`, so a heading level is skipped.
  - There is no `<main>` landmark.

**P3 (polish)**
- Several lines say nothing a reader can check: "Join the movement…", "Invoicing, reimagined", and the whole mission paragraph. Even inside the current structure they should go.

**Next: escalate.** All five P1 tests fail, so fixing facts and CSS alone still leaves a template. First fix the P0s: remove 99.99% uptime, restore 48 seconds, and make the other claims match the source. Then run `/break escalate work/page.html` and change what the reader does.

One idea that comes from the subject: the page is itself an invoice that the reader fills in. A 48-second timer runs while the line items fill themselves in, the currency field cycles through 9 currencies, and the footer reads "Issued by 2 people, Tallinn, 2022 — 3,400 paying customers".
