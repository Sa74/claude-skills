# tidyup

Moves old files out of your Downloads folder into dated archive folders. It never deletes anything.

Preview first with `--dry-run`. This is real output on a small example folder (`keepme.pdf` is protected with `--keep`):

```console
$ tidyup Downloads --dry-run --keep "keepme*"
would move notes.txt -> archive/2025-11/
would move photo.jpg -> archive/2025-10/
would move report.pdf -> archive/2025-09/
3 file(s) to move
```

On the author's own Downloads folder, the first run archived 1,031 of 1,214 files in 0.8 seconds.

## Install

```sh
pipx install tidyup
```

Needs Python 3.10 or newer and has no dependencies. Works on macOS and Linux; not tested on Windows.

## Use

```sh
tidyup                       # archive files older than 30 days in ~/Downloads
tidyup ~/Desktop --days 90   # another folder, another cutoff
tidyup --dry-run             # print what would move, move nothing
tidyup --keep "*.iso" --keep "keep-*"   # never move files matching these globs
```

| Option | Default | Meaning |
|---|---|---|
| `folder` | `~/Downloads` | Folder to tidy |
| `--days N` | `30` | Age in days before a file is archived |
| `--dry-run` | off | Print what would move, move nothing |
| `--keep GLOB` | none | Never move files matching the glob; repeatable |

## What it does

- Moves each file into `archive/YYYY-MM` inside the folder, by the file's modification month.
- Only moves regular files in the top level of the folder; subfolders are left alone.
- Only moves. Nothing is deleted.

## Limits

- Not tested on Windows.
- If `archive/YYYY-MM/` already holds a file with the same name, the code does not guard against it. This was read from the source, not tested.

## Development

The whole tool is one file, `tidy/cli.py`. Tests were not run for this README: the repository contains none.

## License

MIT, as declared in `pyproject.toml`.
