I rebuilt `work/README.md` in place. `audit.py` reports 0 findings, and I rendered the images in headless Chrome and looked at them.

**What it shows now**
- **First screen:** logo, one sentence, a line saying stamp is an installable CLI, a row of fact badges (Python 3.9+, MIT, version 0.4.2), and a terminal image of real output.
- **Run it:** `pipx install stamp` plus the pipe example, and a no-install `python3 -m stamp` line.
- **Options:** three cards (`-f`, `-u`, `-d`), one run of `-u -f`, and the full `--help` folded.
- **Performance:** a bar chart of the benchmark numbers.
- **Tests and Licence:** a plain statement of what the tests do, then the MIT licence, the changelog link and the credit line.

**What changed**
- **Removed:** the repeated install blocks ("Installation", "Getting started", "Installing again"), the version and licence sentences that appeared twice, and the filler ("stamp is simple", "stamp is fast").
- **Nothing lost:** every option, the help text, the benchmark numbers and the contributing note are still there.
- **New assets:** `docs/images/terminal.svg` and `docs/images/bench.svg`, with `assets/logo-card.svg` for the logo. The original `assets/logo.svg` is untouched. I replaced it in the README because `audit.py` flagged it for contrast, so the new file is the same logo on a full-size rounded background.

**Where the facts came from**
- **Terminal image:** I ran `python3 -m stamp` and copied the output. The `--delta` and `-u -f` examples are real runs as well.
- **Chart:** `bench/results.txt`.
- **Badges:** `pyproject.toml`.

**Not verified**
- `pipx install stamp` is unchecked. pipx is not installed here, and nothing in the repo says the name `stamp` is published on PyPI.
- The benchmark numbers could not be reproduced: `bench/results.txt` names `bench/run.py`, and that file does not exist. The README says so.
- I did not run the tests, because `pytest` is not installed. All 12 tests are `assert True`, so they check nothing, and the README says that.

**Needs you**
- Confirm that `stamp` is published on PyPI under that name, or change the install line.
- Add `bench/run.py`, or drop the benchmark claim.
- Write real tests.
- The "Created by the Stamp contributors" line comes from the LICENSE copyright. Give me a name and a link if you want it replaced.
- I took the "Contributions are welcome" sentence from the old README and kept it. There is no CONTRIBUTING file.
