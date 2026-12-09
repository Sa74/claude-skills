# Benchmark, December 2026: the lean pass

The [December benchmark](../2026-12/README.md) showed the skills improve the
work, but at a price: about 14k more tokens and 18 s more per task. This round
asked whether the skills could cost less without doing worse. Every skill was
cut in three passes, and the same fifteen tasks were run again after each cut.
Six jobs on a real app were run alongside them.

## Results

**December tasks**, 14 tasks scored by script, 124 checks:

| | Checks, with skill | Checks, without | Tokens, with | Tokens, without | Time, with | Time, without |
|:--|:--:|:--:|--:|--:|--:|--:|
| Before this round | 132/133 * | 120/133 * | 82k | 68k | 47 s | 29 s |
| Cut 1 | 121/124 | 114/124 | 78.3k | 68.0k | 35.3 s | 23.5 s |
| Cut 2 | 120/124 | 110/124 | 75.2k | 68.0k | 30.5 s | 21.5 s |
| Cut 3 | 121/124 | 110/124 | 75.0k | 68.0k | 29.9 s | 21.5 s |

\* The earlier round had 133 checks; this one has 124 (see "Checks that
changed"). The numbers are not directly comparable, but the direction is.

The skill's overhead fell from +14k tokens and +18 s per task to +7k tokens
and +8 s. Quality held: the skill still passes 7 to 11 more checks than the
same model without it.

**A real app**, six jobs on Ringside, a small SwiftUI app by the skills'
author (data from TMDB). Five jobs are scored by script, 26 checks:

| | Checks, with skill | Checks, without | Tokens, with | Tokens, without |
|:--|:--:|:--:|--:|--:|
| Cut 1 | 26/26 | 24/26 | 111k | 83k |
| Cut 3 | 26/26 | 23/26 | 105k | 82k |

Time is left out of this table. These jobs build and run the app in a
simulator, and the same run without the skill took 179 s in one cut and 111 s
in the next.

## Where the skill made the difference

| Task | With | Without | What the run without the skill missed |
|:--|:--:|:--:|:--|
| l10n-translate | 10/10 | 6/10 | Spelled "Hz" out in Tamil script; no Spanish `many` plural; informal *tú* ("Asegúrate") |
| readme-critique | 8/9 | 6/9 | No score, no ranking, no line references |
| apple-modernize (app) | 5/5 | 3/5 | Left the view model and the search handler on `ObservableObject` or Combine |
| break-build | 5/6 | 4/6 | Three-sentence paragraphs and five section headings: a scrolling article |
| readme-write (app) | 6/6 | 5/6 | No screenshot of the app |
| apple-review, apple-build | 10/10 | 9/10 | Undocumented public API: not flagged in review, left in the build |

Both runs passed every check on apple-shape, l10n-review, l10n-variants,
readme-audit and release-preflight.

One check went the other way in cut 2: release-bump with the skill scored
3/4 against 4/4 without. It did not list the internal commits it left out of
the count; it had in cut 1. The `bump` output had no line for them, so
listing them was luck. Cut 3 added one, and two fresh runs both scored 4/4.

## The cost gate

The target was: with the skill, no more than 10% more tokens and 10% more
time than without it, on every task. In the final cut:

- **Tokens:** 9 of 15 tasks pass. The overhead averages +10.2%. The l10n
  review and translate tasks stay at +17% and +21%. Most of that is the
  Tamil glossary tables, which cost many tokens because Tamil script does,
  and which are the reason the Tamil comes out right. They were kept.
- **Time:** 3 of 15 tasks pass. Most tasks take 15 to 25 s without the
  skill, so 10% is about two seconds. A run with the skill makes about 6.7
  tool calls against 3.5 without it (read the skill, read one reference, run
  the audit script), and each call costs more than two seconds. The time
  gate can't be met on tasks this short, and it was not chased further.
  Tokens and checks are the measures that matter here.

## What each cut changed

**Cut 1**
- **readme:** rewritten. It no longer adds banners, badge rows, emoji
  headings or journey diagrams. It leads with what the project does and shows
  the real thing (a screenshot or real output). A new `readme-decoration`
  audit rule flags the old decoration.
- **apple:** the audit found force unwraps but missed crash paths such as
  `try!` and `fatalError` in normal code paths. It now catches them.
- **l10n:** a "Fit the app" section. Read what the app is about and where
  each string renders, keep short labels within a length budget (+30% for
  German and Spanish, +60% for Tamil), and look at the result on screen. A
  new `l10n-length` audit rule checks the budget.
- **break:** build steps added.
- **every skill:** a "Working economically" section.

**Cut 2**
- **l10n:** SKILL.md went from 22 KB to 7.9 KB. Language rules moved to one
  file per language (`references/languages/`). Long examples moved to
  `references/practice.md`. Locale codes are now written exactly as the user
  names them; asked for `es`, one run had written `es-ES`.
- **apple:**
  - The long references are searched with `grep` and read one section at a
    time, never whole.
  - A new `apple-ats-disabled` rule flags `NSAllowsArbitraryLoads`. The app
    review with the skill had missed it.
- **release:**
  - Ship steps 6 to 10 moved to `references/ship.md`, read only for a
    release (12.4 KB to 9.3 KB).
  - `notes` must name the version the notes point to; one run gave none.
- **every skill:** make independent calls together in one turn.

**Cut 3**
- **apple:** `modernize` treats a Combine pipeline on `$property` as
  something to replace: it stops working under `@Observable`, so a debounce
  becomes a cancellable `Task`. One run with the skill had kept a Combine
  subject fed from `didSet`.
- **l10n:**
  - Exact paths for everything a job reads, in one call.
  - Tamil reads only the Tamil tables of the glossary.
  - Don't read SKILL.md again.
- **release:** `bump` output has a "Not counted" line for internal commits
  (refactor, chore, docs), filled every time, so the user can check the
  count. One cut 2 run had left them out.

Only the affected runs were repeated for cut 3, all with the skill: l10n
translate, review and variants, release-bump (twice; the table counts the
first), and the app's modernize job. Their runs
without the skill are the cut 2 ones, since nothing changed for them.

**break, run again (9 December)**
- `cut4-break/` holds `break-build` and `break-check` run again, with and
  without the skill, after the changes described in
  [the per-command benchmark](../2026-12-commands/README.md#break-run-again-on-9-december).
  build: 7/7 with, 5/7 without. check: 8/8 with, 7/8 without. break-build
  was run a second time after the ten-seconds and words rules were added;
  the folder holds that run, with the same scores.
- `grade.py` gained a card-grid check on break-build and two text fixes on
  9 December. Cuts 1 to 3 keep the grades published above; running
  `grade.py` on them now gives slightly different break-build numbers.

## Checks that changed

- **readme-write:** "at least one SVG created" was replaced by "no
  decoration". Another check was replaced by "says what it does within 400
  characters of the top". The earlier checks rewarded the decoration this
  round removes.
- **readme-audit:** the planted plain feature list is no longer a problem to
  find, since the rewritten skill doesn't treat a plain list as one.
- **break-pitch** has no script check. It was not judged this round.

## How it was run

- **Model:** every run was a fresh Claude Sonnet 5.5 subagent with no memory
  of the others.
  - The run with the skill was told to read the skill's `SKILL.md` and
    follow it. The run without it was told not to read any skill.
  - Prompts are in `tasks.json`. The run with the skill got the slash
    command; the run without it got the same request in plain words.
- **Inputs:** the same planted inputs as the earlier round (`inputs/`).
- **The app jobs:**
  - apple review and modernize, l10n translate, readme write, release notes,
    and break build.
  - Each run worked on its own copy of the app, with its API key removed,
    and built into its own derived-data folder.
  - The modernize job with the skill asks before raising the minimum iOS
    version. It got one scripted reply ("yes, move to iOS 17"). Both turns
    count in its cost.
- **Grading:** `grade.py` scores the December tasks by script, as before.
  `cost.py` applies the 10% gate. Tokens, time and tool calls come from each
  subagent's completion report.

## Limits

- One run per task and setup in each cut. A single result is an observation,
  not a rate; the runs without the skill moved by up to 4 checks between cuts
  with nothing changed for them.
- The December tasks are small and their inputs were written by the skills'
  author. The app is real but small.
- Times include the machine's load at the moment. Compare them within a cut,
  not across cuts.
- The app's outputs are not published here, since they quote its code. The
  December outputs are: `cut1/`, `cut2/` and `cut3/`, one folder per task
  and setup, with `outputs/`, `grading.json` and `timing.json`. Local paths
  are replaced with `<bench>` and `<repo>`; the Swift build folders are left
  out. `cut1/l10n-translate/with_skill-run1/` is the first cut 1 run that
  wrote `es-ES`; it was re-run after the locale rule was added.

## Reproduce

```bash
RUNS=cut2 python3 cost.py     # the cost gate for cut 2
RUNS=cut1 python3 cost.py
```

`cost.py` reads only `timing.json`, so it runs on the published folders.
`grade.py` re-grades from the run folders, which also need the inputs each run
worked on: copy `inputs/<task>` into `<cut>/<task>/<setup>/work`, and for the
release tasks build the repo with `inputs/release/make-repo.sh`. `apple-build`
needs Swift 6. `cut3/` holds only the runs with the skill; pair it with the
`without_skill/` folders from `cut2/`. Paths to the skills default to
`../../skills`; set `SKILLS` to point elsewhere.
