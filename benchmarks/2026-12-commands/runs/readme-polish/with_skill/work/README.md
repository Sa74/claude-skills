# stamp

Prefix every line of a stream with a timestamp. Version 0.4.2.

Three log lines through `stamp --delta` (seconds since the previous line):

```text
[+0.000] server started
[+0.379] GET /health 200
[+1.210] GET /api/users 200
```

- [Install](#installation)
- [Usage](#usage)

## Installation

```bash
pipx install stamp
```

## Usage

```bash
tail -f server.log | stamp --delta
```

1,000,000 lines in 0.84 s on an M3 MacBook Air (`bench/results.txt`).

## Licence

MIT
