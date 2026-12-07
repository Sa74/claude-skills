# translate

Translate one string file into one or more locales, fitted to the app.

## Steps

1. **Read the context file** for locales, glossary and do-not-translate
   terms. For Tamil, read the Tamil tables (SKILL.md "Read only what the job
   needs").
2. **Read the app once** ("Fit the app" in SKILL.md): its subject, and for
   each source string where it renders, the room it has and any case
   styling. If strings are hard-coded in views rather than in a catalog,
   move them into the catalog first, and make sure each one is actually
   looked up (a `String` parameter passed to `Text` is not; it needs
   `LocalizedStringKey` or `String(localized:)`).
3. **Translate** to the rules: the app's subject vocabulary; Tamil with no
   transliteration, only Tamil script and sourced words; German compounds and
   Sie; es_ES *usted* in system UI, es_419 neutral; specifiers kept and made
   positional when word order changes; CLDR plural forms. Write each short
   label within its length budget.
4. **Flag what has no sourced word** instead of inventing one; mark it
   `needs review` in the file's comment field.
5. **Run `audit`** on the output and fix every error.
6. **Build, run once per locale and look** at every changed string (SKILL.md
   "Fit the app"). Fix truncation, wrapping and clipping, then capture
   once more. If the app can't run, say so.
7. **Write the file** in its own format, keeping keys, order and comments.

## Output

```
| Key | <locale> | <locale> | Where it renders | Fits |
```
Then: flagged terms with the reason; text that stays untranslated on the
same screens (API data, dates); audit result; what was checked on screen
(locale, screenshot path) or why it wasn't.
