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
  Commands: init, translate, review, variants, glossary, audit, transliterate.
user-invocable: true
argument-hint: "[init | translate | review | variants | glossary | audit | transliterate] [file] [locale]"
metadata:
  family: errata
  version: "2.2.0"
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
| `transliterate <file>` | Build | Only when asked: write the English words in Tamil script, as spoken Tanglish. Never part of `translate` | [transliterate.md](references/commands/transliterate.md) |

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

Every command applies this, not only `translate`. A correct translation can
still be wrong for the app. Know four things about each string first.

1. **The subject.** One pass over the project: what it is for and its own
   vocabulary (a movie app says trailer, series, cast). Use the word a native
   speaker uses for that subject, the same way in every string.
2. **Where it renders.** Find each use in code (`Text`, `Label`,
   `.navigationTitle`, `searchable(prompt:)`, `Button`, UIKit `title`) and
   note the surface and its room. **Fixed room:** a tab item, a segment, a
   toolbar item, a `.frame(width:)`, `lineLimit(1)`, a button beside other
   controls. **Free:** text that has the row's full width or wraps by design.
   Note styling that changes it (`.textCase(.uppercase)`,
   `minimumScaleFactor`). `scripts/audit.py <project>` lists every key it
   finds in fixed room.
3. **The best word first; shorten only to fit.** Write the best word for
   the meaning, in the language's own register (for Tamil, the proper and
   literary word, even when another is more common). Only when it does not
   fit its room, use a shorter form that the reader understands the same
   way in context: in a movie app, Tamil தொடர்கள், Spanish SERIES and
   German SERIEN already mean TV series. The shorter form follows the same
   rules as the first choice (for Tamil, proper Tamil, nothing borrowed).
   Never drop a word if the reader would then understand something
   different, never abbreviate with a full stop, never shorten by
   transliterating. If nothing fits, say so with the room it has and ask:
   a shorter source, or a layout change.
4. **See it.** A fixed-room label is checked only when you have seen it on
   screen in every target locale: launch with `-AppleLanguages "(ta)"`,
   scroll, switch tabs, open the screen it lives on. Character counts are a
   pre-filter, not a check. A label you could not reach is "not checked",
   never "probably fits": list each one with the reason, and if the app
   can't run at all, stop and say so before delivering.

Report text that stays in another language on the same screen (API data
requested with `language=en-US`, raw dates, unformatted numbers); fix it
only if asked.

**Language lists** (a language picker, settings, store text, docs): English
first, Tamil (தமிழ்) second, then the rest: "English, தமிழ், Deutsch,
Español". Each language is named in its own language.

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
- **Never translate, never transliterate:** names and brands (Netflix,
  Apple, AirPlay, HomePod, Mac, The Movie Database), framework and API
  names (CoreAudio, AVAudioEngine), file extensions. They stay in Latin
  letters, exactly as the brand writes them. Unit symbols (Hz, kHz,
  dB, ms) stay as-is in every locale.
- **Every word that is not a name has a translation.** Find it: glossary →
  Apple's existing translation → the language's standard (RAE, Duden; the
  Tamil sources) → how native media and apps say it. Never leave an English
  word inside a translated string, never invent a word
  (`references/languages/ta.md`, "Finding the word").
- If `.skill-context/l10n.md` adds project terms, they add to the glossary;
  they never override these rules.

## Before you deliver

Run `scripts/audit.py` on every file you changed and fix each error. It
checks specifiers, plural categories, key parity, Latin letters and
transliterated units in Tamil, ß in de_CH, length budgets, and which keys
render in fixed room (run it on the project folder so it can read the
Swift code). Then check by reading what a script can't: Tamil words that
sound English, tú forms in Spanish, split German compounds, the register of
each surface. Then look: every fixed-room label seen on screen in every
locale ("Fit the app").

## Working economically

- Make independent calls together in one turn: reference files and inputs
  in one read, all outputs in one write.
- Read the app once. Build and capture once per locale, again only after a
  fix.
