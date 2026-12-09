I've written the shorter README to `outputs/README.md`. I didn't change `work/README.md`, so copy the new file over it when you're happy with it.

Lines: 72 → 47. Facts: 19 of 19 kept. Collapsed: none. Even the longest part, the `--help` block, is only 11 lines, so nothing needed a `<details>` fold.

**What changed**
- **One install section instead of three.** `pipx install stamp` used to appear under Installation, Getting started and "Installing again". Now it appears once.
- **The version, Python requirement and licence each appear once.** Before, they were repeated in "Why stamp?" and in Licence.
- **"Options explained" is gone.** It repeated what the `--help` block already says (strftime, the `%H:%M:%S` default, UTC, delta). The one new fact in it, that `--delta` is useful for finding slow steps, is now a single line under the help block. The help block itself is kept word for word.
- **The intro is now two sentences.** It used to take a paragraph plus the "Why stamp?" section. It still says what stamp does and why it helps when reading logs.
- **"stamp is fast. That means stamp is fast." is replaced by the measurement and where it came from.** The 0.84 s vs 2.31 s comparison now gives the test conditions and links to `bench/results.txt`. That file shows 80-character lines piped from a file, on an M3 MacBook Air, on 2026-11-21.
- **Cut as filler, with no fact lost:** "We built stamp because we wanted something simple. stamp is simple." and the thank-you lines under Contributing.
- **Two links added:** one to `CHANGELOG.md` next to the version, and one to `LICENSE`.

**Checks:** `scripts/audit.py` passes all 12 rules. I ran it on a copy of `work/` with the new README in place, so the links resolve.

**Not verified**
- I didn't run stamp, the tests or the benchmark.
- `bench/results.txt` says the numbers came from `python3 bench/run.py`, but that script isn't in the repo. Nobody can rerun the benchmark until it's added.
- `tests/test_cli.py` has 12 tests, and every one is just `assert True`. They test nothing. The README makes no claims about tests, so I didn't change it for this.

**Needs you**
- The README still has no real output from stamp: no example lines with timestamps on them. Run `/readme bolder` to capture real output and add it under Usage.
