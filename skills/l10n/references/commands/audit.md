# audit

Mechanical checks you can prove with a script. Run them on the path given
(default: every string file). Report every hit with file, key and locale;
never report a pass you did not run.

## Checks

| # | Rule (SKILL.md) | Check |
|---|---|---|
| 1 | Format Specifier Preservation | Each translation has the same multiset of specifiers as its source (`%@`, `%d`, `%lld`, `%1$@`…) |
| 2 | Positional specifiers | When a translation reorders specifiers, they are positional (`%1$@`) |
| 3 | Zero Latin Characters (Tamil) | `[A-Za-z]` in a `ta` string outside specifiers, unit symbols and do-not-translate names |
| 4 | Script Rules (Tamil) | Characters outside U+0B80–U+0BFF, ASCII digits, punctuation and spaces (Devanagari, Grantha, Cyrillic) |
| 5 | de_CH | `ß` in any `de_CH` string |
| 6 | Stringsdict plurals | Each plural rule has the CLDR categories its locale needs (es: one, many, other) |
| 7 | Key parity | Keys in the source locale missing from a target, and keys only in a target |
| 8 | Do-not-translate | Names on the list (SKILL.md and project file) present unchanged where the source has them |
| 9 | Unit symbols | `ஹெர்ட்ஸ்`, `கிலோஹெர்ட்ஸ்`, `டெசிபெல்` in Tamil strings |
| 10 | Empty or untranslated | Target string empty or identical to the source (outside names and symbols) |

Write a short script for checks 1–7 rather than reading by eye; Python's
`plistlib` reads `.stringsdict`, `json` reads `.xcstrings`.

## Output

```
Audit: 10 checks, <n> strings, <locales>
FAIL 1 specifiers: Localizable.xcstrings "device_error" ta: source %@ %d, found %@
FAIL 3 Latin in Tamil: "buffer_label" ta: "Buffer அளவு"
pass 5 de_CH ß
...
```
