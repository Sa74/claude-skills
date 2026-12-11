# stamp

Prefix every line of a stream with a timestamp. Version 0.4.2. Python 3.9 or later.

```console
$ (echo a; sleep 1; echo b) | stamp --delta
[+0.000] a
[+0.952] b
```

- [Installation](#installation)
- [Usage](#usage)
- [Performance](#performance)
- [Licence](#licence)

## Installation

```bash
pipx install stamp
```

## Usage

```bash
tail -f server.log | stamp --delta
```

Options: `-f/--format` (strftime, default `%H:%M:%S`), `-u/--utc`, `-d/--delta`.

## Performance

1,000,000 lines of 80 characters piped from a file, M3 MacBook Air (`bench/results.txt`):

| Tool | Time |
|---|---|
| stamp 0.4.2 | 0.84 s |
| awk strftime | 1.12 s |
| ts (moreutils) | 2.31 s |

## Licence

MIT
