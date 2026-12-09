# audit

Mechanical checks you can prove with a script. Report every hit with file,
key and locale; never report a pass you did not run.

## 1. Run the script

```bash
python3 <this skill's directory>/scripts/audit.py [path] --keep "<App Name>"
```

Point it at the project folder, not only the string file: it then reads the
Swift code to find where each key renders. A key in fixed room (tab item,
segment, toolbar, fixed width, one line) gets `l10n-fixed-room`; a key with
the full width gets no length warning at all. Use `--src <folder>` when the
strings and the code live apart.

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
| `l10n-fixed-room` | A key that renders in fixed room (found in the Swift code): see it on screen | warning |

A finding that is right to keep (a name, a symbol) gets
`errata-disable <rule-id>` in the key's comment, or the term goes on
the `--keep` list and into the context file.

## 2. By hand

- **Do-not-translate terms changed:** names on the list present unchanged
  wherever the source has them.
- **Every `l10n-untranslated` warning:** a name or symbol is fine; anything
  else is a missing translation.
- **Every `l10n-length` warning:** find where the string renders. If it has
  the room (free-flowing text, a row that wraps by design), keep it;
  otherwise use the shorter native phrase, with nothing of its meaning cut.
- **Every `l10n-fixed-room` warning:** see the label on screen in each
  locale, or list it as not checked.

If Python is not available, run the same checks by reading the files and say so.

## Output

```
Audit: 11 rules, <n> files, <locales>
error [l10n-specifiers] Localizable.xcstrings:41 "device_error" ta: source has %@ %d, found %@
error [l10n-latin-in-tamil] Localizable.xcstrings:88 "buffer_label" ta: Latin Buffer in 'Buffer அளவு'
pass l10n-de-ch-eszett
...
```
