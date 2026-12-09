# init

Find the project's strings and save how it localises to
`.skill-context/l10n.md` at the project root.

## Steps

1. **Detect.** Find string files: `*.xcstrings`, `*.lproj/*.strings`,
   `*.stringsdict`, `*.xliff`. Read `knownRegions` and the development
   region from the Xcode project. Count keys per locale. Note the app's
   subject and its own vocabulary, and strings still hard-coded in views.
   Run `scripts/audit.py <project>` and note every key it reports in fixed
   room (SKILL.md "Fit the app"), with the screen it lives on.
2. **Ask in one batch,** with a proposed answer each: target locales,
   fallback chain (SKILL.md "Locales"), product terms that are
   never translated (the app name, feature names), project terms with a
   fixed translation, and who reads Tamil or German before release.
3. **Write the file** and show it.

## File format

```markdown
# Localisation: <project>
Updated: <date>

App: <what it is for, one line>. Subject terms: <trailer, series, ...>
Runs in: <simulator / device / previews / can't run here>
Fixed room: <key> (<tab item / segment / fixed width / one line>, <screen>), ...
Source locale: <en_US>
Targets: <locale>, ...
Fallbacks: <locale> → <locale>
String files:
- <path> (<format>, <n> keys)

## Do not translate (project)
- <term>

## Project glossary
| Term | Locale | Translation | Source |
|---|---|---|---|

## Reviewers
- <locale>: <who checks it before release, or "none">
```

End with the next step: `translate` for missing keys, otherwise `audit`.
