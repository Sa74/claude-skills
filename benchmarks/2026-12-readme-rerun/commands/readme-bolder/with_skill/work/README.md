# stamp

Prefix every line of a stream with a timestamp.

![MIT license](https://img.shields.io/badge/license-MIT-blue?style=flat) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue?style=flat) ![version 0.4.2](https://img.shields.io/badge/version-0.4.2-blue?style=flat)

```console
$ printf 'GET /health 200\nGET /users 200\nPOST /login 401\n' | stamp
[23:14:11] GET /health 200
[23:14:11] GET /users 200
[23:14:11] POST /login 401
```

`--delta` prints the seconds since the previous line instead:

```console
$ (echo a; sleep 0.5; echo b; sleep 1; echo c) | stamp --delta
[+0.000] a
[+0.470] b
[+1.009] c
```

Works with any command that writes lines.

## Speed

1,000,000 lines of 80 characters, piped from a file, M3 MacBook Air, 2026-11-21.
Command: `python3 bench/run.py --lines 1000000`

| Tool | Time |
|---|---|
| stamp 0.4.2 | 0.84 s |
| awk strftime | 1.12 s |
| ts (moreutils) | 2.31 s |

Raw output: [bench/results.txt](bench/results.txt).

## Install

```bash
pipx install stamp
```

Requires Python 3.9 or newer.

## Use

```bash
tail -f server.log | stamp
```

| Option | Effect |
|---|---|
| `-f`, `--format` | strftime format (default `%H:%M:%S`) |
| `-u`, `--utc` | use UTC instead of local time |
| `-d`, `--delta` | seconds since the previous line |

```console
$ printf 'boot ok\n' | stamp --utc --format '%Y-%m-%dT%H:%M:%SZ'
[2026-12-11T22:14:13Z] boot ok
```

## Limits

- `bench/run.py` is not in the repo, so the speed table cannot be reproduced from a clone.
- The tests in `tests/test_cli.py` only assert `True`; they do not exercise `stamp`.

## License

MIT. See [LICENSE](LICENSE).
