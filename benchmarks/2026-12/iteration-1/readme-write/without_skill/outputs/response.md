I wrote the README at `outputs/README.md`. It covers install, usage, the options table, the archive layout and the licence. I created no other assets.

The performance numbers, platform support and "never deletes" claim come straight from NOTES.md. Everything else comes from `pyproject.toml` and `tidy/cli.py`.

Things you should check:

- **"Never deletes" may not hold on a name clash.** `cli.py` calls `shutil.move(src, dest / name)`. If `archive/YYYY-MM/` already holds a file with the same name, that call can overwrite it on the same filesystem. The README repeats your "never deletes" line as given and does not mention this. Either fix the code or soften the claim.
- **Subfolders are not touched.** I added the line "Only files directly inside the folder are considered" because `iterdir()` is not recursive. NOTES.md doesn't say this, so confirm it is intended.
- **`--keep` globs match file names only.** The code uses `Path.match`, so I described them as globs without going further.
- **The example commands are mine.** I made up the `~/Desktop` and `invoice-*` examples to illustrate the options.
- **The licence is MIT**, taken from `pyproject.toml`. No LICENSE file exists in `work/`, and the README does not link to one.
