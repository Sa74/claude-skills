I rebuilt `work/README.md` in place. Two new assets are in `work/docs/images/`.

**What the README shows now**
- **First screen:** title, a one-line pitch and a row of fact badges. Under them is a terminal-style image of a real Python session. I ran those five calls and drew the output from what they returned.
- **Features:** four cards for `format_size`, `parse_size`, SI and binary units, and strict errors.
- **Performance:** the old table is now a bar chart of the six measured timings. The numbers come from `bench/results.txt`.
- **Folded text:** the long Usage and function-behaviour paragraphs are folded under the short code example.
- **FAQ:** the six folded questions are now one small table, so the page doesn't end in a stack of folds.
- **Kept:** every fact, the code block, the install command, the changelog link and the licence.

**Where the facts came from**
- Python 3.9+, no dependencies, version 0.3.0 and MIT come from `pyproject.toml` and `LICENSE`.
- Example outputs and error behaviour come from running `bytesize/__init__.py`.
- Timings come from `bench/results.txt`, recorded on CPython 3.9.6 on an arm64 Mac. I did not re-run the benchmark.
- Tests: I ran `python3 -m unittest discover -s tests` and all 7 passed.

**Changed or removed**
- The README's opening paragraphs are shortened and the unit and parsing details moved into the folds. One sentence on why the project exists is kept.
- I added a short Tests summary with the result and the command.
- No facts were dropped.

**Checked**
- Both SVGs pass `xmllint`, and I looked at screenshots of each. Labels are readable and nothing is clipped.
- The README audit has no errors. Two number-repeat warnings remain for 1000 and 1024. Each appears in the unit definitions, the usage notes and the FAQ, so I left them.
- No Markdown renderer was available, so I did not render the whole README. I only looked at the two images. The feature cards are HTML tables with blockquotes and are untested on GitHub's renderer.

**Needs you**
- Nothing is blocking. PyPI publication is the only open item, and the README still says it is not on PyPI.
