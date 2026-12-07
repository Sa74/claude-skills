# translate

Translate one string file into one or more locales.

## Steps

1. **Read the context file** for locales, glossary and do-not-translate
   terms, and the rules in SKILL.md for each target language.
2. **Read each source string in place:** its key, its comment, where it
   appears (button, alert, menu, settings). Register depends on the surface
   (SKILL.md "Surface-Level Register").
3. **Translate** to the rules: Tamil with no transliteration and only Tamil
   script; German compounds and formal address; es_ES formal (*usted*) in
   system UI; es_419 neutral; format specifiers kept, made positional when
   word order changes; plural forms per CLDR in `.stringsdict` or
   `.xcstrings` variations.
4. **Flag what has no sourced word** instead of inventing one (SKILL.md
   Tamil "Sources"); mark it `needs review` in the file's comment field.
5. **Run `audit`** on the output and fix every FAIL.
6. **Write the file** in its own format, keeping keys, order and comments.

## Output

The file(s) written, keys translated per locale, every flagged term with
the reason, and the audit result.
