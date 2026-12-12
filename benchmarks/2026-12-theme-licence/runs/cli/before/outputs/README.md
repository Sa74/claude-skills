<div align="center">

<img src="assets/logo.svg" width="64" height="64" alt="stamp logo">

# stamp

Prefix every line of a stream with a timestamp, so you can see when each log line arrived.

A command-line tool you can install with pipx.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat) ![version 0.4.2](https://img.shields.io/badge/version-0.4.2-1f6feb?style=flat) ![license MIT](https://img.shields.io/badge/license-MIT-green?style=flat)

<img src="docs/images/stamp-demo.svg" width="800" alt="Terminal showing stamp adding clock timestamps, delta times and UTC timestamps to piped lines">

</div>

## Install and run

```bash
pipx install stamp
tail -f server.log | stamp
```

`stamp` reads standard input and writes each line back with a `[timestamp]` in front. Reinstalling is the same `pipx install stamp` command.

## Features

<table>
<tr valign="top">
<td width="50%">

> **Clock time**
>
> The default prefix is `%H:%M:%S`. Pass `-f` with any `strftime` format to change it.

</td>
<td width="50%">

> **UTC**
>
> `-u` or `--utc` uses UTC instead of local time.

</td>
</tr>
<tr valign="top">
<td colspan="2">

> **Delta mode**
>
> `-d` or `--delta` prints seconds since the previous line instead of the time, which finds slow steps. The first line shows `+0.000`. Shown in the second command of the capture above.

</td>
</tr>
</table>

<details>
<summary>All options (output of <code>stamp --help</code>)</summary>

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

<img src="docs/images/benchmark.svg" width="800" alt="Bar chart of seconds to stamp 1,000,000 lines: stamp is shortest, then awk strftime, then ts from moreutils">

Recorded in `bench/results.txt`. The script it names, `bench/run.py`, is not in the repository, so the numbers were not reproduced.

## Tests

`python3 -m pytest` could not run here: pytest is not installed. The 12 tests in `tests/test_cli.py` each only `assert True`, so they do not exercise `stamp`.

## Limits

| Item | Effect |
|---|---|
| Output buffering | `stamp` does not flush after each line. In a terminal this is invisible; when its output is piped on to another program, lines can arrive in batches. |
| `bench/run.py` missing | The benchmark cannot be repeated from this repository. |
| Tests | No test checks the real behaviour. |

## Changelog

See [CHANGELOG.md](CHANGELOG.md). The latest release is 0.4.2: `--delta` no longer prints a negative first value.

## Contributing

Contributions are welcome. Open an issue or a pull request.

## License

MIT, see [LICENSE](LICENSE).
