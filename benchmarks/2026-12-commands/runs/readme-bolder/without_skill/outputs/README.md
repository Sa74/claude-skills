<img src="assets/logo.svg" width="64" height="64" alt="stamp logo">

# stamp

Prefix every line of a stream with a timestamp. One command, no dependencies beyond Python 3.9.

```console
$ tail -f server.log | stamp
[06:33:18] GET /health 200
[06:33:18] GET /api/users 200
[06:33:19] POST /api/login 401
```

## Faster than the usual alternatives

1,000,000 lines of 80 characters, piped from a file, on an M3 MacBook Air (2026-11-21):

| Tool | Time |
|---|---|
| **stamp 0.4.2** | **0.84 s** |
| awk `strftime` | 1.12 s |
| `ts` (moreutils) | 2.31 s |

stamp finished in about a third of the time `ts` took, and 25% faster than awk. Raw numbers: [`bench/results.txt`](bench/results.txt).

## Install

```bash
pipx install stamp
```

Pure standard library: nothing else gets installed.

## Use

Any command that writes lines works, because stamp only reads stdin.

**See the gap between lines** with `--delta`, handy for spotting slow steps:

```console
$ ./deploy.sh | stamp --delta
[+0.000] GET /health 200
[+0.252] GET /api/users 200
[+1.213] POST /api/login 401
```

**Choose your own format** with any `strftime` string, and **use UTC** with `--utc`:

```console
$ make 2>&1 | stamp --utc --format '%Y-%m-%dT%H:%M:%SZ'
[2026-12-09T05:33:43Z] cc -c main.c
[2026-12-09T05:33:43Z] cc -o app main.o
```

| Option | Short | What it does |
|---|---|---|
| `--format FORMAT` | `-f` | `strftime` format. Default `%H:%M:%S`. |
| `--utc` | `-u` | Use UTC instead of local time. |
| `--delta` | `-d` | Print seconds since the previous line instead of the clock time. |

The timestamp is the moment stamp reads the line, not when the source program wrote it.

## Releases

Four releases since March 2026; latest is 0.4.2 (2026-11-20). See [CHANGELOG.md](CHANGELOG.md).

## License

MIT
