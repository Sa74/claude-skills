Score: 2 of 13 (passes: Sound, Access). Static read of the HTML and CSS only; I did not render it, so the Rendered test counts as a fail.

Fact manifest (from work/FACTS.md): Ledgerly, invoicing app for freelancers; 3,400 paying customers; 9 currencies; founded 2022 by two people in Tallinn; 48 seconds average invoice time (product analytics, May 2025).

P0 (ship-blocking)
  - Manifest, invented fact: "99.99% uptime" is not in FACTS.md. It is a headline stat in the hero. → Delete it, or get a sourced figure added to the facts.
  - Manifest, invented fact: "started building in a small apartment" is not in the facts. → Delete it.
  - Manifest, omission: the 48 seconds figure (May 2025, product analytics) is missing. The "Fast" card says "in seconds" instead, so the one hard speed proof is lost. → Put "48 seconds" with its source and date where "Fast" is.
  - Manifest, drift: the page says "3,400+ customers" where the fact is "3,400 paying customers". "+" overstates and "paying" is dropped. "Thousands of freelancers rely on it every day" is vaguer and adds a claim about daily use. → Say "3,400 paying customers" and drop the "every day" line.
  - Reduced motion: no `prefers-reduced-motion` rule exists. The `count` animation and the infinite `float` loop on the cards both always run. → Add `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; } }`.
  - Rendered: not looked at. → Render before shipping.

P1 (still a template)
  - Template: this is a hero with count-up stats, a 3-card grid and two prose sections, which are the false escapes the skill names. The reader scrolls and reads, and nothing else.
  - Textbook: the card grid and stats row could sit unchanged on any SaaS homepage.
  - Topic swap: replace "invoicing" with any other product and nothing in the structure breaks. Cards "Fast / Global / Simple" are generic.
  - Ten seconds: the first ten seconds are reading a slogan ("reimagined", "join the movement"), with nothing to do.
  - Retelling: no one-sentence description would make a stranger smile. It is "an About page with stats and cards".

P2 (craft)
  - Copy budget: "Our story" is a 6-sentence paragraph (limit 2). Most of it is filler ("proud of what we have built and excited about what comes next", "Over time the product grew"). "Our mission" is 2 sentences, which is at the limit.
  - Motion: the `float` loop on the cards teaches nothing and is not physical. The `count` fade-in only fades in; it does not count anything up.
  - Native: no tokens or fonts from a design system are used, only hard-coded hex colours and a pink gradient with white text (weak contrast on the pink end). No dark-mode handling. I have no host design system to check against, so this is a fail.

P3 (polish)
  - No `<main>` landmark; the cards are plain divs; the `.stat b` count-up uses `<b>` for non-bold meaning (the 3,400 / 9 / 99.99% figures should be real text, and the "+" should go).

Next: fix the P0s first (remove "99.99% uptime" and "small apartment", restore 48 seconds with source, correct the 3,400 wording, add reduced-motion, render it). Then run `/break escalate work/page.html`, since there are five P1s. The structure needs a different consumption model, not more styling. For example, make the 48-second claim something the reader can feel: a 48-second timer next to a blank invoice they fill in. That uses only the real figure.
