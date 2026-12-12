# stamp

stamp prefixes every line of a stream with a timestamp, so you can see when each line arrived while watching logs. Many log formats do not include one.

Written in Python. Requires Python 3.9 or later. Version 0.4.2. MIT licence.

## Install

```bash
pipx install stamp
```

## Use

Pipe any command into it:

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

<details>
<summary>Options explained</summary>

- `--format`: choose the timestamp format. Takes a strftime format. Default `%H:%M:%S`.
- `--utc`: use UTC instead of local time.
- `--delta`: print the seconds since the previous line instead of the time. Useful for finding slow steps.

</details>

## Performance

On 1,000,000 lines, stamp took 0.84 s. `ts` from moreutils took 2.31 s.

## Contributing

Open an issue or a pull request. Contributions of any size are welcome.
