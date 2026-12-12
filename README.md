<h1 align="center">
  <img src="assets/brand/errata-lockup-plate.svg" height="96" alt="Errata" />
</h1>

Five skills for coding agents, each one written after something broke.

Skills for AI coding agents that read the [Agent Skills](https://agentskills.io) format: Claude Code, Cursor, Codex and others. Each skill is a folder with a `SKILL.md` and, where needed, reference files the agent loads on demand.

<p align="center">
  <img src="https://img.shields.io/badge/skills-5-0c0a09" alt="5 skills" />
  <img src="https://img.shields.io/badge/format-Agent%20Skills-6366f1" alt="Agent Skills format" />
  <a href="https://www.skills.sh/sa74/errata"><img src="https://img.shields.io/badge/listed_on-skills.sh-10b981" alt="Listed on skills.sh" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-Apache_2.0-a8a29e" alt="Apache 2.0 licence" /></a>
</p>

<p align="center">
  <img src="assets/errata-light.svg" width="760" alt="Errata sheet. For each skill, what the same model wrote without it and with it. l10n: Asegúrate (informal) becomes Asegúrese (usted), translate 6 to 10 of 10. apple: ObservableObject and Combine left in the view model becomes @Observable with the search debounce as a cancellable Task, modernize 3 to 5 of 5. readme: a verdict with no score or ranking becomes Score 15 of 28 with findings ranked P0 to P3, critique 6 to 8 of 9. break: one concept and a headcount not in the facts becomes three concepts, one recommended, every number from the facts, pitch 5 to 8 of 8. release: the skill's own first run filed a breaking change under Improved and suggested 1.4.0; fixed in the skill to a Changed group and 2.0.0." />
</p>

## Install

All skills:

```bash
npx skills add Sa74/errata
```

One skill:

```bash
npx skills add Sa74/errata --skill readme
```

Add `-g` to install for every project instead of the current one.

<details>
<summary><b>Renamed in December 2026</b> — <i>seven skills became five; old installs keep working but stop updating</i></summary>

In December 2026 the seven skills became five, with short names: `principal-apple-engineer` is now `apple`, with `macos-staff-engineer` inside it as its indie-macOS rules; `localization-professional` is now `l10n`; `release-orchestrator` is now `release`, with `github-ga4-release-dashboard` as its `dashboard` command; `readme-writer` is now `readme`; `break-the-template` is now `break`. An install under an old name keeps working but no longer updates; install the new name and delete the old folder. Existing config files (`.release-orchestrator.json`, the dashboard's config) are read as before.

</details>

<details>
<summary><b>Requirements and where settings live</b> — <i>one skill needs two CLI tools; nothing about your project is built in</i></summary>

<br/>

`release` needs `gh`, `jq` and Python 3. Every skill that needs to know your project asks a few questions once and saves the answers to one file: `.skill-context/<skill>.md` for `apple`, `l10n` and `readme`, `.release-orchestrator.json` for `release`. Nothing about your project is built into a skill.

The other four need nothing beyond the agent itself.

</details>

## The skills

None of them were planned. Each exists because an agent got the same thing wrong often enough that I wrote the fix down. Each was then benchmarked the same way: the same tasks run with the skill loaded and without it, every check graded yes or no, and every miss traced back to a line in the skill text. The numbers, and the misses, are below.

Each card quotes one run of the same task without the skill (red) and with it (green).

> **🍎 [`apple`](skills/apple)**
>
> Principal-level engineering across macOS, iOS, iPadOS, tvOS, watchOS and visionOS: architecture, Swift, per-platform guidance, design systems, testing and distribution. 12 reference files, plus working rules for an indie macOS app: system-extension and kernel-level guidance, DMG and App Store distribution.
>
> ```diff
> - public func loadMinutes() -> Double? {
> + /// Returns the saved duration in seconds,
> + /// or `nil` if unset or not positive.
> + public func loadLastDuration() -> TimeInterval? {
> ```
>
> [10 commands](#apple-commands): `init` · `shape` · `structure` · `build` · `test` · `modernize` · `review` · `audit` · `harden` · `ship`

> **📝 [`readme`](skills/readme)**
>
> Writing, reviewing and checking READMEs that show the project working: a screenshot, real output or a measured number taken from the project, never a banner or a badge row.
>
> ```diff
> - A sentence is duplicated. "Pagewatch checks
> -   10,000 pages per minute on a laptop."
> + → No benchmark, script or source in the repo,
> +   so this is an unsourced number.
> ```
>
> [8 commands](#readme-commands): `init` · `write` · `svg` · `critique` · `audit` · `distill` · `bolder` · `polish`

> **🎨 [`break`](skills/break)**
>
> Turns any piece of content into something people experience, not read. It finds the one idea only that subject has and builds the whole piece around it.
>
> <img src="assets/break-movie.png" width="100%" alt="The same app website, for Ringside. Left, without the skill: a dark hero reading Get a seat ringside for what's trending, beside a phone mockup with blank posters. Right, with it: a real poster of The Last of Us at page size with its 8.8 score ring, RINGSIDE in gold, the line The best seat for what's trending, and a row of real posters." />
>
> **Give it** the material (a repo, a facts file, a draft) and who it is for.
> **Type** `/break build a one-page site for the app in ./ — facts only from the repo`.
> **Expect** the template it is avoiding, 2–3 ideas, one recommended; you pick, it builds. With nobody to ask, it chooses by rule and names the runners-up.
>
> [6 commands](#break-commands): `diagnose` · `pitch` · `build` · `escalate` · `style` · `check`

> **🌐 [`l10n`](skills/l10n)**
>
> Localising macOS and iOS app UI across Tamil, English (US, UK, AU), Spanish (Spain, Latin America) and German (DE, AT, CH), with a strict no-transliteration rule for Tamil. Reads the app first, so each string uses its vocabulary and fits the screen it appears on.
>
> ```diff
> - "value": "மாதிரி அதிர்வெண்: %@ ஹெர்ட்ஸ்"
> + "value": "பதம் எடுப்பு வீதம்: %@ Hz"
> ```
>
> [7 commands](#l10n-commands): `init` · `translate` · `review` · `variants` · `glossary` · `audit` · `transliterate`

> **🚀 [`release`](skills/release)**
>
> Shipping an app release end to end: release notes, version bump, readiness checks, your release command, the CI build, publishing and the update-feed check. Asks about your setup on first use.
>
> Green is the line its last fix added. On these tasks the run without the skill scores the same.
>
> ```diff
>   Since v1.3.0: 1 breaking · 2 features · 2 fixes
> + Not counted: refactor: extract TimerEngine from
> +   AppDelegate (internal); docs: update CONTRIBUTING;
> +   chore: bump swift-format to 601.0.0
> ```
>
> [7 commands](#release-commands): `setup` · `preflight` · `notes` · `bump` · `ship` · `verify` · `dashboard`

> **📈 [`release dashboard`](skills/release/references/commands/dashboard.md)**
>
> A local HTML dashboard of release downloads from GitHub Releases, with optional active users by version from Google Analytics 4 (which covers Firebase Analytics). No other release hosts or analytics tools. Part of `release`; asks about its own setup on first use.

<details>
<summary><b>When does each one load?</b> — <i>the trigger phrases, in one table</i></summary>

<br/>

| Skill | Loads when you ask for |
|:---|:---|
| `apple` | Anything on an Apple platform: architecture, code, review, API choice, build config, testing, release, design system |
| `readme` | "Write a README", "improve my docs", "make this repo page better" |
| `break` | "Fun", "visually engaging", "out of the box", "too much text", "you're stuck in a template", "reimagine this" |
| `l10n` | UI strings, `.strings`, `.stringsdict`, `.xliff`, Tamil purity, German compounds, Spanish register, English variants |
| `release` | "Release this", "ship v0.x", "draft release notes", a readiness check on its own, "how is the release doing", download counts |

</details>

## Commands

Every skill still loads when you ask for something in plain words. Each one also takes commands, so you can ask for one exact move instead of describing it:

```text
/readme                     what can this do? (suggests the next step for this repo)
/readme audit README.md     one command, one target
/break pitch the Q3 recap
/l10n translate Localizable.xcstrings ta
```

On Codex, type `$readme` instead of `/readme`.

- **The skill name alone** lists the commands and recommends one or two from what is in front of it: a missing README, a draft, feedback on an earlier version. It runs nothing until you pick.
- **A command** loads only the playbook for that move, so the agent follows its steps and its report format.
- **A plain request** still runs the full flow, exactly as before: "write a README" runs `write`, "make this less boring" runs `build`.

<details>
<summary><b>Run the audits without an agent</b> — <i>three scripts, no dependencies, for CI or a pre-commit hook</i></summary>

<br/>

The `audit` commands of `apple`, `l10n` and `readme` are plain Python scripts (3.9 or later, standard library only, no network). The agent runs them first; you can run them yourself:

```bash
python3 skills/readme/scripts/audit.py README.md
python3 skills/l10n/scripts/audit.py App/ --keep "My App"
python3 skills/apple/scripts/audit.py --changed
```

`--github` prints annotations for a pull request, `--json` prints findings for other tools, `--list-rules` shows every rule. The exit status is 2 when an error-level rule fails. A finding that is right to keep gets an `errata-disable <rule-id>` comment on its line (the older `claude-skills-disable` still works). Every rule has a passing and a failing fixture under [`tests/`](tests), run on each pull request.

</details>

<details>
<summary><b>Every command, by skill</b> — <i>apple, readme, break, l10n, release</i></summary>

<br/>

<a name="apple-commands"></a>
**<code>/apple</code>** — <i>plan, build, review, ship</i>

| Command | What it does |
|:---|:---|
| `init` | Asks once about the project and saves platforms, architecture, distribution, tests and whether it is an indie macOS app to `.skill-context/apple.md` |
| `shape <decision>` | Options with a tradeoff table and a recommendation, then waits for your yes |
| `structure` | A Swift Package module layout with dependency rules, and the imports that break them |
| `build <feature>` | Production code that follows the rules and the saved project settings, built and tested |
| `test <target>` | Swift Testing tests for a type or feature, or XCTest tests migrated |
| `modernize <target>` | Deprecated APIs replaced with current ones, checked against the deployment target |
| `review [diff\|file]` | A code review against the rules, findings ranked P0 to P3 with file and line |
| `audit [path]` | Thirteen checks you can prove with a command: force unwraps, `try!` and `as!`, `fatalError` on a reachable path, deprecated APIs, GCD inside async code, App Transport Security turned off, undocumented public API |
| `harden <target>` | Error handling, concurrency safety, edge cases and accessibility |
| `ship` | Signing, notarization, and the App Store or DMG checklist |

Usual order: `init`, `shape`, `build`, `review`, `ship`.

<a name="readme-commands"></a>
**<code>/readme</code>** — <i>plan, build, review, refine</i>

| Command | What it does |
|:---|:---|
| `init` | Reads the repo once and writes a fact sheet to `.skill-context/readme.md`: every number with its source, brand assets not to touch, install methods, facts to confirm. Every other command reads it |
| `write [section]` | Writes a new README, or rebuilds an existing one or one section of it |
| `svg <what>` | Makes one SVG drawn from the project's real data or structure, checks it with `xmllint`, renders it and embeds it with alt text |
| `critique [file]` | A scored review out of 28: the ten-second test, evidence, truth, economy, decoration, lost content, broken files. Findings ranked P0 to P3 |
| `audit [file]` | Fifteen checks you can prove with a command: missing files, invalid SVG, a number shown twice, install steps in two places, dead anchors, missing alt text, decoration, folds stacked in a row, numbers with no chart, prose walls |
| `distill [section]` | Shorter and faster to scan, with every fact kept |
| `bolder [section]` | Replaces claims with evidence: a capture, a measurement, real output |
| `polish [file]` | The last pass before publishing: audit, fix the critique's P0 and P1, check every fact, look at the render |

Usual order: `init`, `write`, `polish`; `critique` when unsure.

<a name="break-commands"></a>
**<code>/break</code>** — <i>plan, build, check, escalate</i>

| Command | What it does |
|:---|:---|
| `diagnose [piece]` | Names the template the piece is about to become, lists what to delete, and writes down every fact. Builds nothing |
| `pitch [piece]` | Two or three concepts that differ in what the audience does, and one recommendation |
| `build [piece]` | The whole method: diagnose, pitch, pick, build, look at it, check it |
| `escalate [piece]` | For "it's still the same": says which rung the piece is on and jumps up one |
| `style <name> [piece]` | Builds in a named style (anime, flipbook, cartoon, notebook sketch, line) and tests 3–5 beats first |
| `check [piece]` | Fifteen tests on a finished piece, from "every fact present" to "reduced motion freezes everything", ranked P0 to P3 |

Usual order: `diagnose`, `pitch`, `build`, `check`, then `escalate` if the feedback is "same again".

<a name="l10n-commands"></a>
**<code>/l10n</code>** — <i>translate, review, check</i>

| Command | What it does |
|:---|:---|
| `init` | Finds the string files and saves locales, fallbacks, project glossary and do-not-translate terms to `.skill-context/l10n.md` |
| `translate <file> <locale>` | Translates `.strings`, `.xcstrings`, `.stringsdict` or `.xliff` into one or more locales, fitted to where each string renders, then audits the result |
| `review <file> [locale]` | Judges existing translations: register, gender, plurals, transliteration, glossary. Findings ranked P0 to P3 |
| `variants <file>` | US, UK and Australian English from one source, with every difference listed |
| `glossary <add\|check>` | Adds a term with its published source to the project glossary, or checks a file against it |
| `audit [path]` | Eleven checks you can prove with a command: format specifiers, Latin letters in Tamil, other scripts, ß in Swiss German, plural forms, key parity, length budgets, labels in fixed room (read from the Swift code) |
| `transliterate <file>` | Only when you ask for it: writes English UI words in Tamil script as they are spoken. `translate` never does this |

Usual order: `init`, `translate`, `review`.

<a name="release-commands"></a>
**<code>/release</code>** — <i>check, draft, ship, track</i>

| Command | What it does |
|:---|:---|
| `setup` | Detects what it can, asks the rest once, and writes `.release-orchestrator.json` |
| `preflight` | The readiness gate on its own: reports and stops |
| `notes` | Drafts the user-facing release notes and shows them; writes nothing |
| `bump` | Recommends the next version and says why; tags nothing |
| `ship [version]` | The whole release: notes, bump, gate, your release command, CI, publish, update feed, a brief of what shipped |
| `verify [tag]` | Checks a published release: assets, notes, update feed |
| `dashboard [setup]` | A local HTML dashboard of downloads per release and, optionally, active users per version from Google Analytics 4 |

Usual order: `setup` once, then `ship`; `dashboard` a few days later.

</details>

## Benchmarks

<p align="center">
  <img src="assets/benchmarks-checks-light.svg" width="760" alt="Checks passed in December 2026, without and with each skill: apple 25 and 27 of 27, l10n 31 and 35 of 35, readme 26 and 29 of 31, break 11 and 13 of 14, release 47 and 52 of 52" />
</p>

Read the gap, not the absolute score: the only difference inside each pair of bars is whether the skill was read first. `release` is from its harder December round ([`benchmarks/2026-12-release`](benchmarks/2026-12-release)), after the skill was rebuilt around scripts.

<p align="center">
  <img src="assets/benchmarks-commands-light.svg" width="760" alt="Checks passed per command without and with the skill. apple: init 7 and 7 of 7, structure 7 and 8 of 8, test 9 and 9, modernize 8 and 8, audit 10 and 10, harden 8 and 8, ship 9 and 9. l10n: init 7 and 8 of 8, glossary check 6 and 6, glossary add 4 and 5 of 5, audit 8 and 8. break: diagnose 5 and 6 of 6, pitch 6 and 8 of 8, escalate 3 and 8 of 8, style 4 and 6 of 8, check 8 and 8 of 8, build for the Ringside site 8 and 12 of 12, build for a support quarter 7 and 7 of 8, build for a bee study 4 and 7 of 8. readme: init 6 and 7 of 7, svg 6 and 7 of 7, distill 6 and 6 of 6, bolder 7 and 7, polish 7 and 7. release: ship 13 and 13 of 13, notes 9 and 10 of 10, verify 5 and 5, setup 6 and 8 of 8, ship with a known build failure and saved corrections 14 and 16 of 16." />
</p>

One task per command, run with the command and as the same request in plain words. Tokens and the full write-up are folded below.

<details>
<summary><b>What each benchmark actually tested</b> — <i>the first rounds, before December</i></summary>

<br/>

| Skill | Tasks | Checks | What the baseline got wrong on its own |
|:---|:---|:---:|:---|
| `apple` | A fitness app across iPhone, Watch and Vision Pro · a design system with Swift Testing tests · a Mac app with a Network Extension sold in and outside the App Store | 14 each | Reached for `ObservableObject`, XCTest and `DispatchQueue`; skipped `#if os()`, Reduce Motion and WatchConnectivity. Design-system task: 7 of 14 without, 14 of 14 with |
| `l10n` | Five UI strings into Tamil, two Germans and LATAM Spanish · a permission dialog into three Englishes, Castilian and Tamil · plural files for Tamil and German | 8 + 9 + 8 | Transliterated English into Tamil script, used informal *tú* in system UI, and once mixed Devanagari vowel signs into a Tamil word |
| `readme` | A real 1,800-line README to modernise · an invented Rust vector database · an invented Go CLI | 14 + 12 + 10 | Bullet-list features, ASCII art instead of diagrams, install steps in three places, the headline number repeated four to six times, SVGs written to disk and never embedded |
| `break` | A Kubernetes migration post-mortem · an About page for a pastry chef turned data scientist · a quarter's metrics that must not be a deck | 6 each | Decorated articles and stock scrollytelling; 0 of 3 respected reduced motion; and across 48 source facts the baselines invented four, the skill runs none |

</details>

<details>
<summary><b>Read before quoting these numbers</b> — <i>one run each, model graders, and a judge that got stricter every round</i></summary>

<br/>

- **One run per configuration.** No repeats, no error bars. A one-check swing is inside the noise that was never measured.
- **The graders were models**, with a one-line reason per check. Two round-1 "failures" on the principal skill were the grader misreading its own evidence (`!isEmpty` counted as a force unwrap).
- **The grader got stricter each round**, because each round added rules for what the last one had let through. A round-1 answer that passed "uses a `ButtonStyle`" with only `.buttonStyle(.plain)` fails under round-3 rules. So round-to-round deltas are soft; the with-versus-without gap inside one round is the part that holds.
- **It measures the skill's content when read**, not whether the agent would have triggered it.
- **The README checks were rewritten every round** to match the new bar, so its five rounds are five small benchmarks, not a trend line. The final, agent-graded round scored 9 of 36 without the skill and 32 of 36 with it.
- **`release` had no benchmark until December 2026.** Its first December tasks were too easy to separate the two sides (17 of 17 each); the harder round in [`benchmarks/2026-12-release`](benchmarks/2026-12-release) is the one charted. Before that it was measured by its release log: 19 of 26 releases since June, three questions per release cut to one, the fastest clean run 24 minutes. The indie-macOS rules inside `apple` started as one page of rules; 62 of the 89 lines in my global agent instructions still come from it.
- **The first rounds predate the commands.** Their final scores, without and with the skill: `apple` 32 and 41 of 42, `l10n` 17 and 25 of 25, `break` 9 and 18 of 18 (`readme` above). `readme` and `break` were re-run after their commands were added (old skill against new, one run each): 38 of 41 against 36 of 41, and 24 of 24 against 24 of 24. All five were run again in December 2026 (below).

</details>

<details>
<summary><b>December write-up and command tables</b> — <i>five skills, every command, with token counts</i></summary>

<br/>

**Themes, licence and credit, 12 December.** errata's own logo vanished for readers whose GitHub theme differs from their system, and its licence was a bare link. The readme skill now ships one image for both themes and closes with a licence sentence and a creator line. On three unlike projects: 18 of 18 checks with the changed skill, 6 of 18 with the one before. Tasks, grader and outputs: [`benchmarks/2026-12-theme-licence`](benchmarks/2026-12-theme-licence).

**December 2026, all five skills.** Fifteen tasks, three per skill, each run with the skill and without it, graded by script where a script can decide: the skill passed all 133 checks once one `release` fix was in, against 120 without. Then every skill was cut to cost less to run, in three passes, against the same tasks: the skill's extra cost per task fell from about 14k tokens and 18 s to about 7k tokens and 8 s, while it missed 3 of 124 checks against 14 without. The chart above is that final cut. `break`'s pitch task has no script check and is not in the chart. The tasks, graders and every output are in [`benchmarks/2026-12`](benchmarks/2026-12) and [`benchmarks/2026-12-lean`](benchmarks/2026-12-lean).

**Command by command.** One task per command, each run with the command and with the same request in plain words and no skill. `break`, run again on 9 December after its pages passed every check and still looked like templates: 36 of 38 checks with the skill, 26 without. Its two misses are on the flipbook: "34" appears without what it means, and it never asks whether the style is the one you meant. Graders were written before the runs; six fixes after the first grading (code and SVG path data read as copy, lettered concepts, native-script language names, `<path>` read as a paragraph, short labels in scripts missed) are noted in the grader and applied to both sides.

| Command | With the skill | Without | What the skill added | Tokens, with / without |
|:---|:---:|:---:|:---|:---:|
| `diagnose` | 6/6 | 5/6 | a time and word budget | 78.04k / 70.8k |
| `pitch` | 8/8 | 6/8 | what the reader does in each concept, and every fact accounted for; the baseline dropped a Q2 figure | 78.42k / 69.8k |
| `escalate` | 8/8 | 3/8 | something to do: the baseline was still section headings and stat boxes, with no control, and ignored reduced motion | 93.2k / 74.5k |
| `style` | 6/8 | 4/8 | a page counter, no card grid and no invented number; neither side asked whether the flipbook was the look you meant | 117.6k / 73.7k |
| `check` | 8/8 | 8/8 | both passed every check | 80.9k / 70.7k |

`apple`, the seven commands the first round didn't cover (`review`, `build` and `shape` were in it): 59 of 59 checks with the skill, 58 without. The checks run the code where they can: `swift build` with strict concurrency for `harden`, the tests for `test`, a deprecation-free build for `modernize`, file and line for every planted `audit` finding. A current model already does all seven well without the skill; the one difference is a migration order in `structure`. What the skill adds here is the same report shape every time and fewer turns on `init` and `ship` (25 s and 28 s against 58 s and 60 s). Four grader fixes after the first grading ("tools 6.0", numbered questions, "hardened-runtime", line ranges) apply to both sides.

| Command | With the skill | Without | Tokens, with / without |
|:---|:---:|:---:|:---:|
| `init` | 7/7 | 7/7 | 72.7k / 71.6k |
| `structure` | 8/8 | 7/8 | 78.1k / 70.2k |
| `test` | 9/9 | 9/9 | 78.4k / 78.6k |
| `modernize` | 8/8 | 8/8 | 76.6k / 74.8k |
| `audit` | 10/10 | 10/10 | 75.3k / 69.3k |
| `harden` | 8/8 | 8/8 | 92.6k / 89.0k |
| `ship` | 9/9 | 9/9 | 74.57k / 74.63k |

`l10n`, the three commands the first round didn't cover (`translate`, `review` and `variants` were in it): 27 of 27 checks with the skill, 25 without. The split that matters is `glossary add`: asked for a Tamil word for "waveform" with no source to check, the skill wrote the row as a flag and kept the English until a Tamil reader confirms; without it, the same candidate word went into the glossary as the entry, marked "unverified". One grader fix after the first grading (a numbered item carrying a proposed answer counts as a question) applies to both sides.

| Command | With the skill | Without | Tokens, with / without |
|:---|:---:|:---:|:---:|
| `init` | 8/8 | 7/8 | 73.5k / 71.8k |
| `glossary check` | 6/6 | 6/6 | 76.0k / 68.6k |
| `glossary add` | 5/5 | 4/5 | 78.9k / 68.3k |
| `audit` | 8/8 | 8/8 | 77.1k / 70.19k |

`readme`, the five commands the first round didn't cover (`audit`, `write` and `critique` were in it): 34 of 34 checks with the skill, 32 without. The first round with the skill scored 32 and showed two faults in the skill itself. `bolder` re-ran the benchmark on a different machine, got a slower time and cut the recorded comparison as unproven, although the file names its own machine. `svg` drew the chart for light mode only. Both command files now say what to do (keep a measurement that names its machine; render in light and dark), and both were run again: `bolder` kept the benchmark, and `svg` rendered on both backgrounds with greys that read on each. The light-and-dark check first asked only for a theme switch (`prefers-color-scheme`, `currentColor` or a `<picture>` pair), so it failed that chart; since 12 December it passes one set of colours that reaches 3:1 on both GitHub backgrounds, or an opaque background, and no longer accepts a theme switch, which follows the reader's system rather than their GitHub theme. The light-only first-round chart still fails it. The two misses without the skill: `init` asked its questions but wrote nothing down, and `svg` switched colours with `prefers-color-scheme`. Two grader fixes after the first grading (an edited README saved to `outputs/` instead of in place, and a bulleted change list) apply to both sides. The first-round runs are kept as `with_skill-v1`.

| Command | With the skill | Without | Tokens, with / without |
|:---|:---:|:---:|:---:|
| `init` | 7/7 | 6/7 | 78.0k / 74.7k |
| `svg` | 7/7 | 6/7 | 78.2k / 76.4k |
| `distill` | 6/6 | 6/6 | 78.68k / 71.2k |
| `bolder` | 7/7 | 7/7 | 78.67k / 74.1k |
| `polish` | 7/7 | 7/7 | 77.3k / 72.5k |

The sixth `break` command, `build`, ran on three subjects far apart. The movie site in the `break` card above, for an app called Ringside: 12 of 12 checks with the skill, 8 without. A support team's quarter, for a phone: 7 of 8 each. A made-up bee study, for the public: 7 of 8 against 4; its homing rates appear only once you release the bees. Tasks, graders and every output for the five: [`benchmarks/2026-12-commands`](benchmarks/2026-12-commands).

`readme`, run again on 12 December. All eight README jobs, after fact badges and the glance-first rule: 63 of 65 checks with the skill, 59 without ([`benchmarks/2026-12-readme-rerun`](benchmarks/2026-12-readme-rerun)). Then three existing READMEs rebuilt (this repo, a CLI, a library), to see whether the skill draws instead of folding: a blind judge ranked the README from the changed skill first on all three, and this README is the result for this repo ([`benchmarks/2026-12-glance`](benchmarks/2026-12-glance)).

</details>

## Before and after

Left column: no skill. Right column: skill loaded.

<details open>
<summary><b>Tamil, before and after <code>l10n</code></b> — <i>seven strings, every "before" quoted from the grader's evidence</i></summary>

<br/>

| Source | Without the skill | With the skill |
|:---|:---|:---|
| microphone | ~~மைக்ரோஃபோன்~~ · transliterated | **நுண்ணொலிவாங்கி** · *checked later: in no source; now ஒலிவாங்கி* |
| buffer | ~~பைஃபர்~~ · transliterated | **இடையகம்** |
| kernel extension | ~~கர்னல்~~ நீட்டிப்பு · half English | **கருநிரல் நீட்சி** · *checked later: கருநிரல் is in no source; now flagged* |
| Sample Rate: %@ Hz | மாதிரி விகிதம்: %@ ~~Hz~~ · Latin letters | **மாதிரி வீதம்: %@ ஹெர்ட்ஸ்** · *checked later: Hz in Tamil letters, and the glossary's entry is பதம் எடுப்பு வீதம்; now பதம் எடுப்பு வீதம்: %@ Hz* |
| channel | ~~சேனல்~~ · transliterated | **தடம்** |
| "…your microphone", es_ES | ~~tu~~ micrófono, ~~Asegúrate~~ · informal | **su micrófono, Asegúrese** |
| "%d samples", Tamil plural | ~~மாதिरिகள्~~ · Devanagari inside a Tamil word | a Tamil word, in Tamil script only |

Each failure had a cause in the skill text and the fix was specificity: a Tamil-only exception for unit symbols, a glossary that grew from 8 rows to 31 with the wrong transliteration printed beside the right word, and an eleven-row *tú* to *usted* table in place of a one-line rule. Five edits; the failing rows above became the passing ones.

The grader had no Tamil references. Checked later against the Tamil Virtual Academy technical glossary, the University of Madras Tamil Lexicon and Tamil Wiktionary, three of those passing answers did not hold up: நுண்ணொலிவாங்கி and கருநிரல் are in none of them, and ஹெர்ட்ஸ் is the English word in Tamil letters. Every Tamil word in the skill now names its source, unit symbols stay in Latin, and a term no source has is flagged for a Tamil reader.

</details>

<details>
<summary><b><code>break</code>, command by command</b> — <i>the same request, without and with the skill</i></summary>

<br/>

`/break escalate`, the second time someone says "it still reads like an article". Without the skill: a stats row and a timeline, still an article. With it: a wheel out of true; tighten four spokes to read her story, and the last one runs it true.

<img src="assets/break-escalate.png" width="760" alt="Left, without the skill: a large name, a row of four stat boxes and a timeline. Right, with /break: a bicycle wheel on a truing stand, rubbing, with four Tighten tags around it" />

`/break style flipbook`. Without the skill: a book cover with Next buttons. With it: a hand-drawn sketchbook on a desk, 24 pages you flip by scrolling. Neither asked whether it was the look you meant.

<img src="assets/break-style.png" width="760" alt="Left, without the skill: a small teal book cover with a bike icon and Previous and Next buttons. Right, with /break: a hand-drawn sketchbook on a desk, a stick figure beside a bike, page 1 of 24 and a thumb at the corner" />

</details>

<details>
<summary><b>The skill was teaching what it forbade</b> — <i>why <code>apple</code> scored the same twice before it moved</i></summary>

<br/>

Round 2 scored 39 of 42, exactly like round 1, with different failures. The agent grepped its own answers, then grepped the skill, and found the anti-patterns in the reference files the answers were copying from.

```diff
  // references/02 and 05: the state pattern the skill forbids, in its own examples
- final class WorkoutManager: ObservableObject {
-     @Published var heartRate: Double = 0
+ @Observable final class WorkoutManager {
+     var heartRate: Double = 0
  }

  // references/05 and 12: five force unwraps of an optional API
- let hrType = HKQuantityType.quantityType(forIdentifier: .heartRate)!
+ guard let hrType = HKQuantityType.quantityType(forIdentifier: .heartRate) else {
+     throw HealthKitError.unavailableType(.heartRate)
+ }

  // references/08: the button had no style of its own
- Button(title, action: action).buttonStyle(PlainButtonStyle())
+ struct PrimaryButtonStyle: ButtonStyle {
+     func makeBody(configuration: Configuration) -> some View { … }
+ }

  // references/04 and 10: the one gap nobody's knowledge covered
+ The .systemextension lives at YourApp.app/Contents/Library/SystemExtensions/
```

Round 3: 41 of 42. The last miss, three `DispatchQueue.main.async` calls inside delegate callbacks, has a known fix that was never applied.

</details>

<details>
<summary><b>What a README looked like with and without <code>readme</code>, and why that changed</b> — <i>the March skill, then the December rewrite</i></summary>

<br/>

| | Without the skill | With the skill |
|:---|:---|:---|
| Features | Bullet list | HTML grid or blockquote cards |
| Diagrams | ASCII art | Two or more Mermaid types |
| Secondary detail | Inline, all of it | Collapsible sections with a summary that promises something |
| Installation | Scattered over three sections | One section, all methods inside |
| Headline number | Repeated four to six times | At most twice |
| SVG assets | Written to disk, never embedded | Created and referenced, light and dark |
| On the real README from the first task | 7 of 12 checks, same as the original it rewrote | 12 of 12 |

The turn that mattered was not a rule. After two rounds that passed their own checks and were still rejected ("nothing modern or fun or interactive"), the agent went and researched what GitHub actually renders: style tags and scripts are stripped, so animation has to live inside a separate SVG embedded as an image, where CSS keyframes do run. That research became the skill's visual patterns reference, removed in December 2026 because it produced decoration instead of evidence.

The table above is what the March skill was graded on, and it passed. Used on a real app in December, the same rules produced a generated gradient banner, a row of badges used as navigation, emoji headings and a journey diagram with made-up scores: decoration that would fit any repo and showed nothing of the app. The skill was rewritten around one question, "does it work?", answered with evidence from the project itself: a screenshot of the app running, the command's real output, a measured number with its source. Banners, badge navigation, emoji headings and journey diagrams are now banned, and its audit flags them. On the same real app, the rewritten skill put a screenshot taken from the simulator under the first line; the run without it showed no screenshot.

</details>

<details>
<summary><b>What the baselines invented, and <code>break</code> didn't</b> — <i>48 facts audited across three briefs</i></summary>

<br/>

| Brief | Without the skill | With the skill |
|:---|:---|:---|
| Kubernetes post-mortem | A polished scrolling article with hero statistics. Invented an uptime counter reading "2,191 days" | A terminal you operate: "relive it in 10 commands" |
| Pastry chef turned data scientist | A recipe card. Invented "27 layers" and a `pip install` for a package that does not exist | "Most About pages are a wall of text. Mine is a croissant." The page unfolds |
| Quarterly metrics, not a deck | Scrollytelling chapters. Invented "a day of collective user waiting returned every day" | The quarter as a phone home screen; each metric is an app you open |

Both sides kept 47 of the 48 source facts. The skill's one drop, "3 years as head pastry chef", became the rule that you write the fact manifest before you design. The baselines' four inventions became the rule that creativity spends on form, never on data.

</details>

## How a skill gets tuned

<p align="center">
  <img src="assets/loop.svg" width="760" alt="The tuning loop: run with and without, grade every check, trace each miss to a line in the skill text, fix the skill rather than the test, run again" />
</p>

<details>
<summary><b>Seventeen failures and the rule each one became</b> — <i>this is the whole method</i></summary>

<br/>

| Skill | What went wrong | What the skill says now |
|:---|:---|:---|
| `l10n` | "Hz" left in Latin letters inside a Tamil string; two rules contradicted each other | Unit symbols stay in Latin in every locale. The first fix spelled them in Tamil letters (ஹெர்ட்ஸ்), the transliteration the skill bans |
| `l10n` | "Microphone" came back as a sound-alike | A glossary where every Tamil word names a published source; a term no source has is flagged for a Tamil reader, never built. The first fix built words instead |
| `l10n` | Castilian UI addressed the user as *tú* | An eleven-row *tú* to *usted* conjugation table and a red-flag scan before returning |
| `apple` | The reference files used the patterns the rules forbid | References rewritten; the force-unwrap rule names the optional APIs that trap people |
| `apple` | Nobody stated where a system extension bundle lives | The path, in two references |
| `readme` | SVGs referenced that were never written | If you reference a file, create it |
| `readme` | One statistic in a badge, a caption and the prose; install steps in three places | A data point appears once; installation lives in one section |
| `break` | A seniority fact dropped while compressing | Inventory every fact before designing; verify each survived after building |
| `break` | Baselines fabricated numbers to decorate | Invent nothing; make jokes with form, never with data |
| `release` | The agent asked three questions per release; the bare scripts asked once | Exactly one combined gate: notes plus bump level; its answer authorises the whole chain |
| `release` | Dry changelog bullets, asked to fix eight times in five months | A mandatory tone gate: read the last shipped notes first, reject any bullet that could appear unchanged in any app's changelog |
| `release` | Every auto-update counted as a download | A separately named update asset, so organic and updater traffic split into their own tiles |
| `readme` | Generated banners, badge navigation, emoji headings and invented diagram scores, on a real app | Show the project working; those elements are banned and the audit flags them |
| `l10n` | Asked for `es`, wrote the Spanish under `es-ES`, so every key read as missing | Locale codes are written exactly as the user names them |
| `apple` | A review missed `NSAllowsArbitraryLoads` in an app's `Info.plist` | An audit rule for App Transport Security turned off |
| `readme` | Rebuilt a README by folding its prose: the benchmarks became a stack of folds, and nothing new was there to look at | Folding is not a fix: each section's point gets a chart or a capture. The audit flags folds stacked in a row, numbers with no chart, and prose walls |
| `readme` | errata's own logo vanished on a white page: a light/dark `<picture>` follows the reader's system, not their GitHub theme. Its licence was a bare link, and it named no creator | One image for both themes (an opaque card, or colours at 3:1 on white and GitHub dark); the licence says what a reader may do and keep; a creator line closes the page. Four audit rules check it |

</details>

<details>
<summary><b>A release with <code>/release ship</code></b> — <i>one question from you, start to finish</i></summary>

<br/>

1. The agent drafts the notes from what was merged, and every bullet passes the tone gate.
2. You read the notes as plain text.
3. One question: the notes plus the bump level. Your answer authorises the rest.
4. The agent runs the readiness checks, your release command, the CI build and the publish step.
5. It checks the update feed, then gives you a brief of what shipped.

</details>

## Where they came from

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontFamily": "-apple-system, Segoe UI, Helvetica, Arial, sans-serif", "textColor": "#6e7781", "titleColor": "#6e7781", "lineColor": "#6e7781", "cScale0": "#e0e7ff", "cScale1": "#fef3c7", "cScale2": "#dcfce7", "cScale3": "#f3e8ff", "cScale4": "#fce7f3", "cScaleLabel0": "#1c1917", "cScaleLabel1": "#1c1917", "cScaleLabel2": "#1c1917", "cScaleLabel3": "#1c1917", "cScaleLabel4": "#1c1917"}, "themeCSS": ".node-bkg { stroke: #6e7781; stroke-width: 1px; }"}}%%
timeline
    title Ten months, seven skills, then five
    February : macos-staff-engineer, one page of rules I was repeating every session
    March : principal-apple-engineer, built in 61 minutes, first benchmark the same evening
          : localization-professional, no English words in Tamil script
          : readme, rejected twice before it researched what GitHub renders
    June : release-orchestrator and github-ga4-release-dashboard, after nineteen hand-cut tags in May
         : break, from five rejected drafts of one page in one afternoon
    November : published, withdrawn the same night, re-read line by line, published again
    December : commands for every skill, short names, seven skills merged into five
             : the readme skill rewritten around evidence, every skill cut to cost less to run
```

The long version, with every round and every miss, is on my blog: [Things I Kept Telling the AI](https://sasimoorthy.com/blog/things-i-kept-telling-the-ai).

## Tests

**98 fixture runs, 0 failures.**

```bash
python3 tests/run.py
```

Each audit rule has a passing and a failing fixture under [`tests/`](tests), and the script checks that every rule has both. CI runs it, and the readme audit on this file, on each pull request.

## Licence

Apache 2.0: use these skills, change them and ship them, in personal or commercial work. Keep the [licence](LICENSE) and the [NOTICE](NOTICE) file with every copy, and mark the files you changed. The licence also grants you any patent rights the author holds in this work. Copies taken while the repo was MIT stay under MIT.

---

Created by [Sasi Moorthy](https://sasimoorthy.com)
