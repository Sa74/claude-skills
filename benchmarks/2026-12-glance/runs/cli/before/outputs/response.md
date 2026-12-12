I rebuilt `work/README.md` in place and added one asset, `work/docs/images/stamp-output.svg`. I did not touch `assets/logo.svg`.

**What the README now shows**
- The first screen has the logo, a one-sentence description, one line on what the project is (a small CLI, how to install it), a flat row of fact badges, and a terminal image of two real stamp runs.
- A short "Run it" section follows, then feature cards for the options.
- The Speed section is a three-row table of the benchmark numbers.
- The tests result is one line.
- Limits is a table with the details folded.
- Full usage text, the test run notes and the limit details are in `<details>`.

**What I removed**
- The duplicated install sections ("Installation", "Getting started", "Installing again").
- Version, Python version and licence were each stated two or three times. Each now appears once, in the badges and the licence section.
- Self-praise lines such as "stamp is simple" and "That means stamp is fast".

No fact, code block or link was lost. The usage text is kept in a fold, and the option explanations are folded into the cards.

**Where the facts came from**
- The version (0.4.2), Python 3.9+, MIT licence and the changelog entry come from `pyproject.toml`, `LICENSE` and `CHANGELOG.md`.
- The benchmark numbers (0.84 s, 2.31 s, 1.12 s) come from `bench/results.txt`. I did not re-run them.
- The terminal image is from real runs of `python3 -m stamp`. The timestamps are the ones that run printed.
- The two Limits below are from my own runs against delayed input, plus a read of `stamp/cli.py`.

**What I ran**
- I called the 12 test functions directly, because pytest is not installed here. All 12 pass, but every one is `assert True`, so the README says they do not test stamp.
- I ran the CLI with default, `--delta` and `--utc` output.
- I ran `scripts/audit.py README.md`: 12 rules, 0 findings.

**Limits found and stated in the README**
- When stamp's output goes into another pipe, lines arrive in blocks, not as they happen. `PYTHONUNBUFFERED=1` fixes it (checked).
- `--format` is ignored when `--delta` is on.
- `bench/run.py` is named in `bench/results.txt` but is not in the repo, so the numbers cannot be re-run.
- The tests check nothing.

**Not verified**
- I could not view the full README rendered. There is no Markdown renderer or headless browser here, and no network. I rendered and looked at the terminal image only (macOS Quick Look), and it reads clearly. The badges are shields.io images, so they only load on GitHub. The first screen layout and the cards table are unchecked visually.
- `pipx install stamp` was not run, and I cannot tell whether a package named `stamp` is published on PyPI.
- Running the tests under pytest was not checked.

**Needs you**
- Confirm `pipx install stamp` is the right install command (published name).
- Add `bench/run.py`, or say the benchmark was run elsewhere.
- Replace the placeholder tests with real ones. I did not edit the tests or the code.
- Consider whether `--format` should work with `--delta`, and whether to flush output per line. The README says what happens today.
