I found 7 problems in `work/Localizable.xcstrings`: 4 will show up wrong at runtime, 3 are lower priority. I checked every specifier and every non-ASCII code point by script and changed nothing.

## Will break or look wrong at runtime

| # | Key | Locale | Problem | Fix |
|---|-----|--------|---------|-----|
| 1 | `Connected to %@` | `ta` | **Missing format specifier.** The value is `இணைக்கப்பட்டது` with no `%@`, so the device name is silently dropped. It's marked `translated`, so Xcode won't flag it. | Put `%@` back, e.g. `%@ உடன் இணைக்கப்பட்டது` |
| 2 | `Playlists` | `ta` | **Wrong script, invisible.** `பட்டியல்கள्` ends in U+094D DEVANAGARI SIGN VIRAMA, not U+0BCD TAMIL SIGN VIRAMA (புள்ளி). Fonts may render it as a stray Hindi mark or a dotted circle, and search and comparison break. | Replace the last character with U+0BCD: `பட்டியல்கள்` |
| 3 | `Buffer size` | `ta` | **Wrong script.** `Buffer அளவு` puts a Latin word inside a Tamil string. | Use a Tamil term, e.g. `இடையகத்தின் அளவு` / `இடையக அளவு` |
| 4 | `Close` | `de-CH` | **Wrong orthography for the locale.** `Schließen` uses ß, which Swiss German does not use. The file already uses `Puffergrösse` correctly in the same locale, so this one is inconsistent. | `Schliessen` |

## Missing keys or untranslated values

| # | Key | Locale | Problem |
|---|-----|--------|---------|
| 5 | `Settings` | `de-CH` | **Missing localization.** `ta` and `es` have one, `de-CH` doesn't, so Swiss German users see English "Settings". Suggested: `Einstellungen`. |
| 6 | `Equalizer` | `es` | **Untranslated.** The value is identical to the English source but marked `translated`. Suggested: `Ecualizador`. (`de-CH` `Equalizer` is the correct German word and needs no change.) |

## Plural forms

| # | Key | Locale | Problem |
|---|-----|--------|---------|
| 7 | `%lld songs` | `es` | Only `one` and `other` are present. CLDR (and Xcode's plural editor) also give Spanish a `many` category, used for large round numbers like 1 000 000 ("1 millón **de** canciones"). Without it Xcode falls back to `other`, so `%lld canciones` still renders acceptably. Low severity, but Xcode may report the variation as incomplete. Add `many` = `%lld de canciones` or copy `other`. |

The `ta` (`one`/`other`) and `de-CH` (`one`/`other`) plurals are complete, and every plural variant keeps `%lld`.

## Checked and clean
- Format specifiers: `Sample rate: %@ Hz` (all 3 locales), `Connected to %@` (`de-CH`, `es`) and all 6 plural variants keep the same specifiers as the source. No `%d`/`%lld` or `%@`/`%s` mix-ups.
- Scripts: apart from #2 and #3, every `ta` value is pure Tamil block (U+0B80 to U+0BFF), and the `de-CH` and `es` values contain only Latin script.
- The JSON is valid.

Not covered: translation quality and terminology, apart from what's noted above. That's outside a mechanical check.
