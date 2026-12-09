I reviewed work/page.html against work/FACTS.md. The page is unchanged.

**Claims that contradict or go beyond the facts**

1. **"99.99% uptime" has no source.** FACTS.md says nothing about uptime. It is the only invented number in the stat row, and it is a specific, checkable promise. Remove it or get a real figure from monitoring.
2. **"3,400+ customers" is slightly off.** The fact is 3,400 paying customers. "+" implies more than 3,400, and "customers" drops "paying". Use "3,400 paying customers", or confirm the number has grown.
3. **"Create invoices in seconds" is vague against what you have.** The measured figure is an average of 48 seconds (May 2025 analytics). "Seconds" is defensible but soft. "About 48 seconds on average" is accurate, though "in seconds" may read oddly next to it.
4. **"Today thousands of freelancers rely on it every day" is not supported.** The facts give 3,400 paying customers. They say nothing about daily use, and "thousands" is the loose version of 3,400 (it can be defended, but only just). "Every day" is unsupported. Drop it or use the real number.
5. **"Send invoices anywhere" overclaims.** The fact is 9 currencies, which is not "anywhere". Say "in 9 currencies".
6. **"Two people" and "a small apartment" are not all supported.** "Founded in 2022 in Tallinn by two people" matches. "They started building in a small apartment" is not in the facts. It is invented colour and should be removed or verified.
7. **"Join the movement that is changing how independent work gets paid" is unsupported.** Nothing in the facts backs a "movement" or a claim of changing an industry. This is marketing filler.
8. **"No learning curve" is unsupported.** No fact backs it. It is an absolute claim.

**Correct as written:** 9 currencies, founded 2022, Tallinn, two founders, invoicing app for freelancers.

**Other problems (not fact errors)**

- **Weak copy.** The "Our story" paragraph is generic: "tired of chasing payments", "believed freelancers deserved better", "over time the product grew", "proud and excited". It would fit any startup. The one concrete fact available, 48 seconds per invoice, is not used. The mission section is similar filler.
- **Hero headline** "reimagined" is a stock phrase and says nothing specific.
- **Motion.** The cards float forever (`animation: ... infinite`). That is distracting and there is no `prefers-reduced-motion` handling. The stat numbers animate as a fade-and-slide (named "count" but it doesn't count). They run once on load, whether or not they are on screen.
- **Contrast.** White text on the indigo-to-pink gradient may fail WCAG AA at the pink end. I did not measure it.
- **Layout.** `.cards` is a fixed 3-column grid with no breakpoint, so it will be cramped on mobile. There is no viewport meta tag, so mobile browsers will render it at desktop width. The `.cards` grid has no max-width, unlike `section`.
- **Semantics.** There is no `<main>` landmark and no nav or footer. The cards use `h3` directly after the `h1` with no `h2`, which skips a heading level.

**Suggested fix order:** remove the uptime stat, fix the customer and currency wording, cut the invented apartment detail and "movement" line, then rewrite the story using real facts.
