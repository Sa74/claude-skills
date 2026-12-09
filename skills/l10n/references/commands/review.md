# review

Judge existing translations. Report; change nothing unless asked.

## Steps

1. **Read and run in one step:** the language file for each locale (SKILL.md
   "Read only what the job needs"), the string files, and `audit`.
2. **Read every string** against the source, SKILL.md and the language file for its locale:
   - Tamil: transliteration (any word that sounds English read aloud),
     Latin letters, Grantha or other scripts, sandhi, rational and
     irrational plural agreement, every word traceable to a source;
   - German: compounds, gender, formal *Sie*, de_CH without ß;
   - Spanish: *usted* in es_ES system UI, regional vocabulary in es_419;
   - English: the variant's spelling and vocabulary;
   - all: the app's subject vocabulary, register for the surface,
     capitalisation, punctuation, and fit: find where the string renders
     and its room (SKILL.md "Fit the app"). If the app can run, look at
     every fixed-room string in that locale; one you could not reach is
     reported as "not checked", never as fine;
   - Tamil: an English word left in a Tamil string (names and brands
     excepted), a coined word, or a real word that means something else is
     P0; a borrowed word (Sanskrit-derived, Persian, Arabic) is P1; a
     plainer word where a proper one fits is P2.
3. **Quote the string** and give the fix for each finding.

## Output

```
<locale>: <n> strings, <n> findings
P0 (wrong meaning, broken specifier, wrong script)
  - key: "<current>" → "<fix>" — <rule>
P1 (transliteration, wrong register, wrong plural form, truncates or wraps on screen)
P2 (glossary mismatch, capitalisation, punctuation)
P3 (preference)
```
