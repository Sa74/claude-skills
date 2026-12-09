---
name: break
description: >
  A method for turning template-shaped deliverables (articles, web pages,
  decks, docs, READMEs, dashboards, portfolio pieces) into experiences people
  actually want to consume. USE THIS SKILL whenever the user asks for content
  to be "fun", "visually engaging", "creative", "out of the box", "memorable",
  "not boring", "less dry", or "easier to consume"; whenever they push back
  with "this still reads the same", "too much text", or "you're stuck in a
  template"; whenever they ask to "reimagine", "redesign", or "rethink" how
  something is presented; and whenever you're about to produce a
  heading-paragraph-figure document for content that deserves better. Even if
  the user only hints at wanting more visual storytelling or shorter reading
  time, use this skill before writing a single section. Commands: diagnose,
  pitch, build, escalate, style, check.
user-invocable: true
argument-hint: "[diagnose | pitch | build | escalate | style | check] [target]"
metadata:
  family: errata
---

# Break the Template

You were asked to make something engaging, and you are about to produce a
document: headings, paragraphs, a figure with a caption, repeat. This skill
exists because that instinct is strong, invisible to you, and almost always
wrong for this kind of request. It was distilled from a real session where it
took an author four rejected attempts to escape their own template — the
lessons below are what finally worked.

## Commands

| Command | What it does | Reference |
|---|---|---|
| `diagnose [piece]` | Name the template, write the kill-list and the fact manifest. No building | [diagnose.md](references/commands/diagnose.md) |
| `pitch [piece]` | 2–3 concepts with different consumption models, one recommended | [pitch.md](references/commands/pitch.md) |
| `build [piece]` | The whole method: diagnose, pitch, pick, build, verify, check | [build.md](references/commands/build.md) |
| `escalate [piece]` | The feedback was "it's still the same": find the current rung, jump one | [escalate.md](references/commands/escalate.md) |
| `style <name> [piece]` | Build in a named style (anime, flipbook, cartoon, notebook sketch, line) | [style.md](references/commands/style.md) |
| `check [piece]` | Run the self-tests and floors on a finished piece; ranked findings | [check.md](references/commands/check.md) |

Usual order: `diagnose` → `pitch` → `build` → `check`, then `escalate` if the
feedback is "same again". `build` runs the first two itself.

### Routing

1. **The command alone, with no request anywhere in the conversation:** the
   user is asking "what can this do?". Look at what is in front of you (a
   draft, a brief, feedback on an earlier version) and recommend the one or
   two commands that fit, each with a one-line reason and the exact thing to
   type. Then show the table above. Run nothing until they pick.
2. **First word is a command:** read its reference file before doing
   anything else. It is not optional: the file holds the steps and the output
   format the user expects. Everything after the command is the target.
3. **A request without a command** (including when this skill loaded on its
   own from a request like "make this more engaging"): map the intent.
   "Still the same", "still reads like an article" → `escalate`. A style word
   ("anime", "flipbook", "cartoon", "sketch") → `style`. "Does this work?",
   "review this" → `check`. "Give me ideas" → `pitch`. Anything that asks
   for the thing itself → `build`. If two fit equally, ask once.

The rest of this file is the method every command uses. Read it all.

## The trap you are in (read this first)

Three biases produce template-shaped work, and none of them feel like biases
from the inside:

1. **Inherited structure feels immovable.** The existing page layout, the
   essay form, the slide deck grid — you treat these as the laws of physics
   when they are just the previous decision. Nobody ordered a prose column.
2. **Decoration feels like reimagination.** Adding animation to a diagram,
   theming sections, renaming chapters "tracks" — these change the skin while
   the reader's experience (scroll, read paragraph, look at box, repeat)
   stays identical. If the consumption loop is unchanged, you changed nothing.
3. **You optimize against the failure you can measure.** Builds break loudly;
   blandness is silent. So you converge toward safe, valid, forgettable.
   Treat "a reader would not screenshot any part of this" as a build failure.

The tell that you're trapped: your plan describes *sections* before it
describes *what the audience does*.

## What a finished piece does

People come for the subject: the product, the person, the findings. The
piece exists so their first seconds are not wasted on something they have
seen a thousand times. Every piece must do two things in the first ten
seconds, both, every time:

1. **Awe.** Something fresh, built from the subject's crux (step 2), that
   they have not seen presented this way.
2. **Understanding.** They can say what the subject is and what it does for
   them, and it is true.

A template fails the first; a gimmick fails the second. A gimmick is a
mechanic the subject doesn't have: a contest, quiz or game for a product
that offers none, a race in a report about a steady quarter. It looks
inventive and misleads. Every layer is held to both: the visuals, the
words, what the audience does, and the facts. Elevating one layer while
another drops below the plain version is a failure, however good the
strong layer is.

## The method

### 1. Name the template you're about to follow

Say it explicitly: "the default here is a scrolling article with section
headings" / "the default is a 12-slide deck of bullet points". You cannot
break a structure you haven't admitted you're using. Then write the
**kill-list**: the elements you are deleting, not restyling (e.g. "no
paragraphs over 2 sentences", "no figure captions", "no section headings").
If the kill-list is empty, you are decorating.

Beware the **false escapes** — structures that feel creative because they
animate, but are templates all the same: scrollytelling chapters,
hero-sections with count-up stats, card grids, vertical timelines, tabbed
panels. In benchmarked head-to-heads these are exactly what capable models
produce *without* this skill. If your "new" structure appears on a
component-library homepage, it's a template with confidence. A card grid
relabelled "ticket stubs" or "closed doors" is still a card grid: three or
more sibling boxes with the same shape are a grid, whatever they are called,
and `scripts/audit.py` fails them. You will not see this in your own work,
which is why the script exists. Rebuilding the product's own UI is not a
concept either: it is one object inside one, and the facts around it still
need a form the audience does something with. Deleting a form never
deletes an answer: the kill-list removes paragraph walls, not what the
reader came to learn.

There is a second template, quieter than the first: a pale neutral page, a
big black sans headline, rows of tinted boxes, small grey captions. It
reads as tasteful restraint to you and as unfinished to everyone else.
Escaping the dark hero into this is not an escape.

### 2. Find the crux, and hunt for it

Every subject has one thing its audience knows it by, and it is the
strongest material you will get: a film's poster, a dish on the plate, a
person's face, a building, a product's main screen, a quarter's one number,
a charity's before-and-after, a dataset's shape. Build the piece around it,
not without it. When the crux is a picture, search everything the source
comes with before deciding it is missing: attached files and folders,
documents and decks, linked pages and brand kits, screenshots, and image
references inside data, code or exports. Material the subject itself
publishes may be used where it publishes it, with the credit it gives.
Conclude that the crux is missing only after that search, and say where
you looked. When it truly is absent, or the subject has no picture at all
(a service, a policy, a method), the crux is the moment of value: make it
happen on the page. Dropping the crux because finding it took effort is
the dullest choice available.

### 3. Find the medium's native superpower

Ask: what can THIS medium do that the template ignores? A browser can make
sound, respond to clicks, know where you've scrolled, run a simulation. A
deck can control pacing and reveal. A README renders inside a developer's
moment of evaluation. The strongest experiences let the audience **do or
feel the subject**, not read about it: a piece about typography should let
you set the type; a post about latency should make you wait and feel it; a
doc about a maze-solver should let you race it.

### 4. Find the conceit — one governing metaphor, fully committed

A conceit is a world the content lives in, drawn FROM the subject itself:
a making-of told as a workshop you walk through; a migration story told as a
moving-day; an API doc told as a restaurant menu. Two rules make a conceit
work:

- **It must come from the subject.** A photo app's story belongs in a
  darkroom; a random "space theme" is a gimmick. If the metaphor
  could be stapled onto any topic, it's wallpaper, not a conceit.
- **It must be true to what the subject does.** What the audience does
  inside it is something the subject really does for them, staged bigger
  than its own screen or page, or the real way to grasp it. Build the
  conceit from the subject's value, not from its name or one decoration:
  a feature it lacks, implied by the layout, is a false claim.
- **Total commitment.** Translate EVERY element into the conceit's
  vocabulary — headings become signage, the org chart becomes a parody of
  the product's own UI, trade secrets become a safe with torn-off cards,
  the FAQ becomes the complaints box. The moment you fall back to a plain
  section, the spell breaks. Half a conceit reads worse than none.

### 5. Decide what the audience does, and budget their time

Write one sentence: "The reader spends N minutes doing X." (e.g. "3 minutes
walking through a room, pressing two things.") Then enforce a copy budget —
the sticky-note rule: **no unit of text longer than two sentences**, total
words counted and capped. Long-form prose is what the template wants; resist
it everywhere. Information you'd have written as paragraphs becomes labels,
speech bubbles, captions on artifacts, marginalia.

Short is not thin. **Words get the same bar as visuals.** The page still
says, in its own lines, what the subject is, what it does for this reader
and why this one, in the register the audience expects. Write lines worth
quoting: true, specific, playing on the subject itself (its name, its
crux, its one number), the way a good headline does. A page of labels,
titles and dates, a disclaimer standing in for a line, or words only a
developer knows (endpoint paths, internal names, implementation verbs) in
front of a public reader all fail.

**Compression must cost zero load-bearing facts.** Before designing
anything, write a fact manifest: every number, name, date, and claim in the
source material, ranked by what the audience came for (a recruiter reads an
About page for seniority and proof; a team reads a quarter recap for the
numbers and the honest miss — those facts are load-bearing and uncuttable).
After building, walk the manifest and confirm each one survived — a unit
change (1.9s → 1900ms) is fine; an omission is a defect.

Facts the audience did not come for stay off the page. A product site's
visitor wants what the product does and what it looks like, not test
counts, commit counts, unfinished handlers or file names. Security
weaknesses found in the source (a key in the code, a relaxed network
policy) are never published, on any page.

And the mirror rule: **invent nothing.** When a piece turns playful, the
strong temptation is to fabricate charming specifics — a fake uptime
counter reading "2,191 days", a made-up "27 layers", a derived statistic
whose math nobody checked. These read as facts and poison trust in all the
real ones. Make jokes with form (a blinking sign, a sleeping robot, a torn
card), never with data; if a gag seems to need a number that isn't in the
source, the gag is wrong, not the source. Creativity spends on form; the
facts are not its budget.

### 6. Pitch before you build

Generate **2–3 genuinely distinct concepts**. Distinct means different
*consumption models* — explore vs. scroll vs. play — not three skins of the
same page. For each: the conceit, what the audience does, what gets deleted,
one vivid detail that proves you've imagined it (the detail sells the pitch:
"the office plant has been dead since week one"). Recommend one. If a human is
present, let them pick or merge; if not, choose, and ship a short note with
the deliverable naming the concept and the alternatives you rejected.

### 7. Build with craft rules

- **Never lower the visual bar.** Breaking the template changes what the
  audience does; it is not permission to look plain. Be consistent: one
  type scale, one surface style, each fact shown once. Facts live on
  objects from the conceit, each with its own form, not in rows of
  identical boxes. The first screen needs
  one striking moment (usually the product itself, large and real), a clear
  type scale, and colour and imagery drawn from the subject. Large and real
  means at page scale, not inside a device frame: a phone mockup in the
  middle of the page is the baseline, whatever surrounds it. Make what the
  product does happen on the page, inside the conceit's world. Rebuild the
  product once, as one object, and mark it `data-product-ui` so the audit
  lets its own repeated rows (a feed, a list) through; the audit allows one
  such region, and everything outside it is held to the card-grid rule.
  With no host design system, take the identity from the subject: an app's
  own colours covering real area (not a border on a pale box), its own UI
  rebuilt in HTML with its real sample data, display type sized for the
  screen, not for a document.
- **No holes.** Never ship empty boxes, grey letters standing in for
  posters, or "blank until…" cards. Search for the real image first
  (method step 2); only if it truly does not exist, rebuild it from the
  product's own UI and data, or drop the slot.
- **Motion must teach or be physical.** An animation earns its place by
  demonstrating a fact (a progress bar that really waits the full delay) or by
  behaving like a real object (a sticky note lifting). Looping decoration is
  noise. Same test for interactivity: pressing the button must cause the
  real phenomenon, not a simulation of it, wherever the medium allows.
- **Constraints become features.** Can't reveal trade secrets? Redact them
  theatrically — a safe, censor bars, torn cards — and say so. Limits played
  openly read as confidence; limits hidden read as gaps.
- **Stay inside the design system.** Use the host project's tokens, fonts,
  and themes. Breaking the template is structural rebellion, not visual
  vandalism — the wildest concept should still look native in light and
  dark mode.
- **Floors that are not optional:** respect `prefers-reduced-motion`
  (freeze everything), make sound strictly opt-in, keep semantic structure
  and alt text for what screen readers need.
- **Verify with your eyes.** `python3 scripts/shot.py <page.html>` renders
  the first screen with a headless browser and prints the PNG path; open it
  and look. Layout collisions, clipped text, wrong content and dullness all
  survive in code that compiles. If no browser is found, the delivery note
  says the page was not looked at; never claim it was.

## When the user hands you a reference

"Adapt this style", "like this screenshot", "like X's site" asks for that
design's anatomy, not its colours. The failure: a generic component (popover,
card grid, tabs) in the reference's palette, called slop on sight because the
parts that made the reference work are missing.

1. **Write the anatomy first**, one line per part, before any code: what is
   attached to what (does the panel grow out of the bar, or float beside
   it?), each part's shape, layers and depth, the open/active/hover states,
   spacing and type size relative to the container.
2. **Map each line to your build.** Where something must differ, say what
   you keep and what you change before building.
3. **Compare side by side**, same size, same state, walking the anatomy
   list. Variety the reference has (each icon a different back shape) must
   survive; one shape repeated is the tell.
4. **Keep the host's own identity** and drop nothing the user didn't ask to
   drop.

## When the feedback is "it's still the same"

Do not polish harder at the same level. Escalate one rung:

```
styling  →  structure  →  consumption model  →  medium
(colors,    (order,        (what the reader      (page makes sound,
 fonts,      sections,      DOES: explore,        becomes a game,
 motion)     density)       play, walk, press)    a comic, a room)
```

Most "make it engaging" requests are solved at rung 3 or 4. If you've
been asked twice and you're still at rung 1–2, jump straight to 4.

## When a named style is requested

"Anime", "flipbook", "cartoon", "notebook sketch" and similar words name a
specific set of traits, not a palette. Use the `style` command, which reads
`references/named-styles.md`: write the style's defining traits, make each
one visible or interactive in the build, and if unsure, ship a very basic
3–5-beat test first and ask whether it matches. A re-skin (new colours,
thicker strokes, one transition) is not the style, and neither are new gags
on the same drawing. Some words ("cartoon") cover several looks: ask which,
or ask for a favourite example.

## Self-tests before you ship

- **The audit:** `python3 scripts/audit.py <page.html> --facts <source>`.
  Point `--facts` at the source as it is; never edit the source or write
  a facts file to make the audit pass (rounded source values already
  count). It checks what you cannot judge in your own work: card grids, article
  shape, units over two sentences, reduced motion, published secrets or
  internals, holes, alt text, invented numbers. Every error is fixed
  before anything else; a card-grid error means a new form for those
  facts, not new labels or colours.

- **The first-screen test:** look at the screenshot from `scripts/shot.py`.
  Would someone send it to a friend? It needs the crux (method step 2) at
  page scale, inside the conceit, the subject's colours over a real share
  of the screen, and type that is sized for display. A pale page of boxes
  under a headline fails, however clean. If it fails, rebuild the first screen
  before touching anything else.
- **The baseline test:** picture the page a capable model builds without
  this skill: a dark hero, a gradient headline, a phone mockup, feature
  chips. Yours must differ in what the audience does, and be at least as
  well made. Uniqueness is the requirement; craft is the floor. Looking
  like a polished baseline fails; so does a bold idea that looks unfinished.
- **The manifest test:** take the fact manifest and find each entry in the
  final piece, one by one. Anything missing goes back in before anything
  else gets polished. Then scan the piece for specifics (numbers, dates,
  named figures) that are NOT in the manifest — each one is either deleted
  or clearly framed as fiction.

- **The textbook test:** could this visual appear unchanged in a textbook?
  Then it explains, but it doesn't delight — push further.
- **The topic-swap test:** swap in a different subject; does the structure
  survive intact? Then it's a template wearing a costume.
- **The ten-second test:** what does the audience do in the first ten
  seconds? If the honest answer is "begin reading", reconsider the opening.
  Then both halves from "What a finished piece does": write the awe (what
  is fresh) and the understanding (what they now know the subject does for
  them). Either half missing or untrue sends you back to the concept.
- **The words-only test:** read the page's text alone, with the visuals
  stripped out. Picture the baseline's text next to it. If the baseline
  says more about the subject, or says it better, rewrite the words before
  anything else ships.
- **The retelling test:** can someone describe the piece in one sentence
  that makes a stranger smile? ("Her About page is a recipe card, and you
  can tear a tab off the bottom.") If the sentence only describes the
  subject itself ("the product's site is the product", "the report is its
  numbers"), there is no concept yet: go back to the pitch. If it describes
  something the subject doesn't do, it's a gimmick: go back too.

## Worked example (compressed)

A making-of page for a desktop app went through this arc: **v1** — essay
with diagrams (template). **v2** — sections renamed, diagrams animated
(decoration; rejected). **v3** — a live demo of the app's central trick,
bolted onto the same essay (right rung, wrong structure; rejected). **v4** —
the page became one continuous illustrated room the reader walks through,
every fact an object they can look at or press, about 500 words in total.
Accepted. The difference between v2 and v4 was not effort — it was rungs.

## Working economically

- Read the source material once; write the fact manifest from it.
- Load a command's reference file only when that command runs.
- Build once, screenshot once with `scripts/shot.py`, fix, screenshot again
  only if something changed.
- With no one to choose, pick a concept instead of writing three pitches.
- Make independent calls together in one turn: the command file and the
  source material in one read, all output files in one write.
