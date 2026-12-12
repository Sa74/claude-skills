<div align="center">

# bytesize

**Turn a byte count into `1.5 kB`, and `"2MiB"` back into a byte count.**

A Python library, single module, no dependencies. Not on PyPI yet: install it from a checkout.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue?style=flat)
![dependencies none](https://img.shields.io/badge/dependencies-none-lightgrey?style=flat)
![version 0.3.0](https://img.shields.io/badge/version-0.3.0-informational?style=flat)
![license MIT](https://img.shields.io/badge/license-MIT-green?style=flat)

<img src="docs/images/example-run.svg" alt="A Python session: format_size(1536) returns '1.5 kB', with binary=True '1.5 KiB', with precision=3 on 1234567 '1.235 MB'; parse_size('2MiB') returns 2097152 and parse_size('4 k') returns 4000" width="760">

</div>

## Install

```bash
pip install .
```

Run it from a checkout of this repo. Requires Python 3.9 or later.

## Features

<table>
<tr>
<td valign="top" width="50%">

> **📏 Readable sizes**
>
> `format_size(n)` returns a short string. Below 1000 it prints whole bytes (`999 B`); above, one decimal place of the matching SI unit (kB, MB, GB, TB, PB).

> **🔢 Binary units**
>
> `binary=True` divides by 1024 and uses KiB, MiB, GiB, TiB, PiB.

</td>
<td valign="top" width="50%">

> **🎚 Precision**
>
> `precision=3` gives three decimals instead of one: `1.235 MB`.

> **🔄 Parse it back**
>
> `parse_size(text)` reads a number plus an optional unit, SI or IEC, in any letter case, with or without a space. A bare number is bytes; a bare `k` is kilobytes.

</td>
</tr>
<tr>
<td valign="top" colspan="2">

> **🛡 Strict errors**
>
> A negative size, an empty string, a word or an unknown unit such as `zB` raises `ValueError`.

</td>
</tr>
</table>

<details>
<summary>How formatting and parsing work</summary>

`format_size` divides by the unit base (decimal, or binary with `binary=True`) until the value is below the base, then prints it with the matching unit and `precision` decimals. Default is SI with one decimal place.

`parse_size` accepts a number, optionally with a decimal point, followed by an optional unit: any SI or IEC unit in any case, or a bare `k`. Leading and trailing spaces are ignored. The result is rounded to a whole number of bytes.

Why it exists: every project we worked on had its own copy of a function that formatted file sizes, and every copy differed. Some used decimal steps and some binary, some printed "KB" and some "kB", and none could parse the strings they produced. bytesize is the one function you copy, except that you install it.

</details>

## Performance

| Case | ns per call |
|---|---:|
| format 512 B | 273 |
| format 1.5 kB | 559 |
| format 931.3 GiB | 822 |
| parse '300' | 519 |
| parse '1.5 kB' | 587 |
| parse '2MiB' | 589 |

Measured with `bench/run.py` on CPython 3.9.6, arm64 Mac, 200,000 calls each, best of five runs. Raw output: `bench/results.txt`.

## Tests

**7 tests, all pass** (`python3 -m unittest discover -s tests`, run on Python 3.9.6). Standard-library `unittest`, nothing to install. They cover SI and binary formatting, `precision`, the negative-size error, parsing, rejected input and a bytes round trip through `parse_size`.

## Limits

| Item | Effect |
|---|---|
| Rounding at a unit boundary | `format_size(999950)` returns `1000.0 kB`, not `1.0 MB` |
| Sizes above the largest unit | Stay in PB: `format_size(10**20)` returns `100000.0 PB` |
| Rounding in `parse_size` | Half rounds to even: `"1.5 B"` and `"2.5 B"` both give 2 |
| Bits | Not handled; every unit is bytes |
| PyPI | Not published; install from a checkout |

<details>
<summary>FAQ</summary>

**Why kB and not KB?** The SI prefix for 1000 is a lowercase k. KB is often used for 1024, which is what KiB is for.

**Why does `format_size(999)` print bytes?** Below 1000 bytes the number is already short, so it is printed as it is.

**Can it parse what it prints?** Yes. Every string `format_size` returns is accepted by `parse_size`, though rounding to one decimal place loses precision.

**Does it handle bits?** No. Every unit is bytes.

**Why is the result of `parse_size` rounded?** A size in bytes is a whole number, so "1.5 B" becomes 2.

**What changed recently?** See [CHANGELOG.md](CHANGELOG.md). 0.3.0 added the bare `k` and the `precision` argument.

</details>

## License

MIT
