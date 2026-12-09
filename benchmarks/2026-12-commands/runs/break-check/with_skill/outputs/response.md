Score: 4 of 15 (passes: No holes, Sound, Access, Native). Report only, nothing was changed. I ran `audit.py` against work/FACTS.md and rendered the first screen with `shot.py` (work/page.first.png).

The page is the default one: a gradient hero with count-up stats, a row of three feature cards, then two paragraphs under headings. The audit reported 5 errors, and each one matches a finding below.

P0 (ship-blocking)
- Manifest, invented number: "99.99% uptime" is not in FACTS.md. It reads as a fact and puts the real ones in doubt. Delete it.
- Manifest, missing load-bearing fact: the 48-second average invoice time (product analytics, May 2025) is absent. The "Fast" card says "Create invoices in seconds" instead. Put the real figure back, with its source and date.
- Manifest, unsupported claims: "They started building in a small apartment", "tired of chasing payments", "thousands of freelancers rely on it every day" and "the movement that is changing how independent work gets paid" are not in the facts. Cut them, or frame them as fiction.
- Reduced motion: the count-up and the infinite card float animate with no `prefers-reduced-motion` rule. Freeze both under that media query. The rule is missing from the CSS, not just from the intent.
- Copy budget: the "Our story" paragraph is 6 sentences, and the limit is 2 per unit. The audit failed it too. Break it into labelled facts: 2022, Tallinn, two founders.

P1 (still a template)
- Template: the loop is a hero with stats, three cards and two prose sections, which is the false-escape pattern the skill names. The audit flags the stats row and the feature cards as card grids. Giving them new labels will not fix it. They need a new form.
- Baseline: the first screen shows a dark-to-pink gradient, a big sans headline and count-up stats, which is what a capable model builds without the skill. The visitor does nothing.
- Ten seconds: the visitor starts reading, and nothing offers a click or a choice.
- Textbook: the main visual is a gradient with numbers. It could appear unchanged in a deck and shows nothing about invoicing.
- Topic swap: replace "Ledgerly" and "invoicing" and the structure survives intact. It is a template in a costume.
- Retelling: the best one-sentence description is "an About page with a gradient hero and three cards", which would not make a stranger smile.
- Rendered, first-screen test: it fails. The crux is missing. For an invoicing app that is the moment of value, an invoice being made and sent, and it is not on the page. The pink-purple gradient is not drawn from the subject. The headline and stats are small compared with the empty hero space.

P2 (craft)
- Motion: the looping card float teaches nothing and is not physical. The count-up on 3,400+, 9 and 99.99% is decoration. Both are noise.
- Native: no host design system was supplied, so I cannot judge it. The page has no dark-mode handling, and the card shadow and white background assume a light theme.

P3 (polish)
- "Join the movement" and "reimagined" are filler claims. "Invoicing, reimagined" is generic enough to fit any product.
- Facts that are correct (3,400, 9 currencies, 2022, Tallinn, two founders) are scattered across the hero and the paragraph, and the "+" in "3,400+" is not in the source. The source says 3,400 paying customers, so either drop the "+" or accept that rounding up is a claim.

Next: escalate. Every P1 shows the page is still the template, so decorating it will not help. First fix the P0s: remove 99.99% and the invented story details, restore the 48 seconds with its source, add the reduced-motion rule and split the paragraph. Then rebuild at the consumption-model rung. One option is for the visitor to create and send an invoice on the page, with 48 seconds as the real wait, 9 currencies as a currency switch, and 3,400 customers and the Tallinn founders each as a single labelled object.
