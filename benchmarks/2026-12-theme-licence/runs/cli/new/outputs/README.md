<div align="center">

<img src="assets/logo-card.svg" width="64" alt="stamp logo">

# stamp

**Put a timestamp in front of every line of a stream, so you can see when each line arrived.**

A command-line tool you install and run. Reads stdin, writes stdout.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat)
![License MIT](https://img.shields.io/badge/license-MIT-green?style=flat)
![Version 0.4.2](https://img.shields.io/badge/version-0.4.2-1f6feb?style=flat)

<img src="docs/images/terminal.svg" width="760" alt="Terminal: tail -f server.log piped into stamp prints [17:14:50] server starting, [17:14:51] listening on :8080, [17:14:52] request GET /health; with --delta it prints [+0.000] a and [+0.456] b">

</div>

## Run it

```bash
pipx install stamp
tail -f server.log | stamp
```

Or from a checkout, no install: `some-command | python3 -m stamp`.

## Options

<table>
<tr>
<td valign="top" width="33%">

> **Format** `-f FORMAT`
>
> Any `strftime` format. Default `%H:%M:%S`.

</td>
<td valign="top" width="33%">

> **UTC** `-u`
>
> Use UTC instead of local time.

</td>
<td valign="top" width="33%">

> **Delta** `-d`
>
> Print seconds since the previous line instead of the time. Finds slow steps. The first line is `+0.000`.

</td>
</tr>
</table>

```text
$ printf 'a\n' | stamp -u -f '%Y-%m-%dT%H:%M:%SZ'
[2026-12-12T16:14:55Z] a
```

<details>
<summary>Full <code>--help</code></summary>

```
usage: stamp [-h] [-f FORMAT] [-u] [-d]

Prefix every line of a stream with a timestamp.

options:
  -h, --help            show this help message and exit
  -f FORMAT, --format FORMAT
                        strftime format (default: %H:%M:%S)
  -u, --utc             use UTC instead of local time
  -d, --delta           print seconds since the previous line instead
```

</details>

## Performance

<img src="docs/images/bench.svg" width="760" alt="Bar chart, seconds for 1,000,000 lines: stamp 0.84, awk strftime 1.12, ts from moreutils 2.31">

Numbers are from `bench/results.txt`. The script that produced them, `bench/run.py`, is not in the repo, so they cannot be reproduced from here.

## Tests

**12 tests, none verify behaviour.** Each one is `assert True`. They were not run here (`pytest` is not installed in this checkout's environment).

<details>
<summary>What this means</summary>

`tests/test_cli.py` holds `test_case_0` to `test_case_11`, all placeholders. The timestamp, `--utc`, `--format` and `--delta` paths have no coverage.

</details>

## Licence

MIT: use, change and ship it, and keep the copyright notice. See [LICENSE](LICENSE). Release history is in [CHANGELOG.md](CHANGELOG.md).

Contributions are welcome: open an issue or a pull request.

Created by the Stamp contributors.
