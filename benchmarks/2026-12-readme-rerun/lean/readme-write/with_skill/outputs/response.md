I wrote `outputs/README.md` for tidyup. `scripts/audit.py` reports 0 findings.

**What it shows**
- The first screen has one sentence on what the tool is, a fact-badge row, and a real `--dry-run` run with its output.
- Below that: Features as a two-column table, Install, Use, Limits and License.

**Where the facts came from**
- Name, version, Python 3.10+ and MIT come from `pyproject.toml`.
- The flags, the 30-day default, the `archive/YYYY-MM` layout and the "moves only" behaviour come from `tidy/cli.py`.
- The `pipx install tidyup` command, the macOS/Linux platforms, "not tested on Windows" and the 1,214 / 1,031 / 0.8 s figures come from `NOTES.md`. The numbers appear once, in the README's intro.
- The example output is real. I ran the CLI on a throwaway folder and then deleted the folder.

**Not verified**
- The PyPI package and `pipx install` were not checked (no network).
- The 1,214 / 1,031 / 0.8 s figures are the author's. I did not reproduce them.
- The badges load from shields.io, so they need a network connection to render. I did not render the README on GitHub.
- There are no screenshots or GIF. A CLI gets its real output in a code block, so I did not make an image.

**Problem found and put in Limits**
- If a file with the same name already sits in the target `archive/YYYY-MM/` folder, the move overwrites it silently. I reproduced this. It conflicts with the "never deletes anything" note in `NOTES.md`, so I described it as a limit, and the Features card points to it instead of claiming "never deletes" outright. Please fix the code or reword that card.

**Needs you**
- Confirm the PyPI release exists.
- Decide on the overwrite behaviour.
