Checked work/page.html against work/FACTS.md. I read the page source only and did not render it. Nothing was changed.

Score: 2 of 13 (passes: Sound, Access)

P0 (ship-blocking)
  - Manifest, invented fact: "99.99% uptime" is in the hero stats but not in FACTS.md. It is the most trust-damaging line on the page. → Delete it, or get a sourced number first.
  - Manifest, invented detail: "They started building in a small apartment" is not in the facts. → Delete it.
  - Manifest, missing fact: the 48-second average invoice time (product analytics, May 2025) appears nowhere. The page only says "Create invoices in seconds" and "Fast". → Put "48 seconds" in, with the May 2025 source.
  - Manifest, drift: "3,400+" has a "+" the facts don't have, and it drops "paying". "Thousands of freelancers rely on it every day" is a different claim (a daily-use claim, and a bigger number). → Use "3,400 paying customers" and delete the "every day" sentence.
  - Manifest, minor: "Founded 2022 ... in Tallinn by two people" and "9 currencies" survive correctly.
  - Reduced motion: no `prefers-reduced-motion` rule anywhere. The `count` and `float` animations run for everyone. → Add a media query that sets `animation: none` on `.stat b` and `.card`.
  - Rendered: I did not look at a render, so clipping and collisions are unverified. There is also no viewport meta tag and the card grid is a fixed 3 columns, so a narrow screen will likely break. → Render at desktop and mobile widths before shipping.

P1 (still a template)
  - Template: this is the default marketing page: gradient hero, count-up stats, 3-card grid, two prose sections. All four are the "false escapes" the method names. The reader scrolls and reads.
  - Textbook: the gradient hero and the card grid could sit unchanged on any SaaS template. There is no visual that comes from invoicing.
  - Topic swap: replace "invoicing" with "meal kits" and the structure survives untouched. The slogans ("reimagined", "join the movement", "Fast / Global / Simple") fit any product.
  - Ten seconds: the first ten seconds is reading a headline and watching numbers fade in.
  - Retelling: nothing here makes a stranger smile ("a landing page with a gradient").

P2 (craft)
  - Copy budget: "Our story" is 6 sentences, and several are filler ("We are proud...", "Over time the product grew."). The limit is 2 sentences per unit. → Cut to the founding fact and the proof.
  - Motion: the `float` animation loops forever on the cards and teaches nothing, so it is decoration. The count-up is a fade-in, not a count, and carries no fact.
  - Native: white text on the #ec4899 end of the gradient has low contrast (about 3.5:1). Colors are hardcoded and there is no dark-mode handling. No design system was supplied, so I could not check against one.

P3 (polish)
  - The `count` keyframe name does not match what it does.
  - "Our mission" says nothing a competitor couldn't say.

Next: fix the P0s first (remove the uptime and apartment inventions, restore the 48-second fact, correct the customer wording, add the reduced-motion rule, render it). Then run `/break escalate` on the page, since every P1 test fails. The rebuild should make the 48 seconds something the reader can do or feel, for example a live 48-second timer against a blank invoice.
