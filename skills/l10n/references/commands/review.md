# review

Judge existing translations. Report; change nothing unless asked.

## Steps

1. **Run `audit`** first and take its findings.
2. **Read every string** against the source and the rules in SKILL.md:
   - Tamil: transliteration (any word that sounds English read aloud),
     Latin letters, Grantha or other scripts, sandhi, rational and
     irrational plural agreement, every word traceable to a source;
   - German: compounds, gender, formal *Sie*, de_CH without ß;
   - Spanish: *usted* in es_ES system UI, regional vocabulary in es_419;
   - English: the variant's spelling and vocabulary;
   - all: register for the surface, capitalisation, punctuation, length
     that will truncate in the UI.
3. **Quote the string** and give the fix for each finding.

## Output

```
<locale>: <n> strings, <n> findings
P0 (wrong meaning, broken specifier, wrong script)
  - key: "<current>" → "<fix>" — <rule>
P1 (transliteration, wrong register, wrong plural form)
P2 (glossary mismatch, capitalisation, punctuation)
P3 (preference)
```
