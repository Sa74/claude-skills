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
- **Look before you deliver.** Render the README as GitHub will and look at
  the render. If the first screen would not make a stranger stop, or reads
  like a wiki page, it is not done.
- **A diagram must explain something true** about this project's structure
  or data flow that a sentence cannot. When data comes from two or more
  sources, or passes through distinct stages (fetch, parse, store, show),
  draw that flow with the real names from the code: readers expect it and
  a paragraph does it worse. Never add a diagram to meet a count.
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
  plain grid of one-line cells reads as a spec sheet.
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
- Never modify existing logos, hero images or brand SVGs. New assets get
  new files.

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
