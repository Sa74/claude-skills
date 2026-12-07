# Tamil (ta, ta_IN, ta_LK)

Classical Tamil (செந்தமிழ்) only. ta_LK shares ta_IN; flag Sri Lankan idiom
where it differs. Address the user as நீங்கள் (never நீ): „உங்கள்
அமைப்புகளைச் சரிபார்க்கவும்". Tamil has no case.

## The transliteration trap

The most common failure is writing an English word in Tamil script instead
of using the Tamil word. It reads as gibberish to a Tamil reader. Unsure of
a term: look it up in the Tamil tables of `references/glossary.md` (read
them before writing any Tamil), then in the sources below. If no source has a word, do
not build one: keep the source term and flag the string for a Tamil reader.
Never write the English word phonetically.

**Self-check:** read every Tamil string back. If you hear an English word,
you transliterated. Replace it.

## Sources

Every Tamil word comes from a published source:

- **TVA**: Tamil Virtual Academy technical glossary (tamilvu.org), subject in
  brackets. For software, read the Information Technology column first;
  other subjects give other senses ("kernel" in Agriculture is a grain).
- **Lexicon**: University of Madras Tamil Lexicon.
- **Wiktionary**: ta.wiktionary.org.
- **Composed**: a phrase translated word by word from sourced words, e.g.
  ஒலிச்சாதனம் = ஒலி (audio) + சாதனம் (device). Composing a phrase is
  translation. Building a new word for a single term is not, and is never
  allowed.

A glossary row marked **flag** has no settled word: keep the source term,
flag the string, ask a Tamil reader.

## Zero Latin characters

A Tamil string contains no A–Z or a–z, except: format specifiers; unit
symbols (Hz, kHz, dB, ms), kept as-is, never ஹெர்ட்ஸ் or டெசிபெல்;
Do-Not-Translate names (USB, AirPlay, Mac), or pass them in with %@; a term
flagged because no source has a word. Any other English word, in Latin or
Tamil letters, is a hard failure.

## Terms

- Use the base glossary term unless the source uses the compound: "device"
  is சாதனம்; ஒலிச்சாதனம் only for "audio device".
- Hardware and system terms always from the glossary: ஒலிவாங்கி
  (microphone), ஒலிப்பான் (speaker), இணைப்பு (connection), இயக்கு நிரல்
  (driver), சாதனம் (device).
- Prefer a classical compound over a long phrase where one exists: செயலி
  for "app".

## Grammar and script

- Unicode Tamil block (U+0B80–U+0BFF) only. No Grantha, Devanagari or
  Cyrillic. Apply புணர்ச்சி sandhi at morpheme boundaries.
- Plural suffix -கள். Rational and irrational nouns take different verb
  agreement:

| Count | Rational (people) | Irrational (devices) |
|---|---|---|
| 1 | 1 பயனர் இணைந்தார் | 1 சாதனம் இணைக்கப்பட்டது |
| many | 5 பயனர்கள் இணைந்தனர் | 5 சாதனங்கள் இணைக்கப்பட்டன |

- SOV order: move specifiers with the words they belong to; use positional
  specifiers (%1$@) when order changes.
- A label colon: drop it when the label stands alone (ஒலியளவு), keep it
  before a value (ஒலியளவு: 50%).
- Length budget +60%: Tamil glyphs are wider and taller.
- Accessibility text in natural speech: "50 percent" is "50 விழுக்காடு".
