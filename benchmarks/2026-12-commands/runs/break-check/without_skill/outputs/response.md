I reviewed `work/page.html` against `work/FACTS.md` and didn't change either file. The page gets the founding facts right: 2022, Tallinn, two founders. It also gets 9 currencies right. Everything else is overstated, made up, or vague. The page ignores the one specific fact you have, and it looks like a stock template.

## 1. Claims that disagree with the facts or aren't in them (fix these first)

| Where | Page says | Facts say | Problem |
|---|---|---|---|
| Hero stat | "3,400+ customers" | 3,400 paying customers | The "+" makes the number bigger than the facts support, and dropping "paying" loses the strongest part. Use "3,400 paying customers". |
| Hero stat | "99.99% uptime" | Nothing | Made up. An uptime figure is something people can hold you to, so a number with no source is a real risk. Remove it unless you have monitoring data behind it. |
| Card "Fast" | "Create invoices in seconds." | 48 seconds on average (product analytics, May 2025) | Vague where you have an exact number. Use "48 seconds on average" and keep the source and date nearby. |
| Card "Global" | "Send invoices anywhere." | Invoices are sent in 9 currencies | Goes too far. Supporting 9 currencies doesn't mean "anywhere". Say "in 9 currencies". |
| Card "Simple" | "No learning curve." | Nothing | Nothing backs this up. The 48-second figure already makes the point honestly. |
| Story | "tired of chasing payments", "started building in a small apartment" | Nothing | Made-up backstory. Remove it, or get the real story from the founders. |
| Story | "Today thousands of freelancers rely on it every day." | 3,400 paying customers | "Every day" has no data behind it, and "thousands" is vaguer than the real number. |
| Hero subline | "Join the movement that is changing how independent work gets paid." | Nothing | Hype that nothing supports. |

## 2. Copy

- The 48-second figure is the most specific and believable fact you have, and the page never uses it. It belongs in the hero.
- The headline "Invoicing, reimagined for freelancers." is generic and could sit on any competitor's site.
- "Our story" says almost nothing: "Over time the product grew", "We are proud of what we have built and excited about what comes next". Once the made-up parts and the filler are gone, only "founded in 2022 in Tallinn by two people" is left.
- "Our mission" is a generic belief statement with no facts in it. It repeats what the hero already implies.

## 3. Design and accessibility

- **Contrast fails.** White text on the gradient is about 4.5:1 at the indigo end (#6366f1) and about 3.5:1 at the pink end (#ec4899). The tagline at normal size needs 4.5:1 for WCAG AA, so it fails across most of the gradient. The 48px stat numbers pass.
- **Motion never stops.** Every card bobs forever (`float 3s infinite`), and nothing respects `prefers-reduced-motion`. It distracts readers and is an accessibility problem. Also, the `count` animation is a fade and slide, not a count-up, so the name is wrong.
- **Broken on phones.** There is no `<meta name="viewport">`. The card grid is fixed at 3 columns and the stats row has no `flex-wrap`, so on a narrow screen it either shrinks down at desktop width or overflows.
- **Template layout.** Gradient hero, row of three stats, three floating feature cards, then "Our story" and "Our mission": this is the default layout for this kind of page. Combined with the generic copy, it doesn't look like it was made for this product.
- **Semantics.** The heading levels jump from `h1` straight to `h3` in the cards. There is no `<main>` landmark. The stat numbers use `<b>` with their labels run together, so a screen reader reads "3,400+customers". There is no meta description.

## 4. What I'd keep

The founding line (2022, Tallinn, two people) and "9 currencies" are accurate. Build the page from the five facts, and drop or source everything else.

## Questions before a rewrite

1. Do you have a measured uptime figure, with a period and a source? If not, I'll remove the stat.
2. Is there a real founding story (who the founders are, why they started), or should the story section only state the facts?
3. Do you want "paying" in the customer stat? I'd keep it, but it's your call.
