# README re-run, December 2026

The eight README jobs from `2026-12-commands` (init, svg, distill, bolder,
polish) and `2026-12-lean` (audit, write, critique), run again with the
readme skill after its fact-badge, every-feature and data-flow changes.

Only the with-skill side was run. The without-skill runs are reused from
those rounds, as the lean cuts did.

| Job | With (new) | With (before) | Without |
|---|---|---|---|
| audit | 11/11 | 11/11 | 11/11 |
| write | 10/11 | 10/11 | 9/11 |
| critique | 9/9 | 8/9 | 6/9 |
| init | 7/7 | 7/7 | 6/7 |
| svg | 7/7 | 6/7 | 7/7 |
| distill | 5/6 | 6/6 | 6/6 |
| bolder | 7/7 | 7/7 | 7/7 |
| polish | 7/7 | 7/7 | 7/7 |
| **all** | **63/65** | 62/65 | 59/65 |

Per job on average: with the new skill 73k tokens and 29 s; with the
skill before, 76k and 48 s; without, 71k and 39 s.

- `skill/readme` is the skill exactly as these runs read it.
- Each run folder holds `TASK.md`, `work/`, `outputs/`, `timing.json`
  and `grading.json`.
- Graded with the graders of each round:
  `RUNS=<this folder>/commands SKILLS=<this folder>/skill python3 ../2026-12-commands/grade.py readme-init …`
  and the same for `lean` with `../2026-12-lean/grade.py`.
- `2026-12-commands/grade.py` now also counts a numbered question
  followed by a bracketed proposed answer. Applied to both sides; the
  without-skill score for init stays 6/7.
- Misses: distill cut 72 lines to 51 (29%, the check asks for 30%);
  write still states the wrong current version.
