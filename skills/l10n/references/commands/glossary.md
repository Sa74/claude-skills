# glossary

`add <term>`: add a term to the project glossary.
`check <file|term>`: check translations against the glossary.

## add

1. **Read how the app uses the term** (SKILL.md "Fit the app"): the
   subject sense it carries and where it renders. "Waveform" in an audio
   editor's toolbar needs a different word, and less room, than in a help
   text.
2. **Find a source** for each target language (references/languages/ta.md "Sources": for
   Tamil, the Tamil Virtual Academy glossary, the Tamil Lexicon or Tamil
   Wiktionary, then usage in Tamil media and apps). Check what a general
   reader hears first (ta.md). Every term that is not a name has a word:
   when only usage supports it, write the row with that source and show the
   alternatives.
3. **Write the row** to the project glossary in `.skill-context/l10n.md`:
   term, locale, translation, source, and the surface it was chosen for.
   Never edit references/glossary.md
   from a project.

## check

1. **List glossary terms** (references/glossary.md plus the project file) that appear in
   the source strings.
2. **For each translated string** containing one, check the translation uses
   the glossary word.

## Output

For `add`: the row added, with its source and alternatives. For `check`: a table of key,
term, expected, found.
