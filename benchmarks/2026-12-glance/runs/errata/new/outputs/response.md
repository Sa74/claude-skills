I rebuilt `work/README.md` in place. `readme-audit` reports 0 findings across its 15 rules, and the new SVGs pass `xmllint`. The old README had two audit warnings, a wall of benchmark prose and a stack of folded blocks.

**What is different on the first screen.** The two paragraphs and the long two-step Install block between the hero and the first skill card are gone. Under the hero and badges there is now one block of three copy-paste `npx skills add` lines. The "open source (MIT)" line sits above the hero, and an audit-scripts Python 3.9+ badge joins the row. The December rename paragraph is folded.

**What else changed**
- **Skill cards:** they are now a two-column HTML table of cards, with `break` (its capture) full width. `release dashboard` moved into the `release` card.
- **Commands:** the five command folds became one fold, "All 38 commands". The `#…-commands` anchors are kept inside it.
- **Benchmarks:**
  - The pass-count chart now sits first and is static. The old one drew its bars with an animation and showed empty bars in a static render. The new `checks-light.svg` and `checks-dark.svg` are redrawn from the same numbers at 13 px or larger.
  - A new chart, `commands-light.svg` and `commands-dark.svg`, shows checks missed per command with and without the skill. It replaces the run of per-command tables, which are folded under "Scores and tokens for every command".
- **Before and after:** the `break` captures now lead the section. The Tamil table is folded.
- **Tuning loop:** `loop.svg` was replaced by a static `tuning-loop.svg` with 13 px or larger labels, and the old file stays on disk.
- **New sections:** Tests, with the result of my run, and Limits, as a short table.
- **Kept:** every fact, code block and link from the old README. I checked every old line against the new file, and everything missing was an intended change.

**Decisions for you**
- **`break` per-command table:** the old table (pitch 7/8 against 8/8, style 7/7 and so on) contradicted its own paragraph ("36 of 38 with the skill, 26 without") and `benchmarks/2026-12-commands/README.md`. I replaced the scores with the ones in that README. I also dropped the per-command token column for `break`, because I found no source for it, and added the average from that README (about 92k tokens and 89 s with the skill, 76k and 34 s without). Say if you want the old column back.
- **Re-run line:** I added one line linking `benchmarks/2026-12-readme-rerun` (63 of 65 checks, from that folder's README), which the README never mentioned.

**Tests.** `python3 tests/run.py` gives 72 fixture runs and 8 failures. The three `readme` rules `readme-fold-stack`, `readme-table-chart` and `readme-wall` have no fixture folders under `tests/readme/`, so the runner exits with status 1. The workflow `audit-scripts.yml` runs it on every pull request, so its fixture step will fail. I did not touch `tests/`. The README states this under Tests and Limits.

**Not verified.** I did not re-run the benchmarks. All the numbers come from the repo's benchmark READMEs, and I checked that the chart sums match them (121 of 124 with the skill, 110 without).

**I looked at the render.** I rendered it in headless Chrome at 880 px and at 390 px in a frame, with Markdown converted by `marked`. After looking I fixed the invisible bars in the old chart, the 11 to 12 px labels in the old charts and loop, the "Before and after" wall of prose, and the fold stacks. The Mermaid timeline was not rendered in my preview, because GitHub draws it and I didn't. I left it unchanged.

**Needs you**
- **Hero image:** `assets/errata-light.svg` and `errata-dark.svg` are unreadable at phone width, and the footnote is 10 px. I left them alone as the existing hero. A phone-width variant needs a decision from you.
- **Phone width:** the two-column cards and the 760 px charts are cramped there. The card layout is required by the skill, so I left it.
- **Missing fixtures:** the three `readme` fixture folders above are yours to add.
