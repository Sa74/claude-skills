Translated all 9 strings into Tamil (ta), Swiss German (de-CH) and Castilian Spanish (es). Result: `outputs/Localizable.xcstrings` (valid JSON, English source and comments untouched, all new entries marked `translated`).

Choices worth checking:
- **Plurals:** "%lld minutes left" has plural variations for each language. Spanish also has a `many` form (CLDR category for millions); Tamil and Swiss German use `one`/`other`.
- **Tamil:** native vocabulary, no English loanwords (e.g. ஒலிவாங்கி for microphone, இடையகம் for buffer). "Hz" is kept as the unit.
- **de-CH:** no ß ("Schliessen", "Puffergrösse"), Swiss guillemets «%@», and formal "Sie" address.
- **es:** informal "tú" address (the Apple Spain convention), «%@» quotes, and "Volumen: %lld %%" with a space before the percent sign.
- Placeholders (`%@`, `%lld`, `%%`) are preserved. "Allow notifications" uses "Mitteilungen" in de-CH, matching Apple's wording.

I did not have a native-speaker review; the Tamil strings in particular are worth a quick read by one.
