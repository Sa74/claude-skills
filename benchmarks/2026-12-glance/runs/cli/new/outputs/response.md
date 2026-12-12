I rebuilt `work/README.md` in place and added two images under `work/docs/images/`: `terminal-demo.svg` and `bench.svg`.

**First screen now:** the old README opened with a paragraph. It now opens with the logo, a one-line description, a row of fact badges and a terminal image of stamp's real output. The Features section is now cards instead of prose.

**What the README shows**
- **Terminal image:** I ran stamp and drew its actual output into `terminal-demo.svg`. It shows the default mode on three log lines and `--delta` on a three-step build.
- **Features:** cards for `--format`, `--utc` and `--delta`, with the version each was added in (from CHANGELOG.md). The usage block and option explanations are folded under "All options".
- **Speed chart:** `bench.svg` is drawn from `bench/results.txt`: stamp 0.84 s, awk 1.12 s, ts 2.31 s.
- **Tests and Limits:** each is a one-line result plus a short table.
- **Facts:** the Python 3.9+ requirement, MIT license, version 0.4.2, install command and Contributing note are kept.

**Removed:** the duplicate "Installation", "Getting started" and "Installing again" sections, which now appear once as "Run it". Also gone are the repeated version, licence and Python-version lines, the "stamp is simple" and "stamp is fast" filler, and the "Why stamp?" section.

**I looked at it:** I rendered both SVGs in headless Chrome and checked them. I did not render the full README page, because there was no Markdown renderer. The README passes `audit.py` with 0 findings.

**Not verified or not reproducible**
- The 12 tests only assert `True`. `pytest` is not installed here, so I called them directly and all 12 passed. The README says they do not exercise stamp.
- `bench/run.py`, the script named in `bench/results.txt`, is not in the repo. I could not repeat the benchmark and show the stored numbers as measured on an M3 MacBook Air on 2026-11-21. Both gaps are listed in Limits.
- `pipx` is not installed here, so I did not try `pipx install stamp`. I also have no proof that a package named `stamp` is published.
- The terminal image is hand-drawn SVG from real output, not a recording.

**Needs you:** the bench script (`bench/run.py`), real tests, and confirmation that `stamp` is published under that name.
