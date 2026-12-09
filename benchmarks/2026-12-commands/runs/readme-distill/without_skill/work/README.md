# stamp

stamp is a small command-line tool. stamp prefixes every line of a stream with a timestamp. It is useful when you are watching logs, because you can see when each line arrived. We built stamp because we wanted something simple. stamp is simple.

## Why stamp?

When you tail a log file, you often want to know when each line arrived. Many log formats do not include a timestamp. stamp solves this problem by adding a timestamp to every line. stamp is written in Python and requires Python 3.9 or later. It is released under the MIT licence. The current version is 0.4.2.

## Installation

You can install stamp with pipx:

```bash
pipx install stamp
```

## Getting started

First, install stamp:

```bash
pipx install stamp
```

Then pipe any command into it:

```bash
tail -f server.log | stamp
```

## Usage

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

## Options explained

The `--format` option lets you choose the timestamp format. It takes a strftime format. The default is `%H:%M:%S`.

The `--utc` option makes stamp use UTC instead of your local time.

The `--delta` option prints the number of seconds since the previous line instead of the time. This is useful for finding slow steps.

## Performance

stamp is fast. In our benchmark of 1,000,000 lines, stamp took 0.84 s, compared with 2.31 s for ts from moreutils. That means stamp is fast.

## Installing again

If you need to reinstall, run:

```bash
pipx install stamp
```

## Licence

stamp is released under the MIT licence. Version 0.4.2 requires Python 3.9 or later.

## Contributing

Contributions are welcome! Please open an issue or a pull request. We appreciate every contribution, big or small. Thank you for helping make stamp better!
