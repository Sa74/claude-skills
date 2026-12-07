I wrote `outputs/README.md` for tidyup. The skill's audit script reports no errors.

**What it shows**
- Opens with a one-line description, then real output from `tidyup --dry-run` and a real run. I ran both on a scratch folder with three files, two older than 30 days, and then deleted the scratch folder.
- Below that: install, usage with a table of options, what it does, limits and development. I added no diagram, banner or badges, since none would explain anything a sentence doesn't.

**Where the facts came from**
- `NOTES.md`: the `pipx install tidyup` command, macOS and Linux support, Windows untested, the 1,214 files / 1,031 archived / 0.8 s figures, and "never deletes".
- `pyproject.toml`: Python 3.10 or newer, no dependencies, MIT licence.
- `tidy/cli.py`: the options and defaults, the `archive/YYYY-MM` layout by modification month, and the fact that subfolders are skipped.
- `CHANGELOG.md`: copied into `outputs/` unchanged, because the README links to it.

**Not verified**
- The 1,214 / 1,031 / 0.8 s figures are the author's and I did not re-measure them.
- I ran `cli.py` once on a scratch folder (two older files archived, a new one left in place). I did not test the `--keep` option or a same-name collision.
- The repo has no tests, and I did not install from PyPI.

**Flagged in Limits**
- `cli.py` does not check for an existing file with the same name in the target month folder before moving. `shutil.move` could replace it. This conflicts with the "never deletes" claim, so the README says to run `--dry-run` first. You may want to fix it in the code and then remove that line.
- `cli.py` has no `if __name__ == "__main__"` guard, so `python -m tidy.cli` does nothing. The Development section runs it via `python3 -c` instead.

**Needs you**
- Confirm the published package name `tidyup` and add the repo URL. I did not add a clone command or any badges, because there is no repo URL or CI.
