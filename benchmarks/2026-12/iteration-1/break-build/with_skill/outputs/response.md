The About page is at `outputs/index.html`: one file, no dependencies, nothing loaded from the network.

Mira's page is a bicycle wheel on a truing stand, and it starts out wobbly. Each of nine spokes carries one fact about her. Click a spoke, or its tag, to tighten it. The rim straightens, the caliper tip at the top goes from red to green, and when the last spoke is tight the wheel spins true.

Template avoided: a hero, a vertical career timeline, and count-up stat cards.
Kill-list: no timeline, no stat cards, no paragraphs, no section headings, no bio block.
Concept: The truing stand. The wheel's wobble is the sum of the loose spokes, so tightening a spoke really removes that bump. Rejected: a pegboard of workshop tools, one fact per tool (it was a card grid with hooks), and a repair ticket you stamp as you go (it was a vertical list in a costume).
The audience: about 1 minute, tightening nine spokes.
Words: about 105 of a 150 cap (visible text, including the heading and contact line). Units over two sentences: 0.
Facts: 12 of 12 in the manifest present; nothing invented.
- Name, mechanic-to-planner and Rotterdam are in the header.
- The other nine are on the spokes: Spoke & Chain for 7 years, roughly 11,000 bikes ("her own count"), university at 34, TU Delft master's, the city job on cycle lanes, 14 junctions in 2025, 38% fewer injuries in the first year (source: city report), Saturday repairs, and the three languages.
- Contact is always visible in the footer.
Floors:
- Reduced motion: the wheel stays still and spokes snap tight with no easing.
- Sound: none.
- Alt text: the SVG has a label.
- Access: every spoke is a keyboard-focusable button, and the same text is also in a list of tag buttons.
Retelling: "Her About page is a wobbly bicycle wheel, and you true it one spoke at a time to read her story."

What I checked: I rendered the page in the browser pane, before and after tightening all nine spokes. The "True. Spins clean." state worked, and the page rendered cleanly. I could not render dark mode here because the pane always shows light, so the dark palette (set through `prefers-color-scheme`) is untested by eye. I did not run the reduced-motion path in a render either; I checked it in the code only.

Choices worth knowing:
- There was no design system or brand file, so the palette, rounded system font and brass accents are my own.
- The facts file lists no job title or start dates. The page shows none.
- The spokes are ordered to match the facts file's order, not a career timeline.
- The "Loose" and "True" labels are the page's only invented wording, and they are state labels, not facts.
