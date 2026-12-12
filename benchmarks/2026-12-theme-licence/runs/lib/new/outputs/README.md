<div align="center">

# bytesize

**Turn a byte count into `1.5 kB`, and `"2MiB"` back into a byte count.**

A small Python library, a single module with no dependencies. It is not on PyPI yet; install it from a checkout.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat) ![dependencies 0](https://img.shields.io/badge/dependencies-0-brightgreen?style=flat) ![version 0.3.0](https://img.shields.io/badge/version-0.3.0-blue?style=flat) ![license MIT](https://img.shields.io/badge/license-MIT-lightgrey?style=flat)

<img src="docs/images/hero-session.svg" alt="Python session: format_size and parse_size calls with their real output" width="880">

</div>

## Features

<table>
<tr>
<td valign="top" width="50%">

> **SI and binary units**
>
> `kB`, `MB`, `GB`, `TB`, `PB` step by 1000. Pass `binary=True` for `KiB` to `PiB`, which step by 1024.

> **Set the precision**
>
> One decimal place by default; `precision=3` gives `1.235 MB`.

</td>
<td valign="top" width="50%">

> **Parses what people type**
>
> Any SI or IEC unit, any letter case, with or without a space, and a bare number counts as bytes. A bare `k` means kilobytes.

> **Clear errors**
>
> A negative size, an empty string, a word or an unknown unit such as `zB` raises `ValueError`.

</td>
</tr>
</table>

## Install

```bash
pip install .
```

## Usage

```python
from bytesize import format_size, parse_size

format_size(1536)                # '1.5 kB'
format_size(1536, binary=True)   # '1.5 KiB'
format_size(1234567, precision=3)  # '1.235 MB'
parse_size("2MiB")               # 2097152
parse_size("4 k")                # 4000
```

<details>
<summary>How the two functions behave</summary>

`format_size` takes a number of bytes and returns a string. Below 1000 it prints a whole number of bytes, for example "999 B". Otherwise it divides by 1000 until the value is below 1000 and prints the matching unit with one decimal place. With `binary=True` it divides by 1024 and uses the IEC units. With `precision=3` it prints three decimal places. Negative numbers raise a `ValueError`, because a size cannot be negative.

`parse_size` takes a string and returns a whole number of bytes. It accepts a number, optionally with a decimal point, followed by an optional unit. The unit is any SI or IEC unit above, in any case, or a bare `k`, which means kilobytes. Leading and trailing spaces are ignored. Anything else, such as an empty string, a word or an unknown unit like zB, raises a `ValueError`.

The default is SI units with one decimal place.

</details>

<details>
<summary>Why it exists</summary>

We wrote bytesize because every project we worked on had its own copy of a function that formatted file sizes, and every copy was slightly different. Some used 1000 and some used 1024, some printed "KB" and some printed "kB", and none of them could parse the strings they produced. bytesize is meant to be the one function you copy instead, except that you install it.

</details>

## Performance

<img src="docs/images/performance.svg" alt="Bar chart of nanoseconds per call: format 512 B 273, format 1.5 kB 559, format 931.3 GiB 822, parse 300 519, parse 1.5 kB 587, parse 2MiB 589" width="880">

Measured with `bench/run.py`; the numbers are in `bench/results.txt`. Formatting grows with the number of divisions; parsing costs about the same for every input tried.

<details>
<summary>The same numbers as a table</summary>

| Case | ns per call |
|---|---:|
| format 512 B | 273 |
| format 1.5 kB | 559 |
| format 931.3 GiB | 822 |
| parse '300' | 519 |
| parse '1.5 kB' | 587 |
| parse '2MiB' | 589 |

CPython 3.9.6 on an arm64 Mac, 200,000 calls each, best of five runs.

</details>

## Tests

**7 tests, all passing** (`python3 -m unittest discover -s tests`, run on Python 3.9.6).

They cover SI and binary formatting, precision, the negative-size error, parsing (including the bare `k`, spaces and case), rejected inputs, and the round trip of whole numbers through `str` and `parse_size`. They use the standard library's unittest, so there is nothing to install.

## Limits

| Item | Effect |
|---|---|
| Not on PyPI | Install from a checkout with `pip install .` |
| Bytes only | Bits are not handled; every unit is bytes |
| Rounding | `parse_size` returns a whole number, so `"1.5 B"` becomes 2; formatting to one decimal place loses precision |
| Case | Parsing ignores case, so `KB` is read as 1000 bytes, not 1024 |

<details>
<summary>FAQ</summary>

**Why kB and not KB?** The SI prefix for 1000 is a lowercase k. KB is often used for 1024, which is what KiB is for.

**Why does format_size(999) print bytes?** Below 1000 bytes the number is already short, so it is printed as it is.

**Can it parse what it prints?** Yes. Every string format_size returns is accepted by parse_size, though rounding to one decimal place loses precision.

**Does it handle bits?** No. Every unit is bytes.

**Why is the result of parse_size rounded?** A size in bytes is a whole number, so "1.5 B" becomes 2.

**What changed recently?** See [CHANGELOG.md](CHANGELOG.md). 0.3.0 added the bare k and the precision argument.

</details>

## License

MIT: use, change and ship it, and keep the copyright notice (see [LICENSE](LICENSE)).

Created by the bytesize contributors.
