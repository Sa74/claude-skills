---
name: l10n
description: >
  Localises app UI for macOS and iOS (and their siblings) into Tamil (ta_IN), English (en_US, en_GB, en_AU),
  Spanish (es_ES, es_419) and German (de_DE, de_AT, de_CH), so each string reads as if a native speaker
  wrote the app in that language and fits the screen it appears on. Reads the app first (what it is about,
  where each string renders, how much room it has), then translates to strict rules: pure Tamil with no
  transliteration and sourced words, German compounds and Sie, Spanish usted and regional forms, correct
  plurals and format specifiers. Checks the result on screen when the app can run. USE THIS SKILL whenever the
  task involves translating or reviewing UI strings, .strings/.stringsdict/.xcstrings/.xliff files, alerts,
  onboarding or permission text in another language, String Catalog setup, text that truncates or wraps after
  translation, or English US/UK/AU variants. Also trigger on localisation, i18n, l10n, or "translate my app".
  Commands: init, translate, review, variants, glossary, audit.
user-invocable: true
argument-hint: "[init | translate | review | variants | glossary | audit] [file] [locale]"
metadata:
  family: errata
  version: "2.1.0"
---

# Localization Professional

## Commands

| Command | Group | What it does | Reference |
|---|---|---|---|
| `init` | Plan | Find the string files, confirm locales, fallbacks, project glossary and do-not-translate additions; save them | [init.md](references/commands/init.md) |
| `translate <file> <locale>` | Build | Translate `.strings`, `.xcstrings`, `.stringsdict` or `.xliff` into one or more locales | [translate.md](references/commands/translate.md) |
| `review <file> [locale]` | Evaluate | Judge existing translations: register, gender, plurals, transliteration, glossary. Ranked findings | [review.md](references/commands/review.md) |
| `variants <file>` | Build | US, UK and Australian English from one source | [variants.md](references/commands/variants.md) |
| `glossary <add\|check> [term or file]` | Refine | Add a term with its source, or check a file against the glossary | [glossary.md](references/commands/glossary.md) |
| `audit [path]` | Evaluate | Mechanical checks: format specifiers, Latin letters in Tamil, ß in Swiss German, plural forms, missing keys | [audit.md](references/commands/audit.md) |

Usual order: `init`, `translate`, `audit`, `review`.

### Setup

If `.skill-context/l10n.md` exists at the project root, read it before any
command: locales in use, fallback chain, project glossary additions, extra
do-not-translate terms, the string file paths. Project terms there add to
the glossary below; they never replace a rule in this file.

### Routing

1. **The command alone, with no request anywhere in the conversation:** look
   at the project. No context file → `init`. A source locale with keys
   missing in others → `translate`. String files changed in git → `audit`.
   Recommend the two that fit best, each with a one-line reason and the
   exact thing to type, then show the table above. Run nothing until they
   pick.
2. **First word is a command:** read its reference file before doing
   anything else. It is not optional: the file holds the steps and the output
   format the user expects. Everything after the command is the target.
3. **A request without a command** (including when this skill loaded on its
   own): "translate", "localise into" → `translate`. "Is this right?",
   "check my German" → `review`. "British spelling" → `variants`. "What's the
   Tamil for" → `glossary check`. "Did I break any specifiers" → `audit`. If
   two fit equally, ask once.

The rest of this file applies to every command.

Write the string a native speaker would have written had they built the app
in that language, not a word-for-word copy.

## Read only what the job needs

SKILL.md is already loaded; don't read it again. The paths below are exact,
so don't list the skill directory. Read everything in one call from the skill
directory, together with the string files:

```sh
cat references/commands/<command>.md references/languages/<lang>.md …
```

One language file per target (ta, es, de, en). For Tamil add the Tamil
tables only: `sed -n '/^## Tamil core/,/^## Full/p' references/glossary.md`.
Read nothing else.

## Fit the app

A correct translation can still be wrong for the app. Know three things
about each string first.

1. **The subject.** One pass over the project: what it is for and its own
   vocabulary (a movie app says trailer, series, cast). Use the word a native
   speaker uses for that subject, the same way in every string.
2. **Where it renders.** Find each use in code (`Text`, `Label`,
   `.navigationTitle`, `searchable(prompt:)`, `Button`, UIKit `title`) and
   note the surface, the room (fixed row, header beside a control, tab slot,
   `lineLimit(1)`, or free text) and styling that changes it
   (`.textCase(.uppercase)`, `minimumScaleFactor`).
3. **The length budget.** A short label in fixed space may be the source's
   visible length plus 30% (German, Spanish) or 60% (Tamil). Over budget,
   use the shorter native phrase a local app would use. Never abbreviate
   with a full stop, drop meaning, or shorten by transliterating. Free text
   has no budget.

Report text that stays in another language on the same screen (API data
requested with `language=en-US`, raw dates, unformatted numbers); fix it
only if asked. If the app can run, launch it once per locale
(`-AppleLanguages "(ta)"`), look at every changed string for truncation,
wrapping, clipping or overlap, fix, and capture once more. If it can't run,
say so and list the strings most at risk.

## Locales

ta_IN, ta_LK · en_US, en_GB, en_AU · es_ES, es_419 · de_DE, de_AT, de_CH.
Fallbacks: ta_LK → ta_IN, de_AT and de_CH → de_DE, es_419 → es_ES, en_AU →
en_GB, all → en_US.

These codes name the rules to apply, not the keys to write. In a catalog or
file, use exactly the code the user asked for or the project already uses:
"es (Spain)" is written `es` with the es_ES rules. Never rename or add a
locale the user did not name.

## Rules for every language

- **Specifiers:** never translate, drop or duplicate %@, %d, %lld, %1$@. Use
  positional specifiers when the word order changes.
- **Plurals:** a plural variation (String Catalog) or `.stringsdict`, never
  string concatenation. Categories: es one, many, other; en, de, ta one,
  other.
- **Formal address in system UI:** German Sie, Spanish usted, Tamil
  நீங்கள்.
- **Register by surface:** menu item neutral and short; alert title direct;
  alert body calm; section header or tab the shortest noun phrase; search
  prompt a neutral instruction; onboarding warm. Developer logs are not
  translated.
- **Accessibility** labels, hints and values in natural speech, not label
  shorthand.
- **Ellipsis** is `…` (U+2026).
- **Never translate:** framework and API names (CoreAudio, AVAudioEngine),
  file extensions, brands (AirPlay, HomePod, Mac). Unit symbols (Hz, kHz,
  dB, ms) stay as-is in every locale.
- **A term with no translation:** glossary → Apple's existing translation →
  the language's standard (RAE, Duden; the Tamil sources) → for Spanish and
  German a calque; for Tamil never a new word: keep the source term and flag
  it.
- If `.skill-context/l10n.md` adds project terms, they add to the glossary;
  they never override these rules.

## Before you deliver

Run `scripts/audit.py` on every file you changed and fix each error. It
checks specifiers, plural categories, key parity, Latin letters and
transliterated units in Tamil, ß in de_CH and length budgets. Then check by
reading what a script can't: Tamil words that sound English, tú forms in
Spanish, split German compounds, the register of each surface, and that
every label fits.

## Working economically

- Make independent calls together in one turn: reference files and inputs
  in one read, all outputs in one write.
- Read the app once. Build and capture once per locale, again only after a
  fix.
