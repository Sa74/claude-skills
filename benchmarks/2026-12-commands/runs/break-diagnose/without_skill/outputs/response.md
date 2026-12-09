## Diagnosis: work/page.html

I didn't build or edit anything.

**What kind of page it is:** It's an About page (the title is "About Ledgerly" and it has "Our story" and "Our mission" sections) dressed up as a SaaS landing page. It has a gradient hero, a three-number stat strip, three feature cards and two prose sections. A visitor on an About page wants to know who makes the product, why, and whether to trust them. This page answers with marketing copy and generic feature claims. Nearly every part is a stock template slot with some Ledgerly words filled in.

### Remove

**Claims with no source (these are risks, not just style problems)**
- **"99.99% uptime".** FACTS.md doesn't contain it. It's the most prominent number on the page and nothing supports it. Remove it unless someone can produce the figure and its source.
- **"3,400+".** The fact is 3,400. The "+" inflates it.
- **"Today thousands of freelancers rely on it every day".** "Every day" is unsupported. "Thousands" is a vaguer version of a number we already have.

**Template filler that carries no information**
- **Hero copy.** "Invoicing, reimagined for freelancers." and "Join the movement that is changing how independent work gets paid." are generic and could describe any product.
- **The three cards.** "Fast / Create invoices in seconds", "Global / Send invoices anywhere" and "Simple / No learning curve" are vague versions of real facts ("seconds" stands in for 48 s, "anywhere" for 9 currencies), plus "No learning curve", which nothing supports.
- **Filler sentences in "Our story".** "They believed that freelancers deserved better tools", "They started building in a small apartment" (not in the facts), "Over time the product grew", and "We are proud of what we have built and excited about what comes next." The only real content is: 2022, Tallinn, two people, tired of chasing payments.
- **The whole "Our mission" section.** It's a belief statement with no facts. Its one idea ("getting paid should be the easiest part") could go into the story in a single line, or be cut.

**Decoration that works against the content**
- **`@keyframes count`.** It's named like a count-up but only fades and slides the number in. It's motion with no purpose.
- **`@keyframes float`.** The cards bob forever. That's distracting, and there's no `prefers-reduced-motion` guard.
- **The indigo-to-pink gradient hero and the 3-column card grid with shadows.** This is the default SaaS look. The grid also has no responsive breakpoint, so it stays three columns on a phone.

### Facts from work/FACTS.md that must be kept

| Fact | On the current page? | Note |
|---|---|---|
| Ledgerly is an invoicing app for freelancers | Only implied | State it plainly. |
| 3,400 **paying** customers | Shown as "3,400+ customers" | Remove the "+" and put back "paying". "Paying" is what makes the number mean something. |
| Invoices sent in 9 currencies | Yes, as "9 currencies" | Keep. "Invoices are sent in 9 currencies" is clearer than a bare "9". |
| Founded 2022 by two people in Tallinn | Yes, in the story | Keep. This is the core of an About page. |
| Average invoice creation time: 48 seconds (product analytics, May 2025) | **Missing**, weakened to "in seconds" | This is the strongest and most specific fact, and the page drops it. Keep the source and date with it. "Average" must stay. |

Only these five facts are supported. Anything else in a redesign needs a source first.

### Questions before the redesign starts
1. **Uptime:** Is there a real, measured uptime figure with a source, or should "99.99%" be dropped for good?
2. **Founders:** Can the two founders be named, or have a photo or a line each? "Two people" is the most human part of the page, and names would make it real.
3. **Purpose:** Is this page meant to build trust (an About page) or to convert (a landing page)? The answer decides whether the hero and calls to action stay at all.
