I rebuilt `work/README.md` in place and added two images under `work/docs/images/`.

**What it shows now**
- **First screen:** the title, one sentence, a line saying it is a library that isn't on PyPI yet, a row of flat fact badges, and `hero-session.svg`. The hero is a terminal-style card of a real session, with the output taken from running the code.
- **Features:** four cards (SI and binary units, precision, forgiving parsing, errors), all from the code.
- **Install and Usage:** your original code block is kept. The explanatory prose and the "why it exists" paragraph are folded.
- **Performance:** `performance.svg` is a bar chart of the six benchmark numbers. The table is folded under it.
- **Tests:** a one-line result, 7 tests passing, plus what they cover.
- **Limits:** a four-row table.
- **FAQ:** all six answers are kept, folded.
- **License:** a sentence saying what a reader may do and must keep, plus a creator line.

**Where the facts came from**
- The usage outputs come from running the functions.
- The benchmark numbers come from `bench/results.txt`. I did not rerun the benchmark.
- The test count is from my run on Python 3.9.6.
- The version, Python 3.9+ and zero dependencies come from `pyproject.toml`.
- Limits rows:
  - **Case:** `KB` parses as 1000. I checked this by running it.
  - **Rounding:** `"1.5 B"` becomes 2. I checked this by running it.
  - **Not on PyPI:** this is from the old README.

**Looked at:** I screenshotted both SVGs in Chrome and they read cleanly. I could not render the full README, because no Markdown renderer was available offline. I did not check the layout at phone width, where the SVG text will be small. The audit script reports no errors and 3 warnings about repeated numbers (1000, 1024, 999). I left those because the unit steps are what the library does.

**Removed or changed**
- The three intro paragraphs became the tagline, the badges and the folded sections.
- The unit description was folded, with its details moved into the feature cards.
- I added a Limits table, which is new content. I changed no facts.

**Needs you**
- **Creator line:** the repo names no author, only "bytesize contributors" in `LICENSE`, so the line reads "Created by the bytesize contributors" with no link. Tell me the name and profile link to use.
- **Licence:** the `LICENSE` file is only the MIT title and a copyright line, without the permission text. I did not touch it. You may want the full MIT text.
