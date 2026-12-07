# Benchmark, December 2026

Fifteen tasks, three for each skill. Each task ran twice, from the same
inputs and the same model: once with the skill loaded, once without it.
Everything the runs produced is here, along with the grader that scored them.

## Results

| Skill | With skill | Without | Tasks |
|:--|:--:|:--:|:--|
| apple | 27/27 | 25/27 | review, build, shape |
| l10n | 35/35 | 34/35 | translate, review, variants |
| readme | 32/32 | 27/32 | audit, write, critique |
| break | 22/22 | 17/22 | pitch, build, check |
| release | 16/17 → 17/17 | 17/17 | notes, bump, preflight |
| **All** | **132/133 → 133/133** | **120/133** | |

The release skill lost one check in the first run. `/release notes` filed a
breaking change (settings moving to a new folder) under "Improved" and
suggested 1.4.0, while `/release bump` on the same repo said 2.0.0. The skill
now has a `### Changed` group for anything users must know about, and any
commit marked breaking defaults to a major bump. The three release tasks were
run again with the fixed skill (`iteration-2/`); the runs without the skill
were not repeated, since nothing changed for them.

Cost: with the skill, a run averaged about 82k tokens and 47 s. Without it,
about 68k tokens and 29 s. Reading the skill's files accounts for most of the
difference.

## Where the skill made the difference

| Task | With | Without | What the run without the skill missed |
|:--|:--:|:--:|:--|
| break-pitch | 8/8 | 5/8 | One concept instead of a choice; two claims not in the facts |
| break-build | 6/6 | 4/6 | A scrolling article with six section headings; three-sentence paragraphs |
| readme-write | 11/11 | 9/11 | No SVG; the current version missing |
| readme-critique | 9/9 | 7/9 | No score; no line references |
| apple-build | 10/10 | 8/10 | Undocumented public API; a force unwrap in the tests |
| l10n-translate | 10/10 | 9/10 | One Castilian string used the informal tú |
| readme-audit | 12/12 | 11/12 | Did not flag the plain bullet list of features |

Both runs passed every check on l10n-review, l10n-variants, apple-shape,
break-check, release-bump and release-preflight. The model without the skill
already handles those well.

## How it was run

- **Model:** every run was a fresh Claude Sonnet 5.5 subagent with no
  memory of the others. The run with the skill was told to read the skill's
  `SKILL.md` and follow it. The run without it was told not to read any skill.
  Prompts are in `tasks.json`: the run with the skill got the slash command,
  the run without it got the same request in plain words.
- **Inputs:** written for this benchmark with planted problems (`inputs/`).
  The release tasks build a throwaway git repo with
  `inputs/release/make-repo.sh <dir> clean|dirty`; the repos themselves are not
  committed.
- **Grading:** `grade.py` checks each run with scripts: building and testing
  the Swift package, running the skills' own `audit.py`, matching findings
  against the answer keys in `keys/`, and confirming the release repos were
  left untouched. The checks were written from the task briefs before any
  output was read.
- **Judgement calls:** break-pitch has no script answer. Both responses went
  to a separate Claude Opus 5.5 judge with the labels shuffled and anything
  naming the skill removed (`blind/`, mapping in `blind-map.json`). It
  preferred the run with the skill on break-pitch and on break-check.
- **Grader fixes:** after reading the outputs, seven checks turned out to
  fail correct work (facts drawn by JavaScript, example dates, chapter
  numbers, and similar). Each fix was applied to both runs. They are listed
  in the notes in `iteration-1/benchmark.json`.

## Limits

- One run per task and setup. A single result per task is an observation,
  not a rate; a second run could go the other way on close tasks.
- The tasks are small and the inputs were written by the skills' author.
- Local file paths in the outputs are replaced with `<bench>` and `<repo>`.

## Reproduce

```bash
python3 grade.py                      # grades iteration-1
ITER=iteration-2 python3 grade.py release-notes release-bump release-preflight
```

`apple-build` needs Swift 6 to build and test the package. The release checks
need the throwaway repos: recreate one with `make-repo.sh` into
`<iteration>/<task>/<config>/work` before grading.
