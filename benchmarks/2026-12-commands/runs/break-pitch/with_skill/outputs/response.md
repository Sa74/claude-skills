Diagnosis first (pitch needs one), then three concepts. Nothing is built yet: pick one, or merge two, and I'll build it.

## Diagnosis (compact)

```
Template: a phone-width scroll page with a "Q3 at a glance" hero of four count-up
  stat tiles, then one headed section per bullet, a Q2-vs-Q3 bar chart and a
  "shout-out" card for Ana.
Consumption loop now: scroll, read a big number, read its caption, scroll, repeat.
Kill-list:
  - stat tiles (four numbers in a row look the same, so none of them sticks)
  - section headings ("Volume", "Speed", "Quality", "Wins")
  - the Q2-vs-Q3 bar chart (a textbook figure; it shows the change but you don't feel it)
  - any paragraph over two sentences
  - the outage tucked into a "challenges" footnote (the miss is load-bearing, so it gets the most room)
False escapes to avoid: count-up hero stats, card grid of KPIs, vertical timeline
  of the quarter, scrollytelling chapters, tabbed Q2/Q3 panels.
Time budget: 90 seconds on a phone, one thumb, 150 words max.
Fact manifest (14 facts, all from work/FACTS.md):
  ★ 41,200 tickets answered in Q3
  ★ 36,900 in Q2
  ★ median first reply 2 h 10 min in Q3
  ★ median first reply 3 h 45 min in Q2
  ★ satisfaction 91%
  ★ target was 90%
  ★ the miss: backlog hit 2,300 open tickets
  ★ ...in the week of the August outage
  ★ ...and took 9 days to clear
  ★ Portuguese help centre launched
  ★ 18% of Brazilian tickets now solved there without a reply
  ★ Ana wrote 120 help articles
    14 people on the team
    based in Lisbon and Manila
  Invent nothing: no percentage changes I'd have to work out myself (e.g. "+12%"),
  no made-up customer quotes or ticket text.
```

Native superpower: on a phone the reader's thumb does the work. It can swipe, hold and dismiss things, and the support team's own daily motion (clear the queue) is a thumb motion.

## Concepts

```
1. Ticket #Q3: the recap is a support ticket the reader opens, and the team replies.
   The audience: in the first ten seconds they see a ticket from themselves ("How did
   support do in Q3?") and a typing indicator, and a reply arrives. Then they tap
   quick-reply chips ("How many?", "How fast?", "What went wrong?", "What's new?")
   to pull each answer.
   Deleted: tiles, headings and the chart all go; each fact becomes a reply of one
   or two sentences. The first-reply facts are played out: the typing indicator
   runs 3.75 s for Q2 and 2.17 s for Q3 (1 second per hour, labelled). The miss gets
   an "Escalated" banner. The thread ends on a satisfaction prompt, and after
   the reader taps a rating it shows 91% against the 90% target.
   Detail: the sender's avatar is a stack of 14 faces, with a Lisbon/Manila
   location line under the name, the way a real help-desk thread shows the agent.

2. Clear the queue: the recap is the team's inbox, and the reader clears it
   with their thumb.
   The audience: in the first ten seconds they see an inbox counter reading
   36,900 (Q2), swipe the first card away, and the counter jumps to the Q3 figure
   of 41,200. Overall: about eight swipes, each card a fact. The cards are the
   recap itself, not fake customer tickets.
   Deleted: the tiles become the inbox counter, the headings become card
   subject lines and the chart becomes the counter itself. Each card's SLA timer
   shows first reply 3 h 45 then 2 h 10. At the August card the queue swells to
   2,300 and a nine-day strip ticks one day per swipe until it's clear. The miss
   has to be swiped through, so it can't be skimmed past.
   Detail: when the reader reaches the Brazil card, 18% of the cards slide off by
   themselves into a "Central de Ajuda" folder without a reply. The last card is a
   stack of 120 thin articles labelled "Ana".

3. Ask the help centre: the recap is a help-centre search page; the reader
   asks it questions.
   The audience: in the first ten seconds they tap a suggested search
   ("outage", "speed", "Ana", "Portuguese") and get a one-card answer. Overall
   they run four or five searches, and an "English | Português" toggle switches
   the Brazil answer.
   Deleted: there are no headings or tiles; each fact is a two-sentence article
   with a "Was this helpful?" footer. The satisfaction score sits in that footer:
   91%, target 90%.
   Detail: every answer card is signed "Written by Ana, 1 of 120".
```

Tests applied:
- **Topic swap:** concept 3's structure (a search box with answer cards) works almost as well for any team, so it is the weakest. Concepts 1 and 2 only work because a support team lives in tickets and queues.
- **Invented facts:** none of the three needs a fact that isn't in the source. The scaled typing indicator in 1 is labelled as scaled.
- **Load-bearing facts:** all 12 have a place in all three concepts.

**Recommended: 2, because it is the only concept where the reader feels the miss (the August pile buries their thumb for nine swipes) rather than reads about it, and swiping is the most native thing a phone does.**

Questions before I build:
1. Which concept: 1, 2 or 3? Or a merge, e.g. 2 ending on concept 1's satisfaction prompt?
2. Can Ana be named and credited by first name on a company-wide page? The source names her, but please confirm she's fine with it.
3. Where will it be published (intranet, Slack link, email)? That decides whether I build it as a single HTML file and whose design tokens I use. There is no host design system in work/, so by default I'd take the look from the help-desk UI itself.
