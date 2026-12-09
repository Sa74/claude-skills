# Tamil (ta, ta_IN, ta_LK)

Classical Tamil (செந்தமிழ்) only: the proper and literary word wins over
the popular one, and a poetic one is welcome. Nothing borrowed: no
Sanskrit-derived, Persian, Arabic or English words, even when people use
them more. ta_LK shares ta_IN; flag Sri Lankan idiom
where it differs. Address the user as நீங்கள் (never நீ): „உங்கள்
அமைப்புகளைச் சரிபார்க்கவும்". Tamil has no case.

## The transliteration trap

The most common failure is writing an English word in Tamil script instead
of using the Tamil word. It reads as gibberish to a Tamil reader. Unsure of
a term: look it up in the Tamil tables of `references/glossary.md` (read
them before writing any Tamil), then in the sources below. Never write
the English word phonetically; that is `transliterate`, a separate command
used only when the user asks for it.

**Self-check:** read every Tamil string back. If you hear an English word,
you transliterated. Replace it.

## Sources

Every Tamil word comes from a published source:

- **TVA**: Tamil Virtual Academy technical glossary (tamilvu.org), subject in
  brackets. For software, read the Information Technology column first;
  other subjects give other senses ("kernel" in Agriculture is a grain).
- **Lexicon**: University of Madras Tamil Lexicon.
- **Wiktionary**: ta.wiktionary.org.
- **Usage**: Tamil literature, newspapers and television, for a word the
  dictionaries list in another sense. Name where. Usage proves a word
  exists, not that it is right.
- **Composed**: a phrase of real words, e.g. ஒலிச்சாதனம் = ஒலி (audio) +
  சாதனம் (device), or இந்த வாரம் for "this week".

## Finding the word

Every English word that is not a name or brand has a real Tamil word or
phrase. Find it; never stop at "no source":

1. Look in the glossary, then TVA, the Lexicon, Wiktionary, then usage.
2. Only native Tamil words. Never a Sanskrit-derived, Persian or Arabic
   loanword, even a common one: புகழ்பெற்ற, never பிரபல, for "popular";
   அண்மைய, never சமீபத்திய, for "latest"; ஆள், never நபர்,
   for "person". The glossary and the Lexicon mark loanwords.
3. Choose the best word: the proper, literary one, even if a plainer word
   is more popular. Only when it does not fit its room (SKILL.md "Fit the
   app"), use a shorter native word with the same meaning.
4. **Weigh the candidates against the app, not against English.** For a
   term with no dictionary entry, find two or three native candidates and
   judge each one on:
   - **what the feature does here:** read the code or the API it calls.
     "Trending" in a movie app is a ranked list for today or this week,
     so முன்னணி ("front rank") names it, even though "leading" and
     "trending" differ in English;
   - **its meaning in Tamil,** never the English gloss of it;
   - **what a general reader hears first** (below), and whether the
     screen around it settles the doubt (a Today / This Week switch above
     a header gives the "now");
   - **register:** the proper, literary word wins;
   - **room:** whether it fits.
5. Write the strongest into the file. In your reply, show the comparison
   for each such term: a small table of the candidates and the five points
   above, and which one you wrote. The user decides; add their choice to
   the project glossary so the next run doesn't decide again.

Never:
- an English word inside a Tamil string, in Latin or Tamil letters (names
  and brands excepted);
- a new compound nobody uses; a word whose Tamil meaning differs from what
  the feature does in this app.

## What a reader hears first

Before using a sourced word, check its strongest everyday meaning. A word
that first reads as something else is wrong for the UI even with a source:
ஒலிபெருக்கி for speaker sounds like a multiplier (பெருக்கி), கரு for kernel
reads as embryo. Take the next candidate, or ask.

## Zero Latin characters

A Tamil string contains no A–Z or a–z, except: format specifiers; unit
symbols (Hz, kHz, dB, ms), kept as-is, never ஹெர்ட்ஸ் or டெசிபெல்;
names and brands (USB, AirPlay, Netflix, Apple), or pass them in with %@. Any other English word, in Latin or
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
- Length budget +60%: Tamil glyphs are wider and taller. In fixed room, see
  it on screen (SKILL.md "Fit the app"). Write the full proper form
  first (தொலைக்காட்சித் தொடர்கள் for "TV shows"); shorten to a native
  short form (தொடர்கள், next to a films section) only when it does not
  fit.
- Accessibility text in natural speech: "50 percent" is "50 விழுக்காடு".
