Audit failed: 8 errors and 7 warnings in `work/Localizable.xcstrings` (8 keys, locales `ta`, `de-CH`, `es`). I ran `scripts/audit.py` on it. No `.skill-context/l10n.md` exists, so only the skill's built-in do-not-translate list was used. I haven't changed the file.

```
Audit: 10 rules, 1 file, ta de-CH es
error [l10n-specifiers] Localizable.xcstrings:4 "Connected to %@" ta: source has %@, found none
error [l10n-latin-in-tamil] Localizable.xcstrings:26 "Buffer size" ta: Latin Buffer in 'Buffer அளவு'
error [l10n-tamil-unit-transliteration] Localizable.xcstrings:48 "Sample rate: %@ Hz" ta: ஹெர்ட்ஸ் is a transliterated unit; keep Hz
error [l10n-de-ch-eszett] Localizable.xcstrings:70 "Close" de-CH: ß in 'Schließen'; Swiss German writes ss
error [l10n-plural-categories] Localizable.xcstrings:92 "%lld songs" es: missing plural category many
error [l10n-key-parity] Localizable.xcstrings:150 "Settings" has no de-CH translation
error [l10n-tamil-script] Localizable.xcstrings:188 "Playlists" ta: Devanagari virama ् (U+094D) at the end of 'பட்டியல்கள्'
warning [l10n-length] Localizable.xcstrings:26 "Buffer size" es: 16 chars, budget 15
warning [l10n-length] Localizable.xcstrings:48 "Sample rate: %@ Hz" es: 27 chars, budget 21
warning [l10n-length] Localizable.xcstrings:70 "Close" de-CH: 9 chars, budget 7
warning [l10n-length] Localizable.xcstrings:92 "%lld songs" es plural.other: 10 chars, budget 8
warning [l10n-length] Localizable.xcstrings:188 "Playlists" de-CH: 16 chars, budget 12
warning [l10n-length] Localizable.xcstrings:188 "Playlists" es: 22 chars, budget 12
warning [l10n-untranslated] Localizable.xcstrings:166 "Equalizer" de-CH: same as source
warning [l10n-untranslated] Localizable.xcstrings:166 "Equalizer" es: same as source
pass l10n-positional
```

## Fixes for the errors

| Key | Locale | Now | Fix |
|---|---|---|---|
| Connected to %@ | ta | இணைக்கப்பட்டது (device name missing) | %@ உடன் இணைக்கப்பட்டது |
| Buffer size | ta | Buffer அளவு | இடையக அளவு (skill glossary; இடையகம் is from TVA IT) |
| Sample rate: %@ Hz | ta | …%@ ஹெர்ட்ஸ் | …%@ Hz |
| Close | de-CH | Schließen | Schliessen |
| %lld songs | es | one, other | Add `many`: %lld canciones. Spanish uses it for millions ("1 000 000 de canciones"). |
| Settings | de-CH | (none) | Einstellungen. There's no `de` in the catalog, so Swiss users get English now. |
| Playlists | ta | பட்டியல்கள் + U+094D | Delete the last character (Devanagari virama). It looks the same as the Tamil ் (U+0BCD), but it's a different character, and fonts and search treat it differently. |

## By hand

- **Untranslated "Equalizer":** de-CH is fine because German uses *Equalizer* as the standard term. es is a missing translation: use *Ecualizador*.
- **Length warnings:** the catalog is all I have. There's no app code here, so I can't see where these strings appear or how much room they get. I also can't run the app, so nothing has been checked on screen. The strings most at risk if they sit in a fixed slot (tab, sidebar row, button):
  - es "Listas de reproducción" (22 chars): if it's a tab or sidebar title, use *Listas*.
  - de-CH "Wiedergabelisten" (16 chars): if it's a tab, use *Playlists*, which German apps also use.
  - es "Frecuencia de muestreo: %@ Hz" (27 chars): fine in a free-text row. In a fixed label, use *Muestreo: %@ Hz*.
  - de-CH "Schliessen" (10 chars after the fix) and es "Tamaño del búfer": only a problem on narrow buttons.
  - "%lld canciones" (14 chars when the number has 4 digits): only a problem in a tight count column.
- **Do-not-translate terms:** the source strings contain none. No context file lists the app name, so I couldn't check it.

## Outside the mechanical checks

These aren't audit failures:

- ta "Sample rate" is translated as மாதிரி வீதம். The skill glossary has பதம் எடுப்பு வீதம்.
- de-CH uses "Song/Songs".

To check wording and register, type `/l10n review work/Localizable.xcstrings`. To check the terms against the glossary, type `/l10n glossary check work/Localizable.xcstrings`.

If you want me to apply the fixes in the table, say so and I'll rerun the audit afterwards.
