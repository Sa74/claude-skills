# transliterate

Write English UI text in Tamil script, the way it is spoken ("Settings" →
செட்டிங்ஸ்). Run it only when the user asks for transliteration by name:
it is the opposite of `translate`, which never transliterates.

## Steps

1. **Confirm scope once:** which file and keys, and whether names and
   brands (Netflix, Apple) stay in Latin letters (the default) or are
   written in Tamil script too.
2. **Write each word as a Tamil speaker says it,** not letter by letter:
   "Trending" → டிரெண்டிங், "Wi-Fi" → வைஃபை. Keep format specifiers and
   unit symbols (Hz, dB) as they are. Apply Tamil plural and case endings
   where the sentence needs them (மூவீஸ், not மூவிஸ்கள்).
3. **Mark the file:** add `errata-disable-file l10n-latin-in-tamil` only if
   names stay in Latin; the comment on each key says `transliterated`.
4. **Run `audit`** and fix every error. Look at fixed-room labels on screen
   as in SKILL.md "Fit the app".

## Output

The file, then a table: key, source, transliteration. End with one line
saying this is transliteration, not translation, and that `translate` gives
the Tamil.
