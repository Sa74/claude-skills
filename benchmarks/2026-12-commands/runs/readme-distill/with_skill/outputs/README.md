# stamp

stamp prefixes every line of a stream with a timestamp. Many log formats have
none, so when you tail a log you cannot tell when each line arrived; stamp adds it.

## Install

```bash
pipx install stamp
```

Needs Python 3.9 or later. Current version: 0.4.2 ([changelog](CHANGELOG.md)).

## Usage

```bash
tail -f server.log | stamp
```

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

`--delta` is useful for finding slow steps.

## Performance

On 1,000,000 lines, stamp took 0.84 s and `ts` from moreutils took 2.31 s
(80-character lines piped from a file, M3 MacBook Air, 2026-11-21;
[results](bench/results.txt)).

## Contributing

Contributions are welcome: open an issue or a pull request.

## Licence

[MIT](LICENSE).
