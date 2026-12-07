I wrote `outputs/README.md` for tidyup. No other assets were needed.

It covers install, usage (dry run first), the archive/YYYY-MM layout, the options table, and the license. The performance figures, platform note and "never deletes" line come only from NOTES.md. Everything else is taken from `tidy/cli.py`, `pyproject.toml` and the changelog.

Things to check before you publish:
- The README says "never deletes anything; it only moves files", as your notes do. In `cli.py`, `shutil.move` to an existing `archive/YYYY-MM/name` could overwrite a same-named file on POSIX. I did not mention this in the README. You may want to fix it or soften the claim.
- I added "Only files directly inside the folder are moved. Subfolders are left alone." This is how the code behaves (`iterdir` plus `is_file`), but it is not in your notes.
- The dry-run output example (`invoice.pdf`, 12 files) is made up to match the format the code prints.
- There is no badge, screenshot or repo URL, since none were provided.
