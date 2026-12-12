# write

Write a new README, or rebuild an existing one. With a section name, rebuild
only that section. The rules in SKILL.md apply throughout.

## Steps

1. **Facts.** Read `.skill-context/readme.md` if it exists; otherwise do
   `init` steps 1–4 inline, without writing the file. One pass over the
   repo: manifest, entry points, tests, licence, changelog, existing README
   and assets.
2. **Plan the first screen before capturing anything.** A visitor decides in
   ten seconds, from what fits on one screen. Write down, for this project:
   who lands here (users or developers), the one sentence that tells them
   what it is, and the two to four moments that show it best (an app's key
   screens, a CLI's most useful command, a library's smallest real use).
   Every capture you take serves that plan.
3. **Capture well.** Evidence is judged as a picture:
   - **Apps:** run it on one device size. Clean the frame first (iOS
     simulator: `xcrun simctl status_bar <device> override --time 9:41
     --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3`;
     the keyboard hidden unless typing is the point; real content loaded,
     no spinners or empty rows). Take one capture per moment in the plan,
     full screen, uncropped. Light mode, plus dark if the app supports it.
   - **CLIs:** the real command and its real output, trimmed to the part
     that matters; a terminal-styled SVG of that output if colour matters.
   - **Libraries / services:** the smallest real example next to what it
     returned, both run by you.
   - Save captures under `docs/images/` with names that say what they show.
   - **Motion** for anything that moves (apps, CLIs, live UIs): record the
     main flow once (iOS: `xcrun simctl io <device> recordVideo`; macOS:
     screen recording; CLI: a terminal recorder), cut idle stretches, hold
     the last frame, and export an animated WebP or GIF under ~3 MB. It
     plays inline on GitHub without a click. Typing on screen is fine when
     typing is the point.
4. **Compose the hero.** For apps, combine the planned captures into one
   image: same scale, rounded corners, even spacing, a quiet neutral
   background, nothing drawn that the app doesn't show. Build it with a
   script (Pillow, ImageMagick, or an HTML page rendered by a headless
   browser) and keep the script out of the README. One composed image of
   real screens reads as a product; a row of raw captures reads as a bug
   report. When you have a recording, put it in the composition (the
   moving screen in the middle, stills beside it).
   For a developer audience, also make an **annotated screen**: one real
   capture with callouts naming the type, module or file behind each part,
   with real values from the code (a delay, an endpoint, a size). Keep each
   label level with the part it names so lines run straight and never
   cross the artwork.
5. **Write it** in this order, skipping what does not apply:

   ```
   <div align="center">
     [app icon or logo, only if the repo has one]
     # Name
     One sentence: what it is and who it is for.
     [one line on what the project is (product, library, sample, demo,
      learning project) and whether and where people can install it]
     [one flat row of fact badges from the manifest: platform + minimum
      version, language, UI framework, data source, license]
     [the hero image]
   </div>
   ## Features: every user-facing feature in the code, as blockquote
      cards in a two-column HTML table, or one column when cards hold
      code or images (see SKILL.md, "Features are cards"), related
      features grouped in one cell, a capture beside the
      card where the hero doesn't already show it. A feature that didn't
      work in your run stays, marked "not working today"
   ## Run it (or Install): the shortest correct path, plus what happens
      when a required key or setting is missing
   ## How it's built: visible, not collapsed, when developers are the main
      audience (samples, libraries, learning projects): the architecture
      map (types grouped by layer, labelled arrows, protocols and their
      test doubles), the annotated screen, and what is worth reading in
      the code.
   ## Tests: one visible line with the result of your run (passed/failed
      counts, or "does not compile"), then what they cover, the command
      and the error output folded in <details> Collapse it in <details> only
      when users are the audience.
   ## Limits: what a user or a developer cloning it will hit, from the
      code and your run (missing screens, broken features, a test target
      that doesn't build), as a short table of item and effect; causes and
      code references folded in <details>
   ## Licence: one or two sentences, what a reader may do and must keep,
      any upstream work and its licence, then "Created by <name>" linked
      (SKILL.md, "Licence and credit close the page")
   ```

   Prose stays short: no paragraph over three lines, no bullet over two.
6. **Look at it (required).** Render the README the way GitHub will (a
   Markdown renderer, or a headless browser at about 880 px and at phone
   width), screenshot it, and view the screenshot. Check it against
   "Glance first, read on demand" in SKILL.md: proof on the first screen,
   every section led by a visual, long text folded, labels readable. Ask:
   would a stranger stop on this first screen? Is any image misaligned,
   cut off, blurry, unreadable on a phone, or showing debug UI? Does
   anything read like a wiki page or a list of folded headings? Fix and
   render again until the answer is right; what you saw is fixed, not
   reported.
7. **Check:** run `python3 scripts/audit.py README.md` (path relative to the
   skill) and fix every error. Walk the facts list once: every number in the
   README has a source, and appears once.
8. **Report** per "Output" in SKILL.md, including problems from your run
   only and any security weakness, which stay out of the README.

## Choosing the evidence

| Project | First screen shows |
|---|---|
| App (iOS, macOS, web) | A composed hero of two to four real key screens; each feature later gets its own capture |
| CLI | One real command and its real output |
| Library / SDK | Smallest useful example and what it returns |
| Service / API | One request and its response |
| ML / data | One real result with the number and how it was measured |
| Collection, or proof that lives in data (benchmarks, results files) | A chart or sheet drawn with the `svg` command from the repo's own results |

A diagram earns a place when the structure or data flow is the point (two
or more data sources, a pipeline, a plugin system) and a sentence would not
do. Draw it from the code (Mermaid or `svg`), with the real names.

## Existing READMEs

Keep every fact, code block and link. Remove what the rules ban
(generated banners, navigation badges, emoji headings, invented numbers),
and say in the report what was removed and why. Do not rewrite sections that
already pass, judged on today's render (SKILL.md, "Existing content"): a
section that is a wall, a stack of folds or a numbers table with no chart
does not pass. Moving text into `<details>` alone is not a rebuild: each
failing section gets its point drawn, captured or charted, and a failing
existing image gets a new file, the hero included, without asking.
