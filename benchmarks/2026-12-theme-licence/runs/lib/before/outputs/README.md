<div align="center">

# bytesize

**Turn a byte count into `1.5 kB`, and `"2MiB"` back into a number.**

A small Python library: one module, no dependencies. Not on PyPI yet; install it from a checkout.

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776ab?style=flat) ![dependencies 0](https://img.shields.io/badge/dependencies-0-brightgreen?style=flat) ![license MIT](https://img.shields.io/badge/license-MIT-blue?style=flat) ![version 0.3.0](https://img.shields.io/badge/version-0.3.0-informational?style=flat)

<img src="docs/images/hero-session.svg" alt="A Python session: format_size(1536) returns '1.5 kB', with binary=True '1.5 KiB', with precision=3 on 1234567 '1.235 MB'; parse_size('2MiB') returns 2097152 and parse_size('4 k') returns 4000" width="760">

</div>

We wrote bytesize because every project we worked on had its own file-size formatter, each slightly different (1000 or 1024, `KB` or `kB`), and none could parse what it printed. This is the one to install instead of copying.

## Features

<table>
<tr valign="top">
<td width="50%">

> **📏 `format_size`**
>
> Bytes in, short string out. Below 1000 it prints whole bytes (`999 B`); above, one decimal place by default. `precision=3` changes the decimals.

> **🔢 SI and binary units**
>
> SI units (`kB` to `PB`) by default. `binary=True` switches to IEC units (`KiB` to `PiB`).

</td>
<td width="50%">

> **🔍 `parse_size`**
>
> String in, whole bytes out. Takes either unit family, any letter case, a space or none, and a bare number as bytes. A bare `k` means kilobytes.

> **🚫 Strict errors**
>
> Negative sizes, empty strings, words and unknown units such as `zB` raise `ValueError`.

</td>
</tr>
</table>

## Install

```bash
pip install .
```

Run it from the repository root. Needs Python 3.9 or later.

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
<summary>How each function behaves</summary>

**`format_size`** takes a number of bytes and returns a string. If the number is below 1000 it is printed as a whole number of bytes, for example "999 B". Otherwise it is divided by 1000 until it is below 1000 and printed with the matching unit and one decimal place. With `binary=True` it divides by 1024 instead and uses the IEC units. With `precision=3` you get three decimal places instead of one. Negative numbers raise a `ValueError`, because a size cannot be negative.

**`parse_size`** takes a string and returns a whole number of bytes. It accepts a number, optionally with a decimal point, followed by an optional unit. The unit can be any of the SI or IEC units above, in any case, or a bare `k`, which means kilobytes. Leading and trailing spaces are ignored. Anything else, such as an empty string, a word or an unknown unit like zB, raises a `ValueError`.

</details>

## Performance

<img src="docs/images/bench.svg" alt="Bar chart of nanoseconds per call: format 512 B 273, format 1.5 kB 559, format 931.3 GiB 822, parse '300' 519, parse '1.5 kB' 587, parse '2MiB' 589" width="760">

Measured with `bench/run.py` on CPython 3.9.6 on an arm64 Mac, 200,000 calls each, best of five runs. Raw numbers are in `bench/results.txt`.

## Tests

**7 tests, all passing** (`Ran 7 tests in 0.000s`, run on Python 3.9.6). They cover SI and binary formatting, `precision`, negative input, parsing, rejected strings and round trips of whole numbers. The standard library's unittest is used, so there is nothing to install:

```bash
python3 -m unittest discover -s tests
```

## FAQ

| Question | Answer |
|---|---|
| Why kB and not KB? | The SI prefix for 1000 is a lowercase k. KB is often used for 1024, which is what KiB is for. |
| Why does `format_size(999)` print bytes? | Below 1000 bytes the number is already short, so it is printed as it is. |
| Can it parse what it prints? | Yes. Every string `format_size` returns is accepted by `parse_size`, though rounding to one decimal place loses precision. |
| Does it handle bits? | No. Every unit is bytes. |
| Why is the result of `parse_size` rounded? | A size in bytes is a whole number, so "1.5 B" becomes 2. |
| What changed recently? | See [CHANGELOG.md](CHANGELOG.md). 0.3.0 added the bare k and the precision argument. |

## License

MIT. See [LICENSE](LICENSE).
