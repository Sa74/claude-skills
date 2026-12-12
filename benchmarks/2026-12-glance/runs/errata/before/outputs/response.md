I rebuilt `work/README.md` in place. No new assets were needed, and I did not touch the existing brand assets or images.

**What changed**
- The first screen is now the title, one sentence on what the project is and which tools it is for, then the Errata sheet and the badge row. The original had two paragraphs before the Install section. They are now one short paragraph after the badges, and the explanation of what a skill is sits there too.
- The skill cards are now a two-column grid. `break` spans the full width with its Ringside capture, and `release dashboard` sits under `release`. The cards were a single stack of blockquotes before.
- The December 2026 rename paragraph is folded under "Renamed in December 2026".
- In Benchmarks, the chart and its one-line caption stay visible. The December prose and the five per-command tables are folded under one summary. "Read before quoting these numbers" is still there.
- I added two sections. Tests: 72 fixture runs, 0 failures, plus the README audit with 0 findings, and what the tests cover folded below. Limits: a four-row table of what a reader should know before quoting the numbers.
- The Commands tables, Before and after, tuning loop, timeline and licence are unchanged. No fact, code block or link was removed.

**Checks**
- `python3 tests/run.py` gave 72 fixture runs, 0 failures.
- `skill/readme/scripts/audit.py work/README.md` gave 0 findings on all 12 rules.
- I rendered the README with `marked` in headless Chrome at about 900 px and looked at the first screen and the card grid. After looking, I made the preview wrap code blocks so the diff cards read properly. The README itself needed no change after the render.

**Not verified**
- Rendering was `marked` plus Chrome, not GitHub itself. HTML tables with blockquote cards and the nested `<details>` should behave the same, but I haven't seen them on GitHub.
- The "listed on skills.sh" badge and link are carried over from the original; I did not check them.
- The benchmark numbers come from the existing README and were not re-run.

**Needs you**
- Nothing is missing, but there is no recording of a skill running. This is a repo of skills with no UI, so I used the existing Errata sheet and the Ringside capture as the proof.

**Limits, for your information**
- The tests cover the audit scripts of `apple`, `l10n` and `readme`. `break` has no fixtures, and the Tests section says so by naming only those three.
