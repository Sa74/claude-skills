<div align="center">

<img src="assets/logo.svg" width="64" height="64" alt="stamp logo">

# stamp

Prefix every line of a stream with a timestamp, so you can see when each log line arrived.

A small command-line tool (Python 3.9+, MIT licence). Install it with `pipx install stamp`.

![version 0.4.2](https://img.shields.io/badge/version-0.4.2-1f6feb?style=flat)
![python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat)
![license MIT](https://img.shields.io/badge/license-MIT-green?style=flat)

<img src="docs/images/stamp-output.svg" width="720" alt="Terminal showing stamp prefixing two lines with the time, then three lines with seconds since the previous line">

</div>

## Run it

```bash
pipx install stamp
tail -f server.log | stamp
```

## Options

<table>
<tr>
<td valign="top" width="50%">

> **Time format** `-f`, `--format`
>
> Any strftime format. Default `%H:%M:%S`.

> **UTC** `-u`, `--utc`
>
> Use UTC instead of local time.

</td>
<td valign="top" width="50%">

> **Delta** `-d`, `--delta`
>
> Print seconds since the previous line instead of the time. Useful for finding slow steps. The first line shows `+0.000`.

> **Any stream** stdin
>
> Reads lines from stdin, so it works after any command.

</td>
</tr>
</table>

<details>
<summary>Full usage text</summary>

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

## Speed

| 1,000,000 lines of 80 characters | Time |
|---|---|
| stamp 0.4.2 | 0.84 s |
| awk strftime | 1.12 s |
| ts (moreutils) | 2.31 s |

Piped from a file on an M3 MacBook Air, 2026-11-21. Source: [`bench/results.txt`](bench/results.txt).

## Tests

12 tests in [`tests/test_cli.py`](tests/test_cli.py), 12 pass. Every one is `assert True`, so they do not exercise stamp.

<details>
<summary>How this was run</summary>

pytest was not installed, so the 12 functions were called directly with Python 3.9.6. Under pytest the command is `python3 -m pytest`.

</details>

## Limits

| Item | Effect |
|---|---|
| Piped output | When stamp's output goes into another pipe, lines arrive in blocks, not as they happen. Set `PYTHONUNBUFFERED=1` for `tail -f server.log \| stamp \| grep ...`. |
| `--delta` with `--format` | `--format` is ignored while `--delta` is on. |
| Benchmark script | `bench/run.py` is named in `bench/results.txt` but is not in the repo, so the numbers cannot be re-run from here. |
| Tests | No test checks stamp's behaviour (see above). |

<details>
<summary>Details</summary>

The buffering and the `--delta` behaviour come from running `python3 -m stamp` against delayed input. In [`stamp/cli.py`](stamp/cli.py), `--delta` sets the prefix without reading `format`, and output goes through `sys.stdout.write` with no flush. The install command `pipx install stamp` was not run here.

</details>

## Changelog

Latest: **0.4.2** (2026-11-20), fix: `--delta` printed a negative first value. Full history in [CHANGELOG.md](CHANGELOG.md).

## Contributing

Contributions are welcome. Open an issue or a pull request.

## License

MIT. See [LICENSE](LICENSE).
