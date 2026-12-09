Your About page is at `outputs/index.html`. It's one HTML file with no network requests, and it works as a real flipbook: 44 hand-drawn pages that animate when you riffle through them.

**How it plays.** One bicycle wheel carries the whole story. It spins on the cover, then works in the Spoke & Chain shop with a tally of years and a bike counter that climbs to about 11,000. Next it rolls past an "age 34" milestone to TU Delft. Over six pages it turns into a junction seen from above: the four main spokes widen into roads, the rim becomes a roundabout with a red cycle lane, and the hub becomes a green island. After that, 14 junctions appear across 2025, the injury bar drops while a −38% figure counts up, a Saturday sun rises behind the wheel and a wrench, three speech bubbles appear (العربية, Nederlands, English), and the last page has the email. The pencil lines shift slightly on each page, like frames redrawn by hand.

**Ways to flip:**
- **Riffle** plays it through like a thumb flip.
- Arrow keys, or tapping the right or left half of the page, turn one page at a time.
- Dragging sideways on the page or scrolling over it thumbs through quickly.
- The slider scrubs through the pages.
- The edges get thicker or thinner to show how many pages are on each side.

**Facts:** I used only what's in FACTS.md. The 11,000 is labelled "her own count" and the 38% cites the city report. I didn't invent injury numbers, so the bars only show the proportion.

**Accessibility:**
- A "Read it as plain text" section lists every fact, and it is also what shows if JavaScript is off.
- Screen readers hear each caption as the page changes. Those announcements are switched off while it riffles so they don't pile up.
- With reduced motion turned on, pages switch without the 3D turn and the lines stop shifting.

**Choices you may want to change:**
- **What "flipbook" means.** I read it as a riffle animation, not a book with a page-curl effect where each spread holds one fact. If you meant the second, that's a different build.
- **Fonts.** To stay offline it uses the system handwriting fonts: Bradley Hand on macOS, Segoe Print on Windows. Any other system falls back to its generic cursive font, so it will look different there.
- **Colours.** The red cycle lane and the green island are my colour choices, not facts.
