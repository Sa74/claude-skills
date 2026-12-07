I wrote `outputs/README.md` for tidyup. It has no extra assets.

It covers install, usage, the options table, examples, and how files are archived. I used only the facts in NOTES.md and what `tidy/cli.py`, `pyproject.toml` and the changelog show.

Things to check:
- The two lines in the `--dry-run` example (`invoice-march.pdf`, `old-installer.dmg`) are made-up sample output. The format matches the code, but the filenames and months are invented. Replace them with real output if you prefer.
- I did not add badges, screenshots or a benchmark claim beyond your 0.8 s figure.
- I added no license file link, because there is no LICENSE file in the project. The README just says MIT, as in `pyproject.toml`.
- Possible conflict with "never deletes anything": `cli.py` uses `shutil.move`, which can silently overwrite a file with the same name already in `archive/YYYY-MM/`. I left the README claim as you stated it. You may want to guard against that in the code, or soften the claim.
