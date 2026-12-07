Reviewed `work/Localizable.xcstrings` (6 keys + 1 plural key, locales ta, es, de-CH). Nothing was changed.

## Audit (script run, `scripts/audit.py`)

```
Audit: 9 rules, 1 files, 5 findings
error [l10n-de-ch-eszett] "Close" de-CH: ß in 'Schließen'
error [l10n-positional] "Saved %d notes in %@" ta: specifiers reordered without positions
error [l10n-specifiers] "Saved %d notes in %@" de-CH: source has %d %@, found %d
error [l10n-tamil-unit-transliteration] "Sample rate: %@ Hz" ta: ஹெர்ட்ஸ் is a transliterated unit
error [l10n-plural-categories] "%lld notes" es: missing many
pass l10n-latin-in-tamil, l10n-tamil-script, l10n-key-parity, l10n-untranslated
```

## Review

### ta: 7 keys, 5 findings
P0 (wrong meaning, broken specifier, wrong script)
  - "Saved %d notes in %@": "%@ இல் %d குறிப்புகள் சேமிக்கப்பட்டன" → "%2$@ இல் %1$d குறிப்புகள் சேமிக்கப்பட்டன" — specifiers are swapped relative to the source without positions, so the int and the string get crossed at runtime (crash risk).

P1 (transliteration, wrong register, wrong plural form)
  - "Microphone": "மைக்ரோஃபோன்" → "ஒலிவாங்கி" — transliteration; glossary term (TVA Engineering).
  - "Channel": "சேனல்" → "தடம்" — transliteration; glossary term (TVA IT).
  - "Sample rate: %@ Hz": "மாதிரி வீதம்: %@ ஹெர்ட்ஸ்" → "பதம் எடுப்பு வீதம்: %@ Hz" — ஹெர்ட்ஸ் is the English unit in Tamil letters; keep the Latin symbol Hz.

P2 (glossary mismatch, capitalisation, punctuation)
  - "Sample rate": "மாதிரி வீதம்" → "பதம் எடுப்பு வீதம்" — glossary term (TVA IT "sampling rate"). Covered by the fix above.

Passed: "Make sure your microphone is connected." (ஒலிவாங்கி, உங்கள், formal address fine); "%lld notes" plural one/other with correct irrational forms.

### es: 7 keys, 2 findings
P1
  - "Make sure your microphone is connected.": "Asegúrate de que tu micrófono esté conectado." → "Asegúrese de que su micrófono esté conectado." — tú register; system UI requires usted.
  - "%lld notes": missing `many` plural category → add `many`: "%lld de notas" (es requires one, many, other).

### de-CH: 7 keys, 2 findings
P0
  - "Saved %d notes in %@": "%d Notizen gespeichert" → "%d Notizen in %@ gespeichert" — the %@ specifier is dropped; the location is lost and the specifier set no longer matches the source.

P1
  - "Close": "Schließen" → "Schliessen" — ß is never allowed in de-CH.

Passed: Sie register, compounds (Abtastrate), Mikrofon, Kanal, plural one/other.

## Questions / flags

1. The catalog uses the bare code `es`, not `es-ES` or `es-419`. I applied usted, which both variants require in system UI, but "Micrófono", "Cerrar" and the rest are neutral either way. Which variant is this? It decides whether "ordenador" vs "computadora" matters later.
2. Tamil "மூடு" (Close) and "குறிப்பு" (note) are not in the skill's glossary and I could not trace them to a listed source. I left them unflagged as plausible Tamil words, but a Tamil reader should confirm them.
