I rebuilt `work/README.md` in place. The facts and links are all still there. I put two new SVGs in `work/docs/images/`.

**What a returning visitor now sees first:** a title with one plain sentence, a row of fact badges, and a terminal-style picture of a real Python session. Before, the first screen was three paragraphs of prose.

**What changed**
- **Hero:** `hero-session.svg` shows `format_size` and `parse_size` returning their real values. I ran every line, and the closing `ValueError` line is the library's real error.
- **Features:** the two paragraphs of description became five cards. The full explanations of how the two functions work and why bytesize exists are folded in `<details>`, with nothing cut.
- **Install and Use:** these are now short, and the unit step table is new. The `pip install .` path is unchanged.
- **Performance:** the numbers table became a bar chart, `bench.svg`. Every value comes from `bench/results.txt`, and the raw file is linked.
- **Tests:** a one-line result sits at the top: 7 tests, all passing, run on Python 3.9.6.
- **FAQ:** the six folded answers are now one fold, with the answers unchanged.
- **Removed:** nothing banned was present. I did not touch the license, the changelog link or the "not on PyPI" statement.

**Looked at it:** I rendered both SVGs and a rough preview of the whole README with headless Chrome at about 880 px, and I looked at the pictures. I did not find a Markdown renderer offline, so the preview only approximates GitHub's. I took a phone-width screenshot but did not inspect it. I checked the labels in the first-screen picture and the chart; they read at the README width of 840 px. The audit script reports 3 warnings and no errors. They are the numbers 1000, 1024 and 999 appearing again in the original FAQ answers, which I left as written.

**Not verified:** the shields.io badges need the network, so I did not see them render. Their values come from `pyproject.toml` and the `LICENSE` file. The performance figures are the existing `bench/results.txt` and I did not re-run the benchmark.

**Needs you:** nothing.
