**Short answer:** not engaging, and not fully accurate. One claim is invented, two are unsupported or stretched, and the rest is generic.

## Accuracy (against FACTS.md)

Confirmed:
- "3,400+ customers": FACTS says 3,400 paying customers. "+" is a small rounding-up; use "3,400" or "3,400 paying". It's also unclear whether "customers" should say "paying".
- "9 currencies": matches ("invoices are sent in 9 currencies").
- "Founded in 2022 in Tallinn by two people": matches.

Not supported or wrong:
1. **"99.99% uptime"** is not in FACTS.md. It's a fabricated stat sitting in the hero as one of three headline numbers. Remove it, or get a source (and a measurement period) first.
2. **"Create invoices in seconds"**: the only data point is a 48-second average (product analytics, May 2025). That's defensible but vague. "48 seconds on average" is stronger, true, and should be dated or sourced.
3. **"Thousands of freelancers rely on it every day"**: FACTS gives 3,400 paying customers, with no daily-usage figure. "Every day" is unsupported, and "thousands" is loose. Say "3,400 paying customers".
4. **"They started building in a small apartment"** and **"tired of chasing payments"**: neither is in FACTS.md. These are invented backstory. Verify with the founders or cut.
5. **"Join the movement that is changing how independent work gets paid"**: grandiose claim with no basis in the facts.
6. **"No learning curve"**: unsupported absolute.
7. **"Send invoices anywhere"**: FACTS supports 9 currencies, not "anywhere". Say "in 9 currencies".
8. "Reimagined" in the H1 is a claim the page never backs up.

## Engagement

- **Generic copy.** "Fast / Global / Simple", "We are proud of what we have built and excited about what comes next", "we believe that..." could describe any invoicing app. Nothing here is specific to Ledgerly.
- **The real material is buried or unused.** The concrete facts (48 seconds, 9 currencies, two founders in Tallinn, 3,400 customers) are what make this interesting. The story section is a vague paragraph with no detail, no names, no moment of truth.
- **Hero is cliche.** "Reimagined" and "join the movement" are filler. A line built on the 48-second number would be far stronger.
- **Structure is a template.** Hero, three cards, two text sections. Stats are a plain row; the story and mission are walls of prose with no visual treatment.
- **Motion is decoration.** The three cards bob up and down forever (`float`, infinite). It adds nothing, distracts from reading, and ignores `prefers-reduced-motion`. The stat "count" animation is only a fade-in despite its name, and it won't count up.
- **Mission section** repeats the story's "freelancers deserved better" idea, so the page says the same thing twice.

## Other issues

- Layout is not responsive: `grid-template-columns: repeat(3, 1fr)` and the flex stats row have no breakpoints, so they will cramp on mobile. No viewport meta tag, so mobile browsers won't scale it at all.
- White text on the indigo-to-pink gradient: contrast is likely marginal on the pink end for the small paragraph text. Check it.
- No call to action anywhere. The page never tells a visitor what to do next.

## Recommended fixes, in priority order

1. Delete "99.99% uptime" (or source it).
2. Replace the invented backstory and the "every day" / "movement" / "anywhere" claims with facts from FACTS.md.
3. Lead with the 48-second figure ("average time to create an invoice, May 2025") as the hero stat, in place of the uptime number.
4. Rewrite the story using only verified details; if the apartment and "tired of chasing payments" are true, confirm and add them to FACTS.md.
5. Drop the infinite card animation; add a CTA, viewport meta, and a mobile breakpoint.

I did not run the page in a browser; this is a source read of the HTML against FACTS.md.
