# glossary

`add <term>`: add a term to the project glossary.
`check <file|term>`: check translations against the glossary.

## add

1. **Find a source** for each target language (references/languages/ta.md "Sources": for
   Tamil, the Tamil Virtual Academy glossary, the Tamil Lexicon or Tamil
   Wiktionary). No source means no entry: record the term as `flag` for a
   native reader instead.
2. **Write the row** to the project glossary in `.skill-context/l10n.md`:
   term, locale, translation, source. Never edit references/glossary.md
   from a project.

## check

1. **List glossary terms** (references/glossary.md plus the project file) that appear in
   the source strings.
2. **For each translated string** containing one, check the translation uses
   the glossary word.

## Output

For `add`: the row added, or the flag and why. For `check`: a table of key,
term, expected, found.
