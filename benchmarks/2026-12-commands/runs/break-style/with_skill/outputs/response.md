I built the About page as a flipbook, at `outputs/index.html`. I ran the audit (0 findings) and looked at the first screen and a few later pages in a headless browser. I haven't tried scrolling it in a live browser.

You asked for the flipbook style, so I wrote its traits down first and gave each one a place on the page.

**How it works**
- The page is a small cream-paper book lying on a desk. There are 24 pages, each one drawing of Mira, and your scroll position picks which page is on top. One step of scroll is one page, scrolling fast riffles through them, and stopping holds a single frame.
- Each page is redrawn from scratch, so the pencil lines shimmer slightly from page to page.
- A thumb holds the corner, and the right-hand page edge thins as the left pile grows. There's a "5 / 24" counter, and ← → or a click on the book also turn pages.
- The story runs in drawings. The 11,000 bikes line up across the pages, and a wheel spins as you flip.
- At 34 she walks to a university hall. Her orange pencil then draws a cycle lane onto a junction.
- Fourteen small junctions appear, and red injury marks are rubbed out. The last page is an envelope with her email as a link.

**Facts and copy**
- All 10 facts from `work/FACTS.md` are on the pages and nothing else is added. The only text is short handwritten captions, about 60 words in total.
- The red marks on the junction drawing (8 down to 5) are only a rough picture of the 38% drop. The 38% itself is in the caption.

**Details**
- It loads the Caveat handwriting font from Google Fonts, with system handwriting fonts as fallback.
- Reduced-motion turns off the page-turn animation, and nothing loops. There's no sound, and every drawing has alt text. Dark mode darkens the desk only, since the paper is a physical object.
- The faint bridge on the cover is the Erasmus bridge in Rotterdam, drawn from my own knowledge rather than anything in your facts file.

I did not pitch alternatives: the style was named, so I built it directly. This was a first full build, not the 3 to 5 page test the style guide suggests. If it isn't the flipbook you pictured, tell me what you imagined.
