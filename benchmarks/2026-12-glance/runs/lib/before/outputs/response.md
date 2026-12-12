I rebuilt `work/README.md` in place and added one asset, `work/docs/images/example-run.svg`.

**What the README shows now**
- The first screen has the title, one sentence, a line saying it is a library you install from a checkout (it is not on PyPI), a flat row of four fact badges, and a terminal-styled capture of a Python session.
- The session shows `format_size` and `parse_size` with the output I got when I ran them.
- Below that come Install, Features, Performance, Tests, Limits, FAQ and License.
- Features are blockquote cards in a two-column table. The long prose that used to open the README (the "why", and how formatting and parsing work) is folded into a `<details>`.
- Tests show one visible line, "7 tests, all pass", with what they cover.
- Limits is a short table.
- The FAQ is folded and keeps all six answers.
- All original facts, the code example values, the benchmark table and the links are kept. Nothing was removed except the walls of prose, which now live in the folded section.

**Where the facts came from**
- Run results: `python3 -m unittest discover -s tests` gave 7 tests, OK, on Python 3.9.6. I ran every example output in the hero myself.
- Benchmark numbers and their method: `bench/results.txt` and `bench/run.py`. I did not re-run the benchmark.
- Version, Python minimum and licence: `pyproject.toml`, `bytesize/__init__.py` and `LICENSE`.

**New Limits, found by running the code** (the old README did not mention them)
- `format_size(999950)` returns `1000.0 kB`, not `1.0 MB`.
- Values above the largest unit stay in PB: `format_size(10**20)` returns `100000.0 PB`.
- `parse_size` rounds half to even, so `"1.5 B"` and `"2.5 B"` both give 2.

I did not change the code.

**Looking at it**
- I could not render the full README as GitHub would. There is no Markdown renderer offline, and the one Chrome run I tried only showed the raw text.
- I did render and look at the hero SVG in headless Chrome. The first version ran past the width and clipped, so I split the `parse_size` lines and it now fits.
- I checked the rest of the layout by reading the source, not by seeing it rendered.

**Audit:** `scripts/audit.py README.md` has no errors. It has two warnings that the same numbers (1000 and 1024) appear several times. Those are in the feature cards, the Limits table and the FAQ answers that quote the original text. I kept them rather than lose facts.

**Needs you**
- A GitHub render check of the Features table and the folded sections.
- Nothing else. There is no recording, because a library has nothing to record.
