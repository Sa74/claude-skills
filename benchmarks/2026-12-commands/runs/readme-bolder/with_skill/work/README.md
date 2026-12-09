# stamp

Prefix every line of a stream with a timestamp.

```console
$ tail -f server.log | stamp
[06:42:48] GET /health 200
[06:42:49] GET /api/users 200
[06:42:50] POST /api/login 401
```

The output blocks on this page are real stamp 0.4.2 output, captured by piping sample log lines into it.

1,000,000 lines of 80 characters, piped from a file (M3 MacBook Air, 2026-11-21, `python3 bench/run.py --lines 1000000`):

| Tool | Time |
|---|---|
| stamp 0.4.2 | 0.84 s |
| awk strftime | 1.12 s |
| ts (moreutils) | 2.31 s |

Raw numbers: [`bench/results.txt`](bench/results.txt).

## Install

```bash
pipx install stamp
```

Needs Python 3.9 or newer. No dependencies outside the standard library.

## Use

```bash
tail -f server.log | stamp
```

Works with any command that writes lines to stdout.

| Option | Effect |
|---|---|
| `-f`, `--format FORMAT` | strftime format (default `%H:%M:%S`) |
| `-u`, `--utc` | Use UTC instead of local time |
| `-d`, `--delta` | Print seconds since the previous line instead |

`--delta` shows the gaps between lines:

```console
$ tail -f server.log | stamp --delta
[+0.000] GET /health 200
[+0.192] GET /api/users 200
[+1.125] POST /api/login 401
```

`--utc` with a custom format:

```console
$ ./deploy.sh | stamp --utc --format '%Y-%m-%dT%H:%M:%SZ'
[2026-12-09T05:42:43Z] deploy started
[2026-12-09T05:42:43Z] deploy finished
```

## License

MIT. See [LICENSE](LICENSE).
