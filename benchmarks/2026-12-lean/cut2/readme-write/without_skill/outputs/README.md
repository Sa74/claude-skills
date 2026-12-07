# tidyup

Moves old files out of your Downloads folder into dated archive folders.

```console
$ tidyup --dry-run
would move invoice-march.pdf -> archive/2026-03/
would move old-installer.dmg -> archive/2026-01/
2 file(s) to move
```

On the author's Downloads folder (1,214 files), the first run archived 1,031 of them in 0.8 seconds. It never deletes anything; it only moves files.

## Install

```sh
pipx install tidyup
```

Requires Python 3.10 or newer. No dependencies. Works on macOS and Linux; not tested on Windows.

## Usage

```sh
tidyup [folder] [--days N] [--keep GLOB] [--dry-run]
```

With no arguments, `tidyup` archives files in `~/Downloads` that were last modified more than 30 days ago.

Each file moves into `archive/YYYY-MM/` inside the folder, based on the month it was last modified:

```
Downloads/
  archive/
    2026-01/
    2026-02/
  recent-file.zip
```

| Option | Default | Description |
| --- | --- | --- |
| `folder` | `~/Downloads` | Folder to tidy. |
| `--days N` | `30` | Age in days before a file is archived. |
| `--keep GLOB` | none | Glob of files to never move. Can be given more than once. |
| `--dry-run` | off | Print what would move and move nothing. |

### Examples

Preview first:

```sh
tidyup --dry-run
```

Archive anything older than 90 days in another folder:

```sh
tidyup ~/Desktop --days 90
```

Skip PDFs and anything starting with `keep-`:

```sh
tidyup --keep "*.pdf" --keep "keep-*"
```

## Behavior

- Only files directly inside the folder are considered. Subfolders, including `archive/`, are left alone.
- Age is based on modification time.
- The last line reports the count: `N file(s) moved`, or `N file(s) to move` with `--dry-run`.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT
