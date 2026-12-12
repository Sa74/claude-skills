---
name: readme
description: "Writes, rebuilds, reviews and checks README files that show what a project is and prove it works, using evidence taken from the project itself (screenshots, real output, measured numbers) instead of decoration. Use it whenever the user wants a README written from scratch, an existing one improved, shortened or checked, repo docs for GitHub, or says 'README', 'project docs', 'make my repo look good', 'improve my docs', even for any .md file that is a project's main entry point. Covers apps, CLIs, libraries, services and ML projects. Commands: init, write, svg, critique, audit, distill, bolder, polish."
user-invocable: true
argument-hint: "[init | write | svg | critique | audit | distill | bolder | polish] [target]"
metadata:
  family: errata
---

# README

A README is read in the ten seconds someone gives a repo before deciding to
leave. In that time it must answer three questions, in this order:

1. **What is it?** One plain sentence a stranger understands.
2. **Does it work?** Proof from the project itself: a screenshot of the app
   running, the CLI's real output, a measured number with its source.
3. **How do I run it?** The shortest correct path, copy-pasteable.

Everything after that is reference. Every visual must be taken from, or
drawn about, this project. If it could be pasted into another repo's README
unchanged, it is decoration: delete it.

## Glance first, read on demand

The core value of every README this skill touches. A visitor skims; a
README that hands them paragraphs is tiring and gets closed.

- **A glance must spark interest.** The first screen is the project shown
  working plus one sentence on what it does for the reader. No paragraph
  stands between the title and the proof.
- **Every section leads with something seen, not read:** a capture, a
  diagram, cards, a small table of real numbers, a command and its output.
  The visual carries the section's point on its own; its text is a caption
  of one or two lines.
- **The full text is there, folded.** Explanations, reference lists, the
  file tree, every endpoint, the test output: keep all of it, inside
  `<details>` with a summary that says what is inside ("How the search
  debounce works", "All 9 endpoints"). Nothing a reader needs is cut;
  nothing they don't need yet is in their face.
- **No wall.** No paragraph over three lines; no section with more than
  about eight lines of visible prose. Past that, fold it or turn it into
  a visual.
- **Status sections are a glance, too.** Tests, Limits, Known issues and
  similar show a compact summary first: a one-line result (`2 tests, 0
  ran: target does not compile`) or a small table of item and effect, one
  short line each. Causes, code references and error output go in
  `<details>` under it.
- **Each image appears once.** A screen in the hero is not shown again
  under Features, and two images never show the same screen. If a feature
  is already visible in the hero, its card points there instead.
- **Folding hides detail; it does not make a section glanceable.** The
  point of a section still has to be seen. A run of folded blocks with
  nothing visual between them is a wall of headings; a table of numbers
  that compares things (runs, versions, rows of scores) is a chart waiting
  to be drawn. Turn the point into a visual, then fold what is left.

## Commands

| Command | Group | What it does | Reference |
|---|---|---|---|
| `init` | Plan | Read the repo once and write the fact sheet the other commands use | [init.md](references/commands/init.md) |
| `write [section]` | Build | Write a new README, or rebuild an existing one (or one section) | [write.md](references/commands/write.md) |
| `svg <what>` | Build | One SVG drawn from the project's real data or structure, validated and embedded | [svg.md](references/commands/svg.md) |
| `critique [file]` | Evaluate | Scored review: the ten-second test, evidence, truth, repetition, length | [critique.md](references/commands/critique.md) |
| `audit [file]` | Evaluate | Mechanical checks: missing files, invalid SVG, repeated numbers, anchors, alt text, decoration | [audit.md](references/commands/audit.md) |
| `distill [section]` | Refine | Shorter and faster to scan, zero facts lost | [distill.md](references/commands/distill.md) |
| `bolder [section]` | Refine | Replace claims with evidence: capture, measure, show | [bolder.md](references/commands/bolder.md) |
| `polish [file]` | Refine | Final pass before publishing: audit, fix, truth pass, render | [polish.md](references/commands/polish.md) |

Usual order: `init` → `write` → `polish`. `critique` when unsure,
`distill` when it is long, `bolder` when it tells instead of shows.

### Routing

1. **A command alone, nothing else asked:** look at the repo. No README →
   `write`; README but no `.skill-context/readme.md` → `init`; referenced
   files missing → `audit`; otherwise `critique`. Recommend two with a
   one-line reason each and the exact thing to type. Run nothing until they
   pick.
2. **First word is a command:** read only that command's reference file,
   then do it. Everything after the command is the target.
3. **A plain request** ("write a README", "improve my docs"): write, create,
   improve, rewrite → `write`. "Too long", "wall of text" → `distill`.
   "Boring", "flat", "make it pop" → `bolder`. "Review", "what's wrong" →
   `critique`. "Check", "broken images" → `audit`. "Before I publish" →
   `polish`.

If `.skill-context/readme.md` exists, read it first: it holds the verified
facts, their sources and the brand assets not to touch.

## Rules for every command

**Truth**
- Every number, version, platform and claim has a source in the repo (code,
  config, changelog, a command you ran). Nothing estimated, nothing invented:
  no satisfaction scores, no "blazing fast" without a measurement, no
  comparison against tools you did not run.
- Say what you did not verify ("tests were not run") instead of implying it.
- Never mark something open source, free or stable unless the repo says so.

**Evidence over decoration**
- **Show the thing.** An app gets a screenshot or short recording of it
  running; a CLI gets its real output in a code block; a library gets a
  minimal example and what it prints. If you can run the project (simulator,
  browser, terminal), capture it. If you cannot, leave a clearly marked
  placeholder path and say so in the report; do not substitute art.
- **Evidence must look finished.** It is the first thing a visitor sees,
  so it is judged as a picture, not only as proof. Plain is not the goal;
  real is. A README can look like a product page as long as every pixel
  comes from the project:
  - plan the first screen, then capture for it: clean frames (status bar
    overridden, no keyboard or spinners, real content loaded), one device,
    full screens, never cropped through an image, card or row of text;
  - for an app, compose the key screens into one hero image (same scale,
    rounded corners, even spacing, neutral background) and give each
    feature its own capture beside its description;
  - a recording goes in the middle of that hero, as the moving screen
    between the stills, never as a second image below it;
  - callout and label text on an image must be readable at the width the
    README shows it (at least 13 px there): size the font for the final
    display width, not the capture's native size;
  - if something on screen must not appear, change what is on screen
    (another view, other data) instead of cropping around it;
  - captions say what the reader is looking at, never how it was captured.
- **Say what the project is.** Product, library, sample, demo or learning
  project, and whether people can install it. A sample presented like a
  product misleads, and a reader who came to install it leaves annoyed.
- **Lead with what the main audience came for.** Users come to see it run;
  developers reading a sample come for how it's built. Whatever that is,
  it is visible, not collapsed. Things a reader will hit (a missing key,
  a test target that doesn't build) are stated where they will hit them,
  with what happens.
- **Look before you deliver. This is not optional.** Render the README as
  GitHub will (a Markdown renderer or a headless browser at about 880 px,
  and at phone width), take a screenshot, and look at it. If the first
  screen would not make a stranger stop, any label is too small to read, a
  diagram is tangled, or a section reads like a wiki page, fix it and
  render again. **What you can see, you fix.** A problem you noticed is
  never handed back as a note in the report; the report lists only what
  needs the user (a key, a decision, a capture you could not make). Say in
  the report that you looked, and what you changed after looking.
- **A diagram must explain something true** about this project's structure
  or data flow that a sentence cannot. When data comes from two or more
  sources, or passes through distinct stages (fetch, parse, store, show),
  draw that flow with the real names from the code: readers expect it and
  a paragraph does it worse. Never add a diagram to meet a count.
- **Diagrams must read at README width.** Mermaid is fine up to about
  eight boxes. Past that, GitHub shrinks it until the labels can't be
  read: draw it as an SVG instead (the `svg` command), with layers as
  bands, labels at least 14 px at the size it is shown, and colours that
  work in light and dark.
- **One image for both themes.** The page follows the reader's GitHub
  theme; a `<picture>` dark source, or a `prefers-color-scheme` rule inside
  an SVG, follows their system instead. When the two differ (GitHub set to
  Light on a Mac in dark mode) the dark image lands on a white page, and a
  transparent dark-mode logo all but vanishes. So ship one file per image:
  either it draws its own opaque background (a card), or every colour on a
  transparent background reaches 3:1 against both white (#ffffff) and
  GitHub dark (#0d1117). Mermaid follows GitHub's theme by itself; give a
  diagram fixed colours (`%%{init: {'theme':'base', ...}}%%`) only when its
  default dark palette turns a box near black. Check with renders: GitHub
  light and dark, with the system the other way.
- **Licence and credit close the page.** State the licence in a sentence
  that says what a reader may do and what they must keep (MIT: use,
  change and ship it, keep the copyright notice; Apache 2.0: the same,
  plus a patent grant, and keep the NOTICE file and mark changed files).
  Name any upstream work the project started from, and its licence. End
  with one creator line ("Created by <name>", linked to their site or
  profile), from the author's git name, manifest or existing README; if
  none is certain, ask. No licence file: recommend one and ask; never
  create or change a licence on your own. Code taken from an
  Apache-licensed or copyleft project keeps that licence; otherwise
  MIT for the fewest conditions, Apache 2.0 when a patent grant and a
  credit that travels with every copy matter.
- **An architecture diagram is a map, not a chain of boxes.** Group the
  types by layer or module (UI, state, domain, data, external services),
  one box per real type, and label each arrow with what crosses it (JSON,
  HTML, a model type, a URL). Show the seams: the protocols and what
  replaces them in tests. A reader should be able to find any file from it.
- **Tests are part of the project.** Say what the tests cover, how to run
  them, and what happened when you ran them (counts passed and failed, or
  the build error). Never skip running them when the toolchain is there.
  No tests is a fact worth one line too.
- **Fact badges are information.** One flat row (`style=flat`) of facts
  from the manifest: platform and minimum version, language and version,
  UI framework, data source, license, CI status. Include it whenever there
  are two or more such facts. Never invent a badge value.
- **Every feature in the code gets its place.** List what the project does
  from the code, not only what your run showed. Say how a notable feature
  works in one line (the library, the trick). A feature that did not work
  in your run stays in the list, marked "not working today", with the
  reason in Limits.
- **Banned:** generated gradient banners (capsule-render and similar),
  badge rows used as navigation (for-the-badge buttons), emoji in section
  headings, decorative dividers, "journey" diagrams with scores,
  animated SVGs that only decorate, checklists of ✅ against unnamed
  alternatives.

**Economy**
- One fact, one place. A number appears once; install steps appear once.
- Lead with the three questions above; put reference material (full config,
  architecture, API) below, in `<details>` when long.
- **Features are cards, not table rows.** With four or more features, use
  an HTML table of two columns with `valign="top"`, and put blockquote
  cards in the cells (`> **icon Title**`, a blank `>` line, then two or
  three lines on what it does and how). Group related features in the same
  cell, and let a feature with a capture span the full width with the
  capture beside its text. One emoji per card title is fine when it names
  the feature (search, trending, play); never in section headings. A
  plain grid of one-line cells reads as a spec sheet. **Use one column
  when a card holds a code block, a diff or an image**: in two columns
  they push the table past the page and the right-hand cards are cut off.
- **The README describes the project, not your session.** Sort every
  problem you hit: if anyone who clones or runs the project would hit it
  too (a test target that doesn't compile, a feature that shows nothing),
  it goes in Limits, stated plainly with what happens. If it came from
  your run only (simulator quirks, a capture that failed, your machine's
  setup), it goes in your report to the user. Security weaknesses (a key
  in the code, a relaxed network policy) never go in the README; report
  them to the user.
- Write for the reader of this repo: users of an app, developers of a
  library. Short sentences, no hype words, no "seamless", "powerful",
  "lightning".

**Existing content**
- Improving a README never loses a fact, code block or link. Keep what
  works; change only what fails the rules above.
- **"Works" is judged on today's render**, at desktop and phone width,
  against the rules above, not by whether a section already has a visual.
  A section whose visible part is a wall, a stack of folds or a numbers
  table with no chart fails, however it looked before.
- Never modify existing logos, hero images or brand SVGs. New assets get
  new files. **An existing image that fails** (unreadable at phone width,
  numbers the repo has since superseded, showing something that no longer
  exists) **is replaced by a new file**; the old file stays on disk,
  unreferenced or kept where it still serves. This needs no decision from
  the user, even for the hero: draw or capture the new file from the
  project's own data, point the README at it, and name the swap in the
  report. Never list a failing image under "Needs you".

**Files**
- Every file the README references exists on disk. SVGs are valid XML with
  no emoji or `&nbsp;` (`xmllint --noout`). Every image has alt text.
- Run `scripts/audit.py README.md` before delivering; fix every error.

## Working economically

- Read the repo once (`init`, or its steps inline). Do not re-read files.
- Make independent calls together in one turn: the command file and the
  repo's key files in one read, README and assets in one write.
- Build and capture once. Re-render only after a fix.
- When something only the user can supply is missing (a demo GIF, a
  hosted URL), do not stop: write the README with a marked placeholder and
  list it under "Needs you" in the report.

## Output

1. `README.md`, saved.
2. Every asset it references, saved alongside.
3. A short report: what the README now shows, which facts came from where,
   what was not verified, and "Needs you" items.
