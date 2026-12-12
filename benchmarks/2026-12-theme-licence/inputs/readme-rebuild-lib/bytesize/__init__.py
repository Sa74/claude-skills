"""Format byte counts for people, and parse them back."""
from __future__ import annotations

import re

__all__ = ["format_size", "parse_size"]
__version__ = "0.3.0"

_SI = ["B", "kB", "MB", "GB", "TB", "PB"]
_IEC = ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]
_FACTORS = {u.lower(): 1000 ** i for i, u in enumerate(_SI)}
_FACTORS.update({u.lower(): 1024 ** i for i, u in enumerate(_IEC)})
_FACTORS["k"] = 1000
_PATTERN = re.compile(r"^\s*([0-9]*\.?[0-9]+)\s*([a-zA-Z]*)\s*$")


def format_size(n: int, *, binary: bool = False, precision: int = 1) -> str:
    """Return n bytes as a short string: 1536 -> '1.5 kB', or '1.5 KiB' with binary=True."""
    if n < 0:
        raise ValueError("size cannot be negative")
    base, units = (1024, _IEC) if binary else (1000, _SI)
    value, i = float(n), 0
    while value >= base and i < len(units) - 1:
        value /= base
        i += 1
    if i == 0:
        return f"{n} B"
    return f"{value:.{precision}f} {units[i]}"


def parse_size(text: str) -> int:
    """Return the byte count for '1.5 kB', '2MiB', '300' or '4 k'. Raises ValueError otherwise."""
    m = _PATTERN.match(text)
    if not m:
        raise ValueError(f"not a size: {text!r}")
    number, unit = float(m.group(1)), m.group(2).lower() or "b"
    if unit not in _FACTORS:
        raise ValueError(f"unknown unit: {m.group(2)!r}")
    return round(number * _FACTORS[unit])
