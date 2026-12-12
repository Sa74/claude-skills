# bytesize

bytesize is a small Python library for working with byte counts. It turns a number of bytes into a short string that a person can read, such as 1.5 kB or 931.3 GiB, and it can also go the other way and turn a string like "2MiB" back into a number of bytes. It has no dependencies, it is a single module, and it works on Python 3.9 and later.

We wrote bytesize because every project we worked on had its own copy of a function that formatted file sizes, and every copy was slightly different. Some used 1000 and some used 1024, some printed "KB" and some printed "kB", and none of them could parse the strings they produced. bytesize is meant to be the one function you copy instead, except that you install it.

The library supports both SI units (kB, MB, GB, TB, PB, where each step is 1000) and binary IEC units (KiB, MiB, GiB, TiB, PiB, where each step is 1024). By default it formats with SI units and one decimal place. You can switch to binary units with a keyword argument and change the number of decimal places with another one. Parsing accepts either kind of unit, in any letter case, with or without a space between the number and the unit, and a bare number is read as bytes.

## Installation

bytesize is not on PyPI yet. Install it from a checkout:

```bash
pip install .
```

## Usage

The library has two functions. The first one is `format_size`, which takes a number of bytes and returns a string. If the number is below 1000 it is printed as a whole number of bytes, for example "999 B". Otherwise it is divided by 1000 until it is below 1000 and printed with the matching unit and one decimal place. If you pass `binary=True` it divides by 1024 instead and uses the IEC units. If you pass `precision=3` you get three decimal places instead of one. Negative numbers raise a `ValueError`, because a size cannot be negative.

The second function is `parse_size`, which takes a string and returns a whole number of bytes. It accepts a number, optionally with a decimal point, followed by an optional unit. The unit can be any of the SI or IEC units above, in any case, or a bare `k`, which means kilobytes. Leading and trailing spaces are ignored. Anything else, such as an empty string, a word or an unknown unit like zB, raises a `ValueError`.

```python
from bytesize import format_size, parse_size

format_size(1536)                # '1.5 kB'
format_size(1536, binary=True)   # '1.5 KiB'
format_size(1234567, precision=3)  # '1.235 MB'
parse_size("2MiB")               # 2097152
parse_size("4 k")                # 4000
```

## Performance

We measured both functions with `bench/run.py` on CPython 3.9.6 on an arm64 Mac, 200,000 calls each, best of five runs.

| Case | ns per call |
|---|---:|
| format 512 B | 273 |
| format 1.5 kB | 559 |
| format 931.3 GiB | 822 |
| parse '300' | 519 |
| parse '1.5 kB' | 587 |
| parse '2MiB' | 589 |

## Testing

The tests use the standard library's unittest, so there is nothing to install. Run them with `python3 -m unittest discover -s tests`.

## FAQ

<details>
<summary>Why kB and not KB?</summary>

The SI prefix for 1000 is a lowercase k. KB is often used for 1024, which is what KiB is for.

</details>

<details>
<summary>Why does format_size(999) print bytes?</summary>

Below 1000 bytes the number is already short, so it is printed as it is.

</details>

<details>
<summary>Can it parse what it prints?</summary>

Yes. Every string format_size returns is accepted by parse_size, though rounding to one decimal place loses precision.

</details>

<details>
<summary>Does it handle bits?</summary>

No. Every unit is bytes.

</details>

<details>
<summary>Why is the result of parse_size rounded?</summary>

A size in bytes is a whole number, so "1.5 B" becomes 2.

</details>

<details>
<summary>What changed recently?</summary>

See CHANGELOG.md. 0.3.0 added the bare k and the precision argument.

</details>

## License

MIT
