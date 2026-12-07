# tidyup

Moves old files out of your Downloads folder into dated archive folders.

On the author's Downloads folder, 1,031 of 1,214 files were archived on the first run, in 0.8 seconds. tidyup never deletes anything; it only moves files.

## Install

```sh
pipx install tidyup
```

Requires Python 3.10 or newer. Works on macOS and Linux. Not tested on Windows.

## Usage

```sh
tidyup                          # archive files older than 30 days in ~/Downloads
tidyup --dry-run                # print what would move, move nothing
tidyup ~/Desktop --days 60      # a different folder and age
tidyup --keep "*.pdf" --keep "invoice-*"
```

Files older than the cutoff are moved into `archive/YYYY-MM/` inside the folder, based on each file's modification month. A file last modified in March 2026 ends up in `archive/2026-03/`.

Only files directly inside the folder are considered; subfolders are left alone.

## Options

| Option | Default | Description |
|---|---|---|
| `folder` | `~/Downloads` | Folder to tidy. |
| `--days N` | `30` | Age in days before a file is archived. |
| `--dry-run` | off | Print what would move, move nothing. |
| `--keep GLOB` | none | Glob of files to never move. Can be given more than once. |

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT
