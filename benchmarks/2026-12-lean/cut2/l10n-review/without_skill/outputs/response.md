I reviewed all 7 keys in `work/Localizable.xcstrings` (es, ta, de-CH). Nothing is marked untranslated or stale, but there are 9 problems. The first four are bugs; the rest are quality and consistency issues.

## Bugs

1. **"Saved %d notes in %@", ta: argument order will break at runtime.**
   - The Tamil value is `%@ இல் %d குறிப்புகள் சேமிக்கப்பட்டன`. It puts `%@` before `%d`, but the call site passes the count first, then the string.
   - The `%@` will read the integer, which crashes or prints garbage.
   - Fix: use positional specifiers, `%2$@ இல் %1$d குறிப்புகள் சேமிக்கப்பட்டன`. Positional specifiers in the source string make this safer.

2. **"Saved %d notes in %@", de-CH: the `%@` placeholder is dropped.**
   - The value is `%d Notizen gespeichert`, so the "in %@" part is lost and the user never sees where the notes were saved.
   - Fix: `%d Notizen in %@ gespeichert`.

3. **"Saved %d notes in %@", all languages: no plural handling.**
   - The source uses a bare `%d`, so you get "1 notes", "Se guardaron 1 notas" and "1 Notizen".
   - Fix: add plural variations, like the `%lld notes` key already has.
   - Use `%lld` rather than `%d` for `Int` arguments, to match the other key.

4. **"%lld notes", es: the plural category `many` is missing.**
   - Spanish CLDR plurals are one / many / other. `many` applies to 1,000,000 and up ("1 millón de notas").
   - Without it, those counts fall back to `other`. Add `many` with "de notas".

## Consistency and quality

5. **Swiss German spelling: "Schließen" is wrong for de-CH.**
   - Switzerland does not use ß. It should be "Schliessen".
   - Check the other de-CH values for ß too. None of the others contain one.

6. **Register mismatch across languages.**
   - es uses informal "tú" (`Asegúrate`).
   - de-CH uses formal "Sie" (`Stellen Sie sicher`).
   - ta uses the polite imperative `-வும்`.
   - Pick one tone and apply it everywhere. Apple's macOS German UI uses the informal "du" in many places. The right choice for Swiss German is a product decision, so I won't guess.

7. **Tamil terminology is inconsistent and partly transliterated.**
   - "Microphone" is translated as `மைக்ரோஃபோன்` (a loanword). In the next string "microphone" is `ஒலிவாங்கி` (the native term).
   - "Channel" is `சேனல்` (an English transliteration). A native alternative is `தடம்`.
   - Use `ஒலிவாங்கி` for both microphone strings. For "Channel", decide on one term and keep it. `தடம்` is the usual audio-channel term, but `அலைவரிசை` (frequency band) is a different concept, so don't use it here.

8. **"Sample rate: %@ Hz", ta: the unit is transliterated.**
   - Tamil writes `ஹெர்ட்ஸ்`, while es and de-CH keep the symbol "Hz". Use "Hz" in all three, since it is an SI symbol.
   - Separately, the source uses `%@` for what is a number. Use `%lld` or `%f`, or a formatter, so the number is localised. Use a non-breaking space before "Hz".

9. **Locale coverage: only `de-CH` is provided.**
   - Users with German set to de-DE or de-AT will get the English fallback. If German is meant to cover all of them, add a base `de` and keep `de-CH` only for the Swiss differences (ß, quotation marks).
   - Likewise, `es` is generic. If you ship to Latin America, check `es-419` and the informal/formal register.

## Checked and fine

- "Close": `Cerrar`, `மூடு`, `Schliessen` (once the ß is fixed) are correct for a button label.
- Microphone es/de-CH, "Make sure your microphone is connected" es/ta, and "Channel" es/de-CH are accurate.
- `%lld notes` plural forms for ta and de-CH are correct (one/other).
- Placeholders in `Sample rate` and `%lld notes` are preserved in all languages.
