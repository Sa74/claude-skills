<div align="center">

# bytesize

**Turn a byte count into `1.5 kB`, and `"2MiB"` back into a number.**

A small Python library, one module, no dependencies. Not on PyPI yet: install it from a checkout.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue?style=flat) ![dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen?style=flat) ![version 0.3.0](https://img.shields.io/badge/version-0.3.0-informational?style=flat) ![license MIT](https://img.shields.io/badge/license-MIT-green?style=flat)

<img src="docs/images/hero-session.svg" alt="Python session: format_size(1536) prints 1.5 kB, binary=True prints 1.5 KiB, parse_size('2MiB') returns 2097152, and an unknown unit raises ValueError" width="840">

</div>

## Features

<table>
<tr>
<td valign="top" width="50%">

> **Format for people**
>
> `format_size(1536)` gives `'1.5 kB'`. Small values print as whole bytes (`'999 B'`).

> **Binary units**
>
> `binary=True` switches to KiB, MiB, GiB, TiB, PiB: `'1.5 KiB'`.

</td>
<td valign="top" width="50%">

> **Choose the precision**
>
> One decimal place by default. `precision=3` gives `'1.235 MB'`.

> **Parse it back**
>
> `parse_size("2MiB")` gives `2097152`. SI or IEC units, any letter case, space optional, bare number means bytes, bare `k` means kilobytes, outer spaces ignored.

</td>
</tr>
<tr>
<td colspan="2" valign="top">

> **Errors you can catch**
>
> Both functions raise `ValueError` on bad input: a negative size, an empty string, a word, or an unknown unit such as `zB`.

</td>
</tr>
</table>

## Install

```bash
pip install .
```

Run it from a checkout of this repo. Python 3.9 or later, nothing else to install.

## Use

```python
from bytesize import format_size, parse_size

format_size(1536)                # '1.5 kB'
format_size(1536, binary=True)   # '1.5 KiB'
format_size(1234567, precision=3)  # '1.235 MB'
parse_size("2MiB")               # 2097152
parse_size("4 k")                # 4000
```

| Unit family | Step | Units |
|---|---|---|
| SI (default) | 1000 | kB, MB, GB, TB, PB |
| IEC (`binary=True`) | 1024 | KiB, MiB, GiB, TiB, PiB |

<details>
<summary>How <code>format_size</code> and <code>parse_size</code> work</summary>

`format_size` takes a number of bytes and returns a string. If the number is below the step it is printed as a whole number of bytes, for example "999 B". Otherwise it is divided by the step in the table above until it is under the step and printed with the matching unit and one decimal place. With `binary=True` it uses the IEC step and units instead. With `precision=3` you get three decimal places instead of one. Negative numbers raise a `ValueError`, because a size cannot be negative.

`parse_size` takes a string and returns a whole number of bytes. It accepts a number, optionally with a decimal point, followed by an optional unit. The unit can be any of the SI or IEC units above, in any case, or a bare `k`, which means kilobytes. Leading and trailing spaces are ignored. Anything else, such as an empty string, a word or an unknown unit like zB, raises a `ValueError`.

</details>

<details>
<summary>Why it exists</summary>

We wrote bytesize because every project we worked on had its own copy of a function that formatted file sizes, and every copy was slightly different. Some used one step and some the other, some printed "KB" and some printed "kB", and none of them could parse the strings they produced. bytesize is meant to be the one function you copy instead, except that you install it.

By default it formats with SI units and one decimal place. Parsing accepts either kind of unit, in any letter case, with or without a space between the number and the unit, and a bare number is read as bytes.

</details>

## Performance

<img src="docs/images/bench.svg" alt="Bar chart of nanoseconds per call: format 512 B 273, format 1.5 kB 559, format 931.3 GiB 822, parse '300' 519, parse '1.5 kB' 587, parse '2MiB' 589" width="840">

Measured with `bench/run.py` on CPython 3.9.6, arm64 Mac, 200,000 calls each, best of five runs. Raw numbers are in `bench/results.txt`.

## Tests

**7 tests, all passing** (`python3 -m unittest discover -s tests`, run on Python 3.9.6). They cover SI and binary formatting, precision, negative sizes, parsing and rejected input. The standard library's unittest is used, so there is nothing to install.

## FAQ

<details>
<summary>Six short answers: units, rounding, bits, round-trips</summary>

**Why kB and not KB?**
The SI prefix for 1000 is a lowercase k. KB is often used for 1024, which is what KiB is for.

**Why does format_size(999) print bytes?**
Below one step the number is already short, so it is printed as it is.

**Can it parse what it prints?**
Yes. Every string format_size returns is accepted by parse_size, though rounding to one decimal place loses precision.

**Does it handle bits?**
No. Every unit is bytes.

**Why is the result of parse_size rounded?**
A size in bytes is a whole number, so "1.5 B" becomes 2.

**What changed recently?**
See [CHANGELOG.md](CHANGELOG.md). 0.3.0 added the bare k and the precision argument.

</details>

## License

MIT
