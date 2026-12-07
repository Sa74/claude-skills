**Diagnosis (compact)**
- Template: a phone-scrolled recap, a headline number, a bullet list of stats, a "what went wrong" paragraph. Likely false escapes: count-up stat tiles, a card grid of KPIs, a vertical timeline of the quarter.
- Kill-list: no stat-tile grid, no bullet list, no "The miss" section heading, no paragraphs (every text unit 2 sentences max).
- Fact manifest, 7 claims: 14 people (Lisbon, Manila) · 41,200 tickets (Q2: 36,900) · median first reply 2 h 10 min (Q2: 3 h 45 min) · satisfaction 91% (target 90%) · the miss: backlog 2,300 open in the August outage week, 9 days to clear · Portuguese help centre, 18% of Brazilian tickets solved there with no reply · Ana wrote 120 help articles. The miss is load-bearing; it stays in full.
- Medium's native superpower: a phone can be pressed, held and swiped, and it can make the reader wait. Support work is about waiting and clearing, so the reader can feel it.

**Concepts**

1. **The Queue**: the recap is an inbox, and the reader is the support agent clearing it.
   The audience: in the first ten seconds they swipe their first ticket away; it is "41,200 answered, up from 36,900". About 2 minutes overall, swiping about 7 tickets, one per fact. Each ticket's reply is the fact itself.
   Deleted: stat tiles, bullets and all section headings. All 7 facts ride on tickets, and the satisfaction ticket shows 91% against the 90% target.
   Detail: one ticket will not swipe. It is the pile of 2,300 open tickets, and you have to hold your thumb on it while it drains. The hold really lasts the length of the clear (9 days, shown as a label, not a made-up speed-up). Ana's ticket is a stack of 120 article drafts.

2. **The Reply Clock**: the recap is a waiting room, and the reader waits for a reply.
   The audience: they tap "Send a ticket" and two clocks start, one labelled Q2 and one Q3. The Q3 clock really does arrive sooner (2 h 10 min against 3 h 45 min, proportional on screen), so they feel the gap. Then the other facts arrive as replies in a thread.
   Deleted: the stats list and the "what we did" prose. Volume, satisfaction, the Portuguese help centre and Ana's 120 articles become the replies. The outage miss is a reply that is late.
   Detail: the Q2 clock is still ticking after Q3 has already answered.

3. **Follow the Handoff**: the recap is two desks passing a ticket back and forth between Lisbon and Manila.
   The audience: they drag one ticket from Lisbon to Manila and back. Each handoff opens a fact: 14 people, 41,200 tickets, and so on.
   Deleted: all lists. Facts sit on the desks as sticky notes.
   Detail: the Manila desk lamp is on when the Lisbon one is off. This is form only, with no hours or time-zone numbers, because none are in the source.

**Testing**
- Topic-swap: swapping in a different team (sales, engineering) breaks 1 and 2, because the clearing and the waiting belong to support. 3 survives for any two-site team, so it is the weakest.
- False escapes: none of the three is a stat-tile grid, timeline or scrollytelling.

**Recommended: 1, The Queue.** It is the only concept where the miss is felt (the pile you must hold down), it carries all 7 facts one per swipe, and it works one-thumbed on a phone.

I stopped at the pitch because you asked for `pitch`. To build it, type `/break build the Q3 recap in work/FACTS.md` (it will run The Queue), or name another concept or a merge, such as The Queue with the Reply Clock as its first ticket.
