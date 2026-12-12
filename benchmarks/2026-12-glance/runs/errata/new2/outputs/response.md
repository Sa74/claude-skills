I rebuilt `work/README.md` in place. The skill's audit (`scripts/audit.py README.md`) now reports 0 findings. Before, it reported two warnings: more than four folded blocks in a row, and a Benchmarks section with 677 words of prose.

**What a returning visitor sees first now**
- Under the title there is one plain sentence on what the repo is: skills for agents that read the Agent Skills format. Next come the fact badges, then the existing "errata sheet" hero.
- Install sits directly under the hero. Before, two paragraphs of history came first.
- The origin story moved to the top of "The skills". The December rename paragraph is folded into a summary titled "Renamed in December 2026".

**Other changes**
- **Commands:** five folded blocks in a row are now one fold, "Every command, by skill". The five `#…-commands` anchors that the cards link to are kept inside it. The usage examples stay visible.
- **Benchmarks:** the section opens with two charts and one line under each. The old chart (`assets/benchmarks-light.svg` and `assets/benchmarks-dark.svg`) had bars that only appeared through an animation, so they rendered empty in my static render. I replaced it with static copies, `assets/benchmarks-checks-light.svg` and `assets/benchmarks-checks-dark.svg`, with the same numbers. The old files stay on disk, unreferenced.
- **New chart:** `assets/benchmarks-commands-light.svg` and `assets/benchmarks-commands-dark.svg` replace four score tables as the visible part of the section. Each cell is a with/without score, shaded where the skill was ahead or behind. Every score comes from the existing tables, including the three `break build` runs.
- **Folded prose:** the December write-up and all the per-command tables, including token counts, moved unchanged into one fold. No fact, code block or link was removed.
- **Tests:** a new short "Tests" section. I ran `python3 tests/run.py`: 78 fixture runs, 0 failures.

**Looking at it:** I rendered the README with marked in headless Chrome at 880 px and at 390 px, and viewed the screenshots. I fixed two things after looking: the bottom row of the new chart was clipped, and the old chart's bars were empty. The 390 px render was cramped by my own page styling, and Mermaid did not render in my preview.

**Not verified**
- The README text is unchanged beyond reordering and folding.
- At phone width the 760 px SVGs (the sheet and all three charts) scale down to roughly half size. Their labels will be small on a phone.
- I did not capture a recording. This repo is text and data, so the evidence is the sheet and the charts.

**Needs you:** nothing.
