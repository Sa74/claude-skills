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
- **A diagram must explain something true** about this project's structure
  or data flow that a sentence cannot. One is usually enough. Never add a
  diagram to meet a count.
- **Banned:** generated gradient banners (capsule-render and similar),
  badge rows used as navigation, emoji in headings, decorative dividers,
  "journey" diagrams with scores, animated SVGs that only decorate,
  checklists of ✅ against unnamed alternatives. Status badges (CI, version,
  license) are fine in one quiet row when they are real.

**Economy**
- One fact, one place. A number appears once; install steps appear once.
- Lead with the three questions above; put reference material (full config,
  architecture, API) below, in `<details>` when long.
- Plain Markdown headings and lists are fine. A bullet list of features is
  fine when each bullet is a concrete capability.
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
