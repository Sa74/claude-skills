Score: 2 of 13 (passes: Sound, Access. Native and Rendered are unverified, so I did not count them.)

Fact manifest (from work/FACTS.md): Ledgerly invoicing app for freelancers; 3,400 paying customers; 9 currencies; founded 2022 by two people in Tallinn; 48 seconds average to create an invoice (product analytics, May 2025).

P0 (ship-blocking)
  - Manifest, invented fact: "99.99% uptime" (hero stat) is not in FACTS.md. → Delete it, or get a sourced figure and add it to FACTS.md first.
  - Manifest, invented facts in the story: "tired of chasing payments", "started building in a small apartment", "thousands of freelancers rely on it every day". None are in FACTS.md. "Thousands... every day" also overstates 3,400 paying customers, and "every day" has no source. → Delete, or frame as clearly sourced.
  - Manifest, altered fact: "3,400+" with the label "customers". The fact is 3,400 paying customers. The "+" and the dropped "paying" both change the claim. → "3,400 paying customers".
  - Manifest, missing fact: the 48-second invoice time (May 2025 analytics) is absent. The cards say "Create invoices in seconds", which is vaguer and not a stated fact. This is the strongest proof point on the page. → Put "48 seconds" back, with its source and date.
  - Reduced motion: no `prefers-reduced-motion` rule anywhere in the CSS. `.card` runs an infinite `float` animation, and `.stat b` runs `count`. → Add `@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }`.
  - Unsupported claims to confirm with you: "No learning curve" and "Join the movement that is changing how independent work gets paid" are not in FACTS.md. They are claims, not facts, so cut or source them.

P1 (still a template)
  - Template: this is a hero with a stat row, a 3-card grid, and two headed prose sections. That is the standard "About" page, including the false escapes the skill names (hero stats, card grid). The reader scrolls and reads.
  - Textbook: the only visuals are a gradient and generic cards. They could sit on any SaaS page unchanged.
  - Topic swap: replace "Ledgerly" and "freelancers" with any other product and nothing breaks. The cards ("Fast / Global / Simple") fit any product.
  - Ten seconds: the first ten seconds are reading a headline. Nothing can be pressed, set, or tried.
  - Retelling: there is no sentence that would make a stranger smile. "Slogan, three stats, three cards, two paragraphs" is the honest summary.

P2 (craft)
  - Copy budget: "Our story" is 6 sentences. The limit is 2 per unit. The mission has 2 sentences and passes on its own, but is generic copy.
  - Motion: the `float` animation loops forever and teaches nothing. It is decoration. The `count` animation is a fade-and-rise, not a count, and also teaches nothing.
  - Native: I cannot judge this without the host design system. The page uses its own indigo-to-pink gradient and `system-ui`. There is no dark-mode handling (no `prefers-color-scheme`, white text on a fixed gradient). Please say which tokens and fonts apply.
  - Rendered: I did not render the page, so clipping and collisions are unchecked. The 3-column grid has no breakpoint, so narrow screens are a likely problem.

P3 (polish)
  - Headline "reimagined" and "movement" are filler words that say nothing about the product.
  - Access is mostly fine (`lang`, `h1`/`h2`, `header`). There are no images, so alt text does not apply. Heading levels jump from `h1` to `h3` in the cards, with no `h2`.

Next: fix the P0s first, since the invented and altered facts and the missing reduced-motion rule are what block shipping. Then run `/break escalate` on the page. Every P1 failed, and the page sits at rung 1-2 (styling and structure), so the next jump should be to a different consumption model, not more polish. Question for you before the fix: is there a real source for the uptime figure, or should it go?
