Built a short test of the flipbook first: `outputs/index.html`, one file, no network.

**What it is.** A small pencil flipbook lying on a workbench, held by a thumb at the corner. Scrolling is the thumb: each step of scroll turns one page, so how fast you scroll sets how fast the drawings move, and if you stop you're holding one still page. ← → step one page at a time. 68 pages, 5 beats:

1. **Workshop.** Mira at the Spoke & Chain stand, spinning a wheel, with a tally of years on the wall that reaches 7 and fixed bikes lining up by the door. Caption: "Roughly 11,000 bikes fixed. (her own count)"
2. **Delft.** She walks past a milestone marked 34 to the TU Delft columns, and the mortarboard goes up.
3. **City.** A junction seen from above gets red cycle lanes pencilled in. A tally counts to 14 junctions in 2025, then a hatched bar shrinks by 38% (city report).
4. **Saturday.** The sun comes up over the rooftops, a neighbour wheels a bike over, and Mira's speech bubble changes between مرحبا / Hallo / Hello from page to page.
5. **Contact.** She rides off the page. mira@example.org is a real, clickable link.

**Style: flipbook.** Here is each trait and where it shows up:
- Every frame is a page → scroll position maps to a page index. Nothing moves except by turning pages.
- The object is visible → stacked page edges, a taped binding with staples, a thumb on the curled corner.
- Riffle → on each change, the old page flicks over the binding in about 150 ms. When you scroll fast, up to 3 pages are in the air at once.
- Redrawn jitter → every line wobbles a little from page to page. The wobble is fixed for each page, so a page looks the same every time you return to it.
- Page counter + handwritten captions → "23 / 68" at the bottom left, captions in a hand font.
- Materials → pencil on cream paper, stick figures, red pencil used only for the cycle lanes.

**Facts:** I checked every line of FACTS.md against the page and all of them are there. I didn't add any numbers, names or dates that aren't in the file. The greetings are only a visual gag for "speaks three languages".

**Floors.** With reduced motion turned on, the riffle and the wobble are off and pages change instantly. A screen reader gets the full text and the mail link. Nothing makes sound. In dark mode the bench gets darker and the paper stays cream.

**Concept.** I chose a life told by thumbing through it. I ruled out two alternatives: a repair-tag ticket (it reads like a card) and a route map (it reads like a timeline). The user named the style anyway.

**Known rough edges.** I checked it in desktop light mode and in a narrow dark-mode screenshot. Headless Chrome's minimum window width meant I couldn't confirm a true 375 px phone. The figures are deliberately basic: this is the test pass before investing in the drawing.

Is this what you meant by flipbook? If yes, the next pass would add more in-between pages for smoother motion, give Mira more expressive poses, and add a cover. If not, tell me which part is off: the object, the scroll-to-page mechanics, or the pencil look. A flipbook you love would help most.
