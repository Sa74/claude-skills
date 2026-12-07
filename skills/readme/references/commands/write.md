# write

Write a new README, or rebuild an existing one. With a section name, rebuild
only that section. The rules in SKILL.md apply throughout.

## Steps

1. **Facts.** Read `.skill-context/readme.md` if it exists; otherwise do
   `init` steps 1–4 inline, without writing the file. One pass over the
   repo: manifest, entry points, tests, licence, changelog, existing README
   and assets.
2. **Get the evidence** for "does it work?", in this order of preference:
   - run the project and capture it (app screenshot or short recording,
     terminal output, rendered page), saved under `assets/` or `docs/`;
   - real output already in the repo (test fixtures, example output, CI
     logs);
   - a minimal code example whose output you ran.
   If none is possible, put a marked placeholder (`<!-- needs: screenshot
   of the home screen -->` plus an image path) and list it under "Needs you".
3. **Write it** in this order, skipping what does not apply:

   ```
   # Name
   One sentence: what it is and who it is for.
   [one quiet row of real status badges, optional]
   The evidence (screenshot / output / example).
   ## Run it (or Install) — the shortest correct path
   ## What it does — concrete capabilities, each one line
   ## How it works — only if a reader needs it; one diagram at most
   ## Limits / known issues — what does not work yet, from the code
   ## Development — build, test, project layout
   ## License
   ```

   Long reference material (full config, every flag, architecture detail)
   goes in `<details>` with a summary that says what is inside.
4. **Check:** run `python3 scripts/audit.py README.md` (path relative to the
   skill) and fix every error. Walk the facts list once: every number in the
   README has a source, and appears once.
5. **Report** per "Output" in SKILL.md.

## Choosing the evidence

| Project | Show |
|---|---|
| App (iOS, macOS, web) | Screenshot of the main screen running; a second only if it shows something the first can't |
| CLI | One real command and its real output, in a code block |
| Library / SDK | Smallest useful example and what it returns |
| Service / API | One request and its response |
| ML / data | One real result with the number and how it was measured |

A diagram earns a place only when the structure is the point (a pipeline,
a plugin system) and a sentence would not do. Draw it from the code
(Mermaid or `svg`), with the real names.

## Existing READMEs

Keep every fact, code block and link. Remove what the rules ban
(generated banners, navigation badges, emoji headings, invented numbers),
and say in the report what was removed and why. Do not rewrite sections that
already pass.
