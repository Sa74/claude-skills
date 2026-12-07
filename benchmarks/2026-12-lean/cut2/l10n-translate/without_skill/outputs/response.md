Translated all 10 strings into Tamil (ta), Swiss German (de-CH) and Castilian Spanish (es). Output: `outputs/Localizable.xcstrings` (valid JSON, original keys, comments and English plural entry preserved).

Choices you may want to check:
- **Plural string** (`%lld minutes left`): added `one`/`other` variations for all three languages. Spanish has no separate `many` form for this count, so I left it out.
- **de-CH**: formal "Sie", Swiss spelling (no ß: "Schliessen", "Puffergrösse"), Swiss quotation marks «».
- **es**: Spain Spanish, informal "tú" for the permission text, "búfer", «» quotes. "Volumen: %lld %%" uses a space before the percent sign, which is the Spanish convention.
- **ta**: avoided English loanwords (e.g. ஒலிவாங்கி for microphone, இடையகம் for buffer, நேரங்காட்டி for timer). Some of these terms are less familiar than the English ones in everyday use, so a native reviewer should confirm them.
- All translations are marked `translated`. I did not have a native speaker review them.
