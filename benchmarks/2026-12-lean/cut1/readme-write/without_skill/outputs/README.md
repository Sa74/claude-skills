# tidyup

Moves old files out of your Downloads folder into dated archive folders.

On the author's Downloads folder (1,214 files), the first run archived 1,031 of them in 0.8 seconds. It never deletes anything; it only moves files.

## Install

```sh
pipx install tidyup
```

Requires Python 3.10 or newer. Works on macOS and Linux. Not tested on Windows.

## Usage

Preview first, then run it for real:

```sh
tidyup --dry-run
tidyup
```

By default it looks at `~/Downloads` and moves every file older than 30 days into `archive/YYYY-MM`, named for the month the file was last modified:

```
Downloads/
└── archive/
    ├── 2026-09/
    └── 2026-10/
```

Dry-run output looks like this:

```
would move invoice.pdf -> archive/2026-09/
12 file(s) to move
```

Pass a folder to tidy something other than Downloads:

```sh
tidyup ~/Desktop
```

Only files directly inside the folder are moved. Subfolders are left alone.

## Options

| Option | Default | What it does |
|---|---|---|
| `folder` | `~/Downloads` | Folder to tidy. |
| `--days N` | `30` | Archive files older than N days. |
| `--dry-run` | off | Print what would move and move nothing. |
| `--keep GLOB` | none | Never move files matching this glob. Can be given more than once. |

Keep your installers and anything matching `*.iso`:

```sh
tidyup --keep "*.iso" --keep "installer-*"
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT
