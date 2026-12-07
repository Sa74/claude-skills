# tidyup

Moves old files out of your Downloads folder into dated archive folders.

```console
$ tidyup ~/Downloads --dry-run
would move photo.jpg -> archive/2025-11/
would move report.pdf -> archive/2025-10/
2 file(s) to move

$ tidyup ~/Downloads
2 file(s) moved
```

Output above is from a run on a scratch folder with three files, two older than 30 days. On the author's own Downloads folder, the first run archived 1,031 of 1,214 files in 0.8 seconds.

## Install

```sh
pipx install tidyup
```

Requires Python 3.10 or newer. No dependencies. Works on macOS and Linux; not tested on Windows.

## Use

```sh
tidyup                          # tidy ~/Downloads, files older than 30 days
tidyup ~/Desktop --days 14      # another folder, another age
tidyup --dry-run                # print what would move, move nothing
tidyup --keep "*.pdf" --keep "invoice-*"   # never move files matching these globs
```

| Option | Default | Meaning |
|---|---|---|
| `folder` | `~/Downloads` | Folder to tidy |
| `--days N` | `30` | Age in days before a file is archived |
| `--dry-run` | off | Print what would move, move nothing |
| `--keep GLOB` | none | Never move files matching the glob. Repeatable |

## What it does

- Moves files older than N days (by modification time) into `archive/YYYY-MM` inside the same folder, using the file's modification month.
- Never deletes anything; it only moves files.
- Leaves subfolders alone: only regular files directly in the folder are considered.

## Limits

- Not tested on Windows.
- The destination is `archive/` inside the folder you tidy; there is no option to change it.
- If a file with the same name already exists in the target month folder, the code does not check for it before moving. Use `--dry-run` first on a folder you have already tidied.
- No automated tests in the repository.

## Development

```sh
python3 -c "from tidy.cli import main; main()" --help
```

The whole tool is one file, `tidy/cli.py`. Release history is in [CHANGELOG.md](CHANGELOG.md).

## License

MIT
