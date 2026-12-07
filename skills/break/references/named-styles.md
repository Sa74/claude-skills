# Named styles: what the words actually mean

When someone asks for a piece "in anime style", "as a flipbook", "like a
cartoon" or "notebook sketch", they mean a specific, recognisable set of
traits, not a colour palette. The failure this file prevents: re-skinning the
same scene (new colours, spiky hair, a gradient sky, one page-turn
transition) and calling it the style. That reads as decoration, and a person
who knows the style rejects it at a glance.

**Rule:** before building a named style, write its defining traits (use the
tables below). Each trait must show up in the build as something the viewer
sees or does. If the build only changes colours and stroke widths, it is not
the style. When in doubt, build a very basic test of 3–5 beats first and
ask "is this what you meant?" before investing in art.

**When the test is rejected, ask what they picture.** If the answer to "is
this it?" is "no, it still looks like the last one", stop guessing: explain
what you took the word to mean, say why the build still reads the old way,
offer the distinct kinds the word can mean, and ask for a reference they
love. One named favourite ("Popeye") is worth more than three more attempts.

## Anime

Japanese hand-drawn animation. The traits that make it read as anime:

| Trait | In the build |
|---|---|
| Faces carry the acting | Big eyes with iris gradient and 1–2 white highlights, tiny nose and mouth, strong brows |
| Proportions | Real human, or **chibi** (big head, small body) for comedy |
| Hair | Sharp clumps/spikes with a shine streak |
| Cel shading | Flat fill + one hard-edged shadow shape, never soft gradients on the body |
| Expression swaps | Separate face sets: normal, shock (white eyes, dot pupils, open mouth), sad (closed arcs + tear), determined (lidded eyes, angled brows, set mouth), happy (^ ^ eyes, blush) |
| Emotion symbols | Sweat drop, gloom cloud with wavy lines, anger vein, blush lines, sparkles |
| Speed-line background | When running/swinging, the scenery is *replaced* by streaming lines; the character can run in place |
| Impact frame | A held high-contrast frame (white field, black radial burst, character as silhouette) at the moment of a hit or fall |
| Cut-in close-up | A slanted panel slides across the screen showing just the eyes (or face) at a decisive beat |
| Subtitles | Captions as white text with black outline at the bottom, not speech balloons |
| Timing | Held poses, then sudden fast action |

## Flipbook

A small bound stack of pages, each with a slightly different drawing; thumbing
through them makes the drawing move. The traits:

| Trait | In the build |
|---|---|
| Every frame is a page | Scroll position maps to a page index; one step = one page. Motion exists only as the sequence of pages |
| The object is visible | A small book on a surface: stacked page edges, binding, a thumb holding the corner, the corner curling |
| Riffle | On each page change the old page flicks over the binding (fast, ~150 ms, a few in flight when scrolling fast) |
| Redrawn jitter | Each page is redrawn, so lines shimmer slightly page to page (seeded per page, deterministic) |
| Reader drives speed | Fast scroll = fast motion; stop scrolling = holding one still page |
| Page counter | "23 / 56" in a corner; handwritten caption on the page |
| Materials | Pencil on cream paper, simple stick figures, low frame count |

**Not a flipbook:** one big page-turn transition between chapters. That is a
storybook page turn.

## Cartoon: ask which kind first

"Cartoon" names several different looks. Before building, ask which one, or
ask for a favourite show: a classic theatrical short, a modern TV cartoon
(solid flat-coloured characters in full colourful scenes), an animated-film
look (rounded, soft-shaded, no outlines), or a caricature of the person.

Two failures to avoid, both real:

- **Thick outlines and bright fills on the same stick figure.** A re-skin.
- **New gags on the same drawing.** Squash and stretch, "BONK!" and a
  pancake fall were all added to a figure whose limbs were single strokes
  and whose body was one oval. The verdict was "feels like the same line
  art". A style lives in the drawing as much as in the motion: the character
  needs a real body, and the scene needs a real background.

### Classic theatrical cartoon (1930s–40s, the Popeye / Tom and Jerry era)

| Trait | In the build |
|---|---|
| Painted backgrounds, inked characters | Scenery is soft paint with **no outlines** (gradient sky, hazy hills, lumpy trees, wonky houses, fence). Characters and every prop they touch are flat cel colour with black ink lines. This contrast is the look |
| Solid rubber-hose body | Limbs are thick tubes (draw each limb path twice: a wider dark stroke under a coloured one), pear-shaped torso, big shoes, four-fingered hands, pie-cut eyes, shiny nose, real clothes and hair |
| Everything bounces to the beat | Houses, trees, flowers and props bob or sway in time with one shared beat |
| Expression sets | Normal, determined (gritted teeth), shock (huge eyes, tiny pupils), dazed (spinning spiral eyes), gloomy (half lids), happy (closed arcs, open grin) |
| The gags | Wind-up before running, legs spinning into a wheel with dust; trip and plant head-first in the ground with legs kicking; birds circling; a lump rising on the head; objects pulled from behind the back; heel-click jump |
| The power-up | One big transformation moment: a flexed muscle balloons with a picture inside it. Give the character their **own** source of strength (their craft, their tool), not another cartoon's prop |
| It's a film | 4:3 frame with rounded corners, title card (sunburst, hand-lettered title, "in"), iris in and iris out, film grain, flicker, gate weave, scratches, 24 frames a second, a black-and-white option |
| Captions | Silent-film intertitle plate (black, cream double border, italic serif), not speech balloons or sound-word bursts |
| Ground shadow | A soft ellipse under the character that shrinks as they leave the ground |

Draw an original character. Never reproduce an existing cartoon character,
their costume or their signature props.

## Notebook sketch

Ink or pencil on ruled paper with a margin line, wobbly hand-drawn strokes
(an SVG turbulence displacement filter that re-seeds a few times a second),
low frame rate (~12 fps), handwritten-feel captions. A notebook sketch can
sit inside the flipbook object, but it is not a flipbook by itself.

## Line (minimal)

Single-weight line art on the host page's background, one accent colour,
no fills beyond the background. The quietest option; it fits a design system
most easily.

## Character-driven story pieces (lessons)

These came from building a scroll-driven life story with a walking character:

- **A walking figure is not a story.** The character needs verbs that match
  the beats: run, jump, trip, fall, crawl, limp, climb, roll, swing, pace,
  get dragged, land on their feet. Map each real event to a physical action.
- **Fun must stay true.** Exaggerate the *form* of what happened, never the
  facts. If the person picked themselves up, no rescuer arrives; show the
  struggle instead (dizzy stars, a plaster, a crawl, a limp, sweat).
- **Never frame the main parts of someone's life as secondary.** Family,
  partner and children are not a "side track", a detour or a footnote, even
  when the person hints at a path branching. Ask how they want it framed if unsure.
- **Show growth on screen.** A child should arrive as a baby and visibly grow
  (scale and gait change) rather than appear at full size.
- **Props appear only when the story needs them** (a backpack for college and
  travel, a suitcase for a move), never as permanent decoration.
- **Scroll is bidirectional.** Anything a scene shows must be explicitly hidden
  in scenes that do not use it, or it freezes on screen when the reader
  scrolls back. Name scenes (ids) instead of indexing them by position.
