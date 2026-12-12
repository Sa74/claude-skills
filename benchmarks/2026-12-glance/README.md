# Glance re-run, December 2026

Why this round exists: on 12 December the readme skill rebuilt this repo's own README by folding its prose into `<details>`. The benchmarks became a stack of eight folds, nothing new was there to look at, and an image that was hard to read on a phone was only mentioned in the report. The skill changed:

- Folding hides detail but doesn't make a section glanceable. A stack of folds, or a numbers table with no chart, is still a wall; the point gets a chart or a capture.
- "Works" is judged on today's render, at desktop and phone width. An existing image that fails gets a new file, the hero included, with no question to the user; the old file stays.
- What you see when you look gets fixed. The report lists only what needs the user.
- Feature cards use one column when a card holds code, a diff or an image. In two columns they push the table past the page.
- New audit rules: `readme-fold-stack`, `readme-table-chart` and `readme-wall`, with fixtures under `tests/readme/`.

## Tasks

Three projects, each with an existing README to rebuild (`/readme write`, edit in place):

| Project | Input | What is wrong with its README |
|---|---|---|
| errata | this repo at `6d003c1` | prose walls in Benchmarks, five closed folds in a row |
| cli | `inputs/readme-rebuild-cli` (stamp) | no visual at all, install in three places |
| lib | `inputs/readme-rebuild-lib` (bytesize, new for this round) | intro and usage walls, a numbers table with no chart, six folds in a row |

Fresh sonnet subagents ran each task knowing only the brief: once with the changed skill (`new`, as it was in `skill-new/`) and once with the skill on `main` before the change (`before`, `skill-before/`). For errata, each run saw the repo with its own version of the skill inside it. A second errata run (`new2`, `skill-new2/`) followed after the hero rule was added.

## Results

`grade.py` runs six checks, the same for every run: audit errors, the three new rules, visible prose cut, and every number and link of the original kept.

| Project | new | before | Tokens, new / before | Time, new / before |
|---|:---:|:---:|:---:|:---:|
| errata | 5/6 | 5/6 | 167k / 107k | 509 s / 131 s |
| errata, second run (`new2`) | 5/6 | | 127k | 376 s |
| cli | 6/6 | 6/6 | 82k / 83k | 127 s / 75 s |
| lib | 6/6 | 5/6 | 91k / 86k | 330 s / 102 s |

A blind judge (a fresh subagent shown the renders as A, B and C) scored first screen, glance and craft out of 10 and ranked the changed skill's README first every time:

| Project | new | new2 | before | original |
|---|:---:|:---:|:---:|:---:|
| errata, first judging | 7 · 9 · 8 | | 6 · 6 · 5 | 6 · 6 · 7 |
| errata, second judging | 8 · 7 · 6 | 7 · 8 · 8 | | 7 · 5 · 7 |
| cli | 9 · 9 · 8 | | 8 · 7 · 8 | 3 · 3 · 6 |
| lib | 9 · 9 · 8 | | 8 · 7 · 7 | 3 · 3 · 6 |

The judges' verdicts and keys: `judge-verdict.json` with `judge-key.json`, and `judge-errata-rerun-verdict.json` with `judge-errata-rerun-key.json`.

## What each run missed

- **errata, before:** a fold stack. It added no assets. This repeats the 12 December rebuild.
- **errata, new:**
  - It dropped the `break` per-command token column, saying it had no source for it.
  - Its two-column skill cards are cut off at the right edge. That's why the card rule now says one column.
  - It left the hero as it was and listed it under "Needs you".
- **errata, new2:** after the hero rule, it kept every number. Its only miss: it replaced the pass-count chart, whose bars start at width 0 and appear only through an animation, so they are empty wherever the animation doesn't run. It kept the hero and didn't call it failing.
- **lib, before:** the timings table had no chart beside it.
- **cli:** doesn't separate the two skills.
- **Stale facts carried over:**
  - Every errata run kept this repo's out-of-date `break` per-command scores, which disagree with `2026-12-commands/README.md`. The first `new` run noticed and fixed them.
  - Every errata run said "Twelve checks" for an audit that now has fifteen. The README now in this repo has both corrected, by hand, from the recorded runs.

## Dropped after the runs

The grader had a seventh check, "a new local image at the top". Every errata run failed it, because the hero (the errata sheet) stayed. The judges scored errata's first screens between 6 and 8 whether the hero was kept or not, and no version replaced it. A strong hero should stay, so the check and its rule ("a rebuild changes what a returning visitor sees first") were removed, and every run was re-graded without it.

## Caveats

- One run per configuration; no error bars.
- The first errata input had the new rules but not their fixture folders. So the first `new` run wrote a Tests section claiming a fixture failure that the real repo does not have. The `new2` input includes them.
- The first judging cropped errata's first screens from the middle of the page (`sips` crops around the centre). The judge scored them from the top of the full screenshots instead; the second judging rendered the first screen directly.
- One grader fix after the first grading applies to both sides: a number no longer swallows a trailing comma (`1536,` from code).
- Cost: the changed skill took about 20% more tokens and about three times as long, mostly drawing and rendering new images.

Grade a run: `python3 grade.py <input-dir> <work-dir>`.
