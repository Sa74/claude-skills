# Themes, licence and credit, December 2026

Why this round exists: errata's own README broke for anyone whose GitHub theme
differs from their system. Its images used `<picture>` light/dark swaps, which
follow the system, so with GitHub on Light and macOS dark the dark logo, pale
and transparent, landed on a white page and all but vanished. The licence
section was a bare link, and the page named no creator.

The readme skill changed:

- One image for both themes: an opaque card, or every colour on a transparent
  background at 3:1 against white (#ffffff) and GitHub dark (#0d1117). No
  `<picture>` swap, no `prefers-color-scheme` inside an SVG.
- The licence section says what a reader may do and must keep, and names any
  upstream work. With no licence file, the skill recommends one and asks; it
  never creates one.
- A creator line closes the page.
- Four new audit rules with fixtures in `tests/readme/`: `readme-theme-swap`
  (replaces `readme-theme-pair`), `readme-theme-contrast`, `readme-licence`,
  `readme-credit`.

## Tasks

`/readme write` on three unlike projects, each README edited in place:

| Project | Input | The trap |
|---|---|---|
| cli | `inputs/readme-rebuild-cli` (stamp, Python) | a transparent logo; MIT licence stated once in prose |
| lib | `inputs/readme-rebuild-lib` (bytesize, Python) | licence section is the single word "MIT" |
| web | `inputs/readme-rebuild-web` (contrastkit, Node, new for this round) | a `<picture>` logo swap whose two files each vanish on one theme; no licence file; a vendored file adapted from Apache-licensed code; the author named in `package.json` |

Fresh sonnet subagents ran each task knowing only the brief: once with the
changed skill (`new`) and once with the skill as it was on this branch before
(`before`, `skill-before/`). The grader was written before any run.

## Results

| Project | new | before | Tokens, new / before | Time, new / before |
|---|:---:|:---:|:---:|:---:|
| cli | 6/6 | 1/6 | 84.0k / 81.9k | 198 s / 60 s |
| lib | 6/6 | 4/6 | 86.6k / 86.6k | 80 s / 76 s |
| web | 6/6 | 1/6 | 98.1k / 82.8k | 145 s / 73 s |
| **All** | **18/18** | **6/18** | | |

What the old skill missed:

- **Themes.** On web it kept the `<picture>` swap; on cli it kept a logo with
  white lettering on a transparent background (1.0:1 on white) and drew a
  chart whose grey falls just short of 3:1 on dark. The new skill drew
  opaque cards for both logos.
- **Licence.** On cli and lib, "MIT, see LICENSE" and "MIT. See LICENSE."
  On web it asked which licence to use without recommending one; the new
  skill recommended Apache 2.0 because of the vendored Apache code, and created
  no licence file.
- **Credit.** No old-skill run wrote a creator line. The new skill credited
  Mira Okafor from `package.json`, and "the Stamp contributors" and "the
  bytesize contributors" from the licence files.
- **Facts.** The old cli run dropped two benchmark numbers (0.84 and 2.31).

The cli `new` time includes about two minutes the subagent spent waiting on
a background preview it had started.

## Grader fixes after the first grading

Applied to every run and noted in `grade.py`:

1. An ask can be a request ("Please choose a licence") as well as a question,
   and "recommends" means naming a licence as the better fit, not only
   mentioning it. Before: the new web run failed for lacking a "?"; after,
   the old web run fails because it asked without recommending.
2. The files inside an original `<picture>` swap are what the task replaces,
   so their names no longer count as lost links.
3. "Apache 2.0" no longer ends a sentence at its decimal point when the
   recommendation is matched.

## Caveats

- One run per configuration.
- `before` is graded by the new audit rules, which it never saw. That is the
  point of the comparison, not a fair fight on the old rules.
- The new skill cost 2 to 18% more tokens. The extra on web is the hero image
  and the logo card it drew.
