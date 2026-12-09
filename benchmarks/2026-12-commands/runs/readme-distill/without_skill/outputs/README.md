# stamp

A simple command-line tool that prefixes every line of a stream with a timestamp, so you can see when each line arrived. Handy for logs whose format has no timestamps of its own.

Version 0.4.2 · Python 3.9+ · MIT licence

## Install

```bash
pipx install stamp
```

Run the same command to reinstall.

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

1,000,000 lines: stamp 0.84 s, `ts` from moreutils 2.31 s.

## Contributing

Contributions of any size are welcome. Open an issue or a pull request.
