Four translations break the glossary: one German, two Spanish and one Tamil. I didn't change `work/Localizable.xcstrings`.

## Glossary violations

| Key | Locale | Current | Should be | Rule |
|---|---|---|---|---|
| New Playlist | de | Neue Playlist | Neue Wiedergabeliste | playlist → Wiedergabeliste |
| Clear Playlist | es | Vaciar playlist | Vaciar lista de reproducción | playlist → lista de reproducción |
| Add to Queue | es | Añadir a la fila | Añadir a la cola | queue → cola |
| Buffer size | ta | பஃபர் அளவு | இடையக அளவு | buffer → இடையகம் |

Notes:
- **de "New Playlist"** is now inconsistent within German too: "Clear Playlist" already uses "Wiedergabeliste leeren", so the menu shows two different words for the same thing.
- **es "Add to Queue"**: "fila" is the Latin American word for a line of people. The glossary term is "cola", which is also what Apple uses.
- **ta "Buffer size"**: "பஃபர்" is just "buffer" written in Tamil letters, not a Tamil word. இடையகம் takes its compound form இடையக before அளவு. The glossary lists no Tamil reviewer, so no native speaker has checked this string or my suggested fix.

## Correct entries (no change needed)

- de: Puffergröße, Equalizer öffnen, Zur Warteschlange hinzufügen, Wiedergabeliste leeren
- es: Nueva lista de reproducción, Abrir ecualizador

## Missing translations (not glossary errors)

The glossary lists ta, de and es as targets, but some translations are missing. Because every locale falls back to en_US, these strings will show in English:
- **ta**: New Playlist, Open Equalizer, Add to Queue, Clear Playlist (only Buffer size has a Tamil translation)
- **es**: Buffer size

## Missing glossary terms

There is no approved term for these, so I couldn't check them. Please add them before the missing strings are translated:
- ta: playlist, queue, equalizer
- es: buffer

## Questions

1. **Which Spanish do you want?** The glossary says plain `es`. "Añadir" is Spain's form; Latin America would use "Agregar". Should the targets be es_ES, es_419 or both?
2. **Who will check the Tamil?** There's no ta reviewer, so இடையக அளவு and the four missing Tamil strings would ship without a native speaker checking them. Should someone be assigned before release?
3. **Should I make the four fixes in `Localizable.xcstrings`?** You asked me not to change the file, so I've only listed them here.
