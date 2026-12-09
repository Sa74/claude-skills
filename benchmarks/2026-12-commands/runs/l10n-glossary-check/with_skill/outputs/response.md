Glossary check of `work/Localizable.xcstrings` found 4 mismatches out of 10 translated strings. One is Tamil and three are German or Spanish. I didn't change the file.

The check used the base glossary plus the project glossary in `.skill-context/l10n.md`. All 5 source strings contain a glossary term: playlist, queue, equalizer or buffer.

## Mismatches

| Key | Locale | Term | Expected | Found |
|---|---|---|---|---|
| Buffer size | ta | buffer | இடையக அளவு (இடையகம், TVA IT) | பஃபர் அளவு |
| New Playlist | de | playlist | Neue Wiedergabeliste | Neue Playlist |
| Add to Queue | es | queue | Añadir a la cola | Añadir a la fila |
| Clear Playlist | es | playlist | Vaciar lista de reproducción | Vaciar playlist |

- **Buffer size (ta)** is the most serious. பஃபர் is a transliteration, and the glossary lists it under "WRONG (transliterated)". The sourced word is இடையகம்.
- **Add to Queue (es):** "fila" is a real word, but the project glossary sets "cola" (Apple's term). "Añadir" is already Spain usage, so "cola" also matches the rest of the string.
- **New Playlist (de)** and **Clear Playlist (es)** leave the English word in. The same file already uses the glossary words elsewhere ("Wiedergabeliste leeren", "Nueva lista de reproducción"), so each term is translated two different ways in the app.

## Matches

| Key | Locale | Term | Expected | Found |
|---|---|---|---|---|
| New Playlist | es | playlist | lista de reproducción | Nueva lista de reproducción |
| Buffer size | de | buffer | Puffer / Puffergröße | Puffergröße |
| Open Equalizer | de | equalizer | Equalizer | Equalizer öffnen |
| Open Equalizer | es | equalizer | ecualizador | Abrir ecualizador |
| Add to Queue | de | queue | Warteschlange | Zur Warteschlange hinzufügen |
| Clear Playlist | de | playlist | Wiedergabeliste | Wiedergabeliste leeren |

## Not checked

- **Missing translations:** there is no Tamil for New Playlist, Open Equalizer, Add to Queue or Clear Playlist, and no Spanish for Buffer size. ta and es are both listed targets. For Buffer size (es), the base glossary gives "Tamaño del búfer".
- **Tamil glossary gaps:** neither glossary has a Tamil word for playlist, queue or equalizer. Before those strings are translated, each needs a sourced entry, added with `/l10n glossary add`. A term with no source gets flagged rather than coined. There is no Tamil reviewer on record.
- **Length:** the fixes are longer than what's there now. "Neue Wiedergabeliste" is 20 characters, against a 30% budget of about 16 for "New Playlist". "Vaciar lista de reproducción" is 28. The work folder has no source code, so I couldn't see where these strings render. If either one sits in a fixed-width slot (menu bar item, toolbar button, sidebar row), check it on screen. If it's too long, use a shorter phrase a native app would use, not the English word.

## Next

To apply the 4 fixes to the catalog, say so and I'll update it and run the audit script. To fill in the missing ta and es strings, run `/l10n translate work/Localizable.xcstrings ta,es`.
