# Diagnosis of work/page.html (nothing built or edited)

## What kind of page it is
An "About Ledgerly" company page: hero, three-stat strip, three feature cards, then "Our story" and "Our mission" prose. It is a brand/credibility page for freelancers evaluating an invoicing app. It is a generic SaaS template, and almost none of it carries a specific claim.

## What should be removed
**Unsupported claims**
- **"99.99% uptime"** is not in FACTS.md. It is an invented number and should go unless someone supplies a source.
- **"Thousands of freelancers rely on it every day"** (story). FACTS.md says 3,400 paying customers. "Thousands" is vague, and "every day" is unsupported. "Join the movement that is changing how independent work gets paid" is also an unbacked grand claim.
- **"Started building in a small apartment"** is not in FACTS.md. It is invented color.
- **"Create invoices in seconds" (Fast card)** is vague. The sourced fact is 48 seconds on average (May 2025), so the card should use the number or drop the claim.
- **"No learning curve" (Simple card)** is unsupported.
- **"Invoicing, reimagined"** and "Join the movement" are filler with no information.

**Filler and weak content**
- The three cards ("Fast / Global / Simple") are generic one-liners. They duplicate the stats strip, which already says 9 currencies, and the hero.
- Story filler: "tired of chasing payments", "believed that freelancers deserved better tools", "over time the product grew", "proud of what we have built and excited about what comes next". None of it can be checked and none of it tells the reader anything.
- The Mission paragraph restates the hero and the story ("getting paid should be the easiest part", "keep listening to our customers"). It is a platitude and can be cut or merged.

**Motion and decoration**
- The infinite `float` animation on the cards is purely decorative, repeats forever, and distracts. There is no `prefers-reduced-motion` handling.
- The count-in animation on the stats is a gimmick, and it doesn't count anything. It is only a fade.
- The purple-to-pink gradient hero and the 96px padding are template styling and add nothing.

## Facts from FACTS.md that must be kept
All five should survive the redesign, stated exactly:
1. **Product:** Ledgerly, an invoicing app for freelancers.
2. **3,400 paying customers.** The page currently says "3,400+", which adds a plus sign the fact does not support. Use the exact figure, "paying", not just "customers".
3. **Invoices sent in 9 currencies.**
4. **Founded 2022 by two people in Tallinn.** This is already in the story. Keep it and attach the founders' name or place only if a source supplies them.
5. **48 seconds average time to create an invoice** (product analytics, May 2025). The page does not use it at all. It is the strongest concrete claim available and should replace "Create invoices in seconds". Keep the source and date with it.

## Summary
- Keep: five facts, each exact and sourced.
- Cut: the 99.99% uptime figure, "thousands... every day", the apartment, "no learning curve", the vague cards, the mission and story filler, and both looping animations.
- Fix: "3,400+" to "3,400 paying customers", and "in seconds" to "48 seconds on average".

## Open questions for whoever redesigns
1. Is there a real source for 99.99% uptime? If not, it stays out.
2. Is the apartment detail true and wanted? It is not in FACTS.md.
3. Is a short page built only from the five facts acceptable? Right now the facts support only a short page, and padding it back out will reintroduce the same filler.
