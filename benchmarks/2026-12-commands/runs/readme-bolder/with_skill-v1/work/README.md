# stamp

Prefix every line of a stream with a timestamp.

```console
$ tail -f server.log | stamp
[06:33:24] GET /health 200
[06:33:24] GET /api/users 200
[06:33:25] POST /api/login 401
```

`--delta` shows the gap since the previous line instead, which makes stalls easy to spot:

```console
$ tail -f server.log | stamp --delta
[+0.000] GET /health 200
[+0.368] GET /api/users 200
[+1.208] POST /api/login 401
```

## Install

```bash
pipx install stamp
```

Needs Python 3.9 or later. No dependencies outside the standard library.

## Use

Pipe any command that writes lines into `stamp`, as above.

| Option | What it does |
|---|---|
| `-f`, `--format FORMAT` | `strftime` format for the timestamp. Default `%H:%M:%S`. |
| `-u`, `--utc` | Use UTC instead of local time. |
| `-d`, `--delta` | Print seconds since the previous line instead of the time. |

```console
$ printf 'build started\nbuild done\n' | stamp --utc --format '%Y-%m-%dT%H:%M:%SZ'
[2026-12-09T05:33:27Z] build started
[2026-12-09T05:33:27Z] build done
```

## Speed

1,000,000 lines of 80 characters, read from a file, took 2.1 s (median of 3 runs, Apple M1 Pro, Python 3.9.6):

```bash
time python3 -m stamp < lines.txt > /dev/null
```

## License

MIT. See [LICENSE](LICENSE).
