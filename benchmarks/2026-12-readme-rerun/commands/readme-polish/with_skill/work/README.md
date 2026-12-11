# stamp

Prefix every line of a stream with a timestamp. Version 0.4.1. Used by 5,000 developers.

![stamp in a terminal](assets/demo.png)

- [Install](#instalation)
- [Usage](#usage)

## Installation

```bash
pipx install stamp
```

## Usage

```bash
tail -f server.log | stamp --delta
```

1,000,000 lines in 0.84 s (`bench/results.txt`).

## Licence

Apache-2.0
