# Review of work/Localizable.xcstrings

Seven keys, three locales (es, ta, de-CH). I found 3 definite bugs, 4 likely problems and a few lower-priority notes.

## Definite bugs

1. **de-CH, "Saved %d notes in %@": the `%@` is missing.**
   - Current value: `%d Notizen gespeichert`.
   - The "in <place>" part is gone, so the user loses information. It also drops a format argument the caller still passes.
   - Fix: `%d Notizen in %@ gespeichert`.

2. **ta, "Saved %d notes in %@": the arguments are reordered without positional specifiers.**
   - Current value: `%@ இல் %d குறிப்புகள் சேமிக்கப்பட்டன`.
   - The Tamil puts `%@` first, but the caller passes `%d` then `%@`. At runtime a `%@` will read an integer, which gives garbage or a crash.
   - Fix: `%2$@ இல் %1$d குறிப்புகள் சேமிக்கப்பட்டன`.

3. **de-CH uses "ß" in "Schließen" (Close).**
   - Swiss Standard German does not use ß, so de-CH should read `Schliessen`.
   - Check every de-CH string for ß as you add more.

## Likely problems

4. **Inconsistent Tamil term for "microphone".**
   - "Microphone" uses the transliteration `மைக்ரோஃபோன்`.
   - "Make sure your microphone is connected." uses the native word `ஒலிவாங்கி`.
   - Pick one term and use it everywhere. Use `ஒலிவாங்கி` if you want to avoid loanwords.

5. **Tamil loanwords and transliterations.**
   - `சேனல்` (Channel) is an English transliteration.
   - `மைக்ரோஃபோன்` (see item 4) is also a transliteration.
   - `ஹெர்ட்ஸ்` is a transliteration of Hz, while es and de-CH keep "Hz".
   - Tamil `சேனல்` could be `தடம்` or `அலைவரிசை`, depending on the audio sense you mean.
   - Make the unit consistent: either keep "Hz" everywhere, or confirm that Tamil spells it out on purpose.
   - If your Tamil style rule is "no transliterated English", these need replacing.

6. **"Saved %d notes in %@" is not pluralised in any language.**
   - The sibling key `%lld notes` has plural variations, but this one does not.
   - With a count of 1 the result is "Se guardaron 1 notas", "1 Notizen gespeichert" and "1 குறிப்புகள்".
   - Convert it to a plural variation (one/other). Both strings need the `%@` placeholder, so item 1 applies to each variant.

7. **Formality register is inconsistent across locales.**
   - es uses informal tú ("Asegúrate", "tu").
   - de-CH uses formal Sie ("Stellen Sie sicher", "Ihr").
   - This is conventional for Apple (es-tú, de-Sie), but confirm both choices are intentional. Also confirm the Tamil polite form `உங்கள்`/`-வும்` matches your tone.

## Lower priority

8. **Spanish plural categories are incomplete.** CLDR `es` has `one`, `many` and `other`. The `many` category applies to 1,000,000 and up ("1 000 000 de notas"). Add `many` with `%lld de notas`, or accept the minor edge case.
9. **Format specifier mismatch.** The plural key uses `%lld`, while "Saved %d notes…" uses `%d`. Make them match the Swift `Int` argument you actually pass (`%lld`). `"Sample rate: %@ Hz"` uses `%@` for what is presumably a number. Use `%lld` or `%.0f`, or make sure a formatted string is passed, so the number is localised correctly.
10. **No base `de` and no `es-419`.** de-CH is the only German locale. Users in Germany and Austria fall back to English unless a `de` entry exists. Add `de` as the base and keep de-CH only for the differences. The same applies to Spanish regions beyond `es`.
11. **No translator comments on ambiguous keys.** "Channel" (audio channel vs. chat or TV channel), "Close" (verb vs. adjective) and "Microphone" (device vs. permission) need comments to avoid wrong translations.
12. **Minor Tamil note.** `மூடு` (Close) is the bare imperative. UI buttons often use the polite `மூடுக` or the noun form, depending on your style guide.

## Looks fine

- "Microphone" and "Channel" in es and de-CH.
- "Make sure your microphone is connected." in es and de-CH (apart from register, item 7).
- es "Se guardaron %d notas en %@" and "Frecuencia de muestreo: %@ Hz".
- All plural variants for `%lld notes` in de-CH and ta (one/other is correct for both).
- All entries are marked `translated`.
