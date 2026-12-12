<div align="center">

<img src="assets/logo.svg" width="64" alt="stamp logo">

# stamp

**Prefix every line of a stream with a timestamp, so you can see when each log line arrived.**

stamp is a command-line tool you can install today with `pipx`. It is a finished tool, not a sample.

![platform: Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat) ![version 0.4.2](https://img.shields.io/badge/version-0.4.2-1f6feb?style=flat) ![license MIT](https://img.shields.io/badge/license-MIT-green?style=flat)

<img src="docs/images/terminal-demo.svg" width="860" alt="Terminal: tail -f server.log piped into stamp prints each line with its arrival time; stamp --delta prints seconds since the previous line">

</div>

## Run it

```bash
pipx install stamp
tail -f server.log | stamp
```

## Features

<table>
<tr>
<td valign="top" width="50%">

> **🕒 Timestamps**
>
> Every line gets `[HH:MM:SS]`. Change it with `-f` and any strftime format. Default `%H:%M:%S`.

</td>
<td valign="top" width="50%">

> **🌍 UTC**
>
> `-u` / `--utc` stamps in UTC instead of local time. Added in 0.3.0.

</td>
</tr>
<tr>
<td valign="top" colspan="2">

> **⏱ Delta mode**
>
> `-d` / `--delta` prints seconds since the previous line, as `[+0.958]`. Use it to find slow steps. The demo above shows it. Added in 0.4.0.

</td>
</tr>
</table>

<details>
<summary>All options and what each does</summary>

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

- `--format` takes a strftime format. The default is `%H:%M:%S`.
- `--utc` uses UTC instead of your local time.
- `--delta` prints the seconds since the previous line instead of the time.

</details>

## Speed

![Bar chart: stamp 0.84 s, awk strftime 1.12 s, ts from moreutils 2.31 s for 1,000,000 lines](docs/images/bench.svg)

Measured on an M3 MacBook Air, 2026-11-21, with `python3 bench/run.py --lines 1000000`. Raw numbers: [bench/results.txt](bench/results.txt).

## Tests

12 tests in `tests/test_cli.py`; all 12 pass when called directly. Each one only asserts `True`, so they do not exercise stamp.

<details>
<summary>Details</summary>

The suite is meant for `pytest`, which is not a declared dependency. `bench/run.py`, the script named above, is not in the repo.

</details>

## Limits

| Item | Effect |
|---|---|
| `bench/run.py` is missing | The benchmark above cannot be repeated from this repo |
| Tests assert nothing | A passing run says nothing about stamp's behaviour |

## Contributing

Open an issue or a pull request. Contributions of any size are welcome.

## License

MIT. See [LICENSE](LICENSE). Version 0.4.2 requires Python 3.9 or later.
