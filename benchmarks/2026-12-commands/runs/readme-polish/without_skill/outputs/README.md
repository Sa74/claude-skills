# stamp

Prefix every line of a stream with a timestamp. Version 0.4.2.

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

1,000,000 lines of 80 characters in 0.84 s on an M3 MacBook Air ([bench/results.txt](bench/results.txt)).

## Licence

[MIT](LICENSE)
