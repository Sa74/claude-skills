# audit

Mechanical checks you can prove with a script. Report every hit with file,
key and locale; never report a pass you did not run.

## 1. Run the script

```bash
python3 <this skill's directory>/scripts/audit.py [path] --keep "<App Name>"
```

It reads `.xcstrings`, `.strings` and `.stringsdict` (locales from the
catalog or the `<locale>.lproj` folder). Pass every do-not-translate term from
`.skill-context/l10n.md` as `--keep` (or one per line with `--keep-file`);
the skill's own Do-Not-Translate list is built in. No dependencies beyond
Python 3.9.

| Rule | Skill rule | Severity |
|---|---|---|
| `l10n-specifiers` | Format Specifier Preservation | error |
| `l10n-positional` | Positional specifiers when order changes | error |
| `l10n-latin-in-tamil` | Zero Latin Characters (Tamil) | error |
| `l10n-tamil-script` | Script Rules (Tamil) | error |
| `l10n-tamil-unit-transliteration` | Unit Symbols | error |
| `l10n-de-ch-eszett` | de_CH | error |
| `l10n-plural-categories` | CLDR plural categories (es: one, many, other) | error |
| `l10n-key-parity` | Every key in every locale | error |
| `l10n-length` | Short label over its length budget (source +30% de/es, +60% ta, +20% en) | warning |
| `l10n-untranslated` | Target identical to source | warning |

A finding that is right to keep (a name, a symbol) gets
`claude-skills-disable <rule-id>` in the key's comment, or the term goes on
the `--keep` list and into the context file.

## 2. By hand

- **Do-not-translate terms changed:** names on the list present unchanged
  wherever the source has them.
- **Every `l10n-untranslated` warning:** a name or symbol is fine; anything
  else is a missing translation.
- **Every `l10n-length` warning:** find where the string renders. If it has
  the room (free-flowing text, a row that wraps by design), keep it;
  otherwise use the shorter native phrase.

If Python is not available, run the same checks by reading the files and say so.

## Output

```
Audit: 9 rules, <n> files, <locales>
error [l10n-specifiers] Localizable.xcstrings:41 "device_error" ta: source has %@ %d, found %@
error [l10n-latin-in-tamil] Localizable.xcstrings:88 "buffer_label" ta: Latin Buffer in 'Buffer அளவு'
pass l10n-de-ch-eszett
...
```
