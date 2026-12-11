# tidyup

Moves old files out of your Downloads folder into dated archive folders.

![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue?style=flat)
![Platform macOS and Linux](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey?style=flat)
![License MIT](https://img.shields.io/badge/license-MIT-green?style=flat)
![Dependencies none](https://img.shields.io/badge/dependencies-none-brightgreen?style=flat)

A command-line tool. Install it from PyPI with `pipx`.

On the author's Downloads folder, the first run archived 1,031 of 1,214 files in 0.8 seconds.

```console
$ tidyup ~/Downloads --dry-run --keep "*.iso"
would move photo.jpg -> archive/2025-09/
would move report.pdf -> archive/2025-10/
2 file(s) to move
```

## Features

| | |
|---|---|
| **Archive by month** | Files older than N days (default 30) move to `archive/YYYY-MM/`, using the file's modification month. |
| **Dry run** | `--dry-run` prints what would move and moves nothing. |
| **Keep patterns** | `--keep GLOB` skips matching files. Repeat the flag for more patterns. |
| **Moves, never deletes** | The code only moves files (`shutil.move`); see Limits for one overwrite case. |

## Install

```sh
pipx install tidyup
```

Requires Python 3.10 or newer. Works on macOS and Linux.

## Use

```sh
tidyup                          # archive files older than 30 days in ~/Downloads
tidyup --days 60                # change the age cutoff
tidyup ~/Desktop --dry-run      # pick another folder, preview only
tidyup --keep "*.iso" --keep "*.dmg"
```

## Limits

- Not tested on Windows.
- Only files directly inside the folder are moved. Subfolders, and anything already in `archive/`, are left alone.
- If a file with the same name is already in the target `archive/YYYY-MM/` folder, it is overwritten on macOS and Linux. `--dry-run` does not warn about this.

## License

MIT
