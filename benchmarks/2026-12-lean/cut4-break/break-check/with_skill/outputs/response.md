Check of work/page.html against work/FACTS.md. Nothing was edited.

Score: 4 of 15

Evidence: `audit.py --facts work/FACTS.md` returned 5 errors. I also rendered the first screen with `shot.py` (work/page.first.png) and looked at it. No clipping or collisions.

Fact manifest (from FACTS.md): Ledgerly, invoicing for freelancers; 3,400 paying customers; 9 currencies; founded 2022 by two people in Tallinn; 48 seconds average to create an invoice (product analytics, May 2025).

P0 (ship-blocking)
- Manifest, invented number: "99.99% uptime" is not in the facts. It is shown as a headline stat in the hero. Delete it, or get a sourced figure.
- Manifest, invented specifics: "They started building in a small apartment" and "tired of chasing payments" are not in the facts. Neither are "the movement that is changing how independent work gets paid" or "thousands of freelancers rely on it every day". Cut them or ask the owner for the real story.
- Manifest, missing fact: the 48-second average (May 2025, product analytics) is absent. The "Fast" card says only "in seconds". It is the strongest proof the page could show.
- Manifest, drifted fact: "3,400+" drops "paying" and adds a "+" the source doesn't have. Say "3,400 paying customers".
- Reduced motion: the stat entrance animation and the card `float` animation (infinite loop) have no `prefers-reduced-motion` rule.

P1 (still a template)
- Template: the page is a dark gradient hero with count-up stats, then a 3-card grid, then two prose sections. It is the default baseline page. The audit flags two card-grid errors: the 3 stats and the 3 cards (Fast / Global / Simple).
- Baseline: the reader does nothing the baseline page doesn't offer.
- Textbook, topic swap, ten seconds: all fail. Swapping in any other product leaves the structure intact, and the first ten seconds are spent reading a headline.
- Retelling: there is no sentence that would make a stranger smile. The page is only a description of the product.
- Rendered, first-screen test: fails. The crux is missing. There is no invoice and no moment of value on the page. A gradient, a headline and numbers is the generic page.

P2 (craft)
- Copy budget: the "Our story" paragraph has 6 sentences (audit: break-long-unit). The limit is 2. Most of it is filler ("We are proud of what we have built...").
- Motion: the infinite float on the cards demonstrates nothing, so it is decoration. The count-up is only a fade-in and does not count anything.
- Card copy ("Fast", "Global", "Simple") is generic. "Global" should say 9 currencies.

P3 (polish)
- "Our mission" is vague filler and repeats the hero's idea.
- The founding facts (2022, two people, Tallinn) are buried in a paragraph. They are real facts and should sit on an object, not in prose.

Passes: No holes, Sound (none), Access (semantic headings, no images needing alt), Native (no host design system given).

Next: escalate. There are P1s, and the P0s need fixing first. Remove 99.99% and the invented story details, restore the 48 s fact, and add a reduced-motion rule. Then rebuild at the consumption-model rung. One idea: let the visitor create an invoice and watch a real 48-second timer. Put the 3,400 / 9 currencies / Tallinn 2022 facts on objects in that world, not in a stat row or card grid.
