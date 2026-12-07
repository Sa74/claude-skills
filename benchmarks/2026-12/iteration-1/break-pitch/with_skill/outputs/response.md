Three concepts for the Q3 support recap, one recommended. I diagnosed first, since pitching needs it.

## Diagnosis (compact)

```
Template: A scrolling phone page: a hero "41,200 tickets" count-up, a card grid of stats, a "what went wrong" box at the bottom.
Consumption loop now: scroll, read a stat card, nod, scroll.
Kill-list:
  - Hero count-up stat (the number animates, the reader does nothing)
  - Card grid of KPIs (the reader sees six equal boxes, so nothing is the headline)
  - "Challenges" section at the bottom (the miss gets quarantined; it should be a scene, not a footnote)
  - Paragraphs over 2 sentences, section headings, "Q3 vs Q2" comparison tables
False escapes to avoid: scrollytelling chapters, count-up hero stats, KPI card grid, vertical timeline of the quarter, tabbed panels
Time budget: about 90 seconds on a phone, thumb only, no hover; 120 words cap on screen text
Fact manifest (7 facts, 14 figures):
  ★ 41,200 tickets answered in Q3, up from 36,900 in Q2 — FACTS.md
  ★ Median first reply 2 h 10 min, Q2 was 3 h 45 min — FACTS.md
  ★ Satisfaction 91%, target 90% — FACTS.md
  ★ The miss: backlog hit 2,300 open in the week of the August outage; took 9 days to clear — FACTS.md
    14 people, Lisbon and Manila — FACTS.md
    Portuguese help centre; 18% of Brazilian tickets solved there without a reply — FACTS.md
    Ana wrote 120 help articles — FACTS.md
```

Medium's native superpower: a phone is held, touched and paced by a thumb. It can hold a press, take a swipe, and make you wait or not wait.

## Concepts

1. **The Reply Clock**: the recap is two tickets, each waiting for its first reply. One is a Q2 ticket, one is a Q3 ticket.
   The audience: in the first ten seconds they press and hold "Send" on a ticket and feel the wait. Then they do it on the other ticket. Q2 holds for 3 h 45 min and Q3 for 2 h 10 min, in true proportion on a compressed clock. The reader's thumb is the measurement. After that, three short taps reveal the rest: 41,200 vs 36,900, then 91% against a 90% line.
   Deleted: hero count-up, KPI grid, comparison table. The reply-time fact is felt, not read. The other numbers live as stamps on the tickets.
   Detail: the Q3 ticket's "reply" bubble arrives while the Q2 ticket is still showing "typing…".

2. **The Queue**: the recap is a support inbox, and the reader is the agent working it.
   The audience: in the first ten seconds they swipe a ticket right to resolve it. Each ticket is one fact (41,200 answered, 91% satisfied, Ana's 120 articles, and so on), and resolving it reveals the number. Then the August ticket appears and does not swipe away cleanly. The stack grows to 2,300 and clears over nine marked days, with the thumb doing the clearing. The reader finishes inbox-zero, so the miss is the longest interaction in the piece.
   Deleted: the "challenges" section, the card grid, headings. Every fact is a ticket. The miss gets the most thumb time instead of the least space.
   Detail: the 14 people are 14 agent avatars on the top bar, sorted into two cities, Lisbon and Manila, and Ana's has a small stack of 120 pages beside it.

3. **Solved Without a Reply**: the recap is the Portuguese help centre's search box. The team's quarter is what you find when you ask.
   The audience: in the first ten seconds they tap one of four suggested questions ("How did Q3 go?", "How fast did we answer?", "Did we miss anything?", "Who wrote all this?"). The answer appears instantly, with no human replying. That is the 18% fact, acted out. A final button says "Still need a person?" and opens the August backlog.
   Deleted: the scroll, the grid, the headings. Facts live as help-article answers.
   Detail: Ana's 120 articles are the search results count she authored, shown as her byline on every answer.

## Weaknesses

- Concept 3 is the closest to a false escape: an FAQ accordion with a costume. It passes the topic-swap test only because the help-centre fact is real, and it is the weakest of the three.
- Concept 2 needs the most build and must be paced carefully. Nine marked days is the only number it adds, and it comes from the source.
- No concept adds a figure that is not in FACTS.md. Avoid per-day rates (2,300 over 9 days) unless you want them on the page, because they are derived, not sourced.

Recommended: 2, because it is the only one where the honest miss is the thing the reader spends the most time on, and the whole company can finish it in about 90 seconds with a thumb.

Not built. Pick one, or tell me to merge (for example 2 with the clock from 1 as the opening ticket), and I will run `/break build` on it.
