Score: 10 / 36
Hook 0 · Navigation 1 · No repetition 0 · Nothing lost 4 · Creative value 0 · Visuals 0 · Scan speed 0 · Truth 1 · Integrity 4

Context: no `.skill-context/readme.md` (no fact sheet) and no git history, so "Nothing lost" has nothing to diff against. It gets 4 by default, not because it was checked. "Integrity" is 4 because the README references no files, so nothing can be missing. This is a report only; nothing was changed.

P0 (wrong or broken)
  - Line 26: "Pagewatch checks 10,000 pages per minute on a laptop." has no source (no benchmark, hardware or methodology). It is also the README's only hard number, and the whole pitch rests on it. → Link a reproducible benchmark with hardware and page size, or remove the figure. Ask the owner for the source; do not guess.
  - Lines 24-25: the `-every` flag and the Slack/email/webhook notifiers are described with no syntax, no example and no config. Nothing here lets anyone verify them. → Confirm against the code and add a real command.
  - Line 20: `go install github.com/example/pagewatch@latest` is an unfenced code line and uses a placeholder `example` org. → Fence it and put in the real module path.
  - Line 38: "MIT" is stated but no LICENSE file is in the folder I was given. → Confirm one exists in the repo.

P1 (repetition, slow hook, no creative value)
  - Hook, lines 3-4: "pagewatch is a tool." says nothing. "very fast and lightweight and easy to use and has many features" is four unproven adjectives in one sentence. No visual, no bold line. A reader cannot tell what it does or why it beats `curl` plus `diff`. → One bold sentence naming the job (for example, what you get alerted about and where), plus one visual such as a short terminal SVG showing a change alert.
  - "Installation" is a heading twice: line 14 (binary, go) and line 28 (brew). Rule 2 says one section. → Merge into one Installation section with brew, go and binary as sub-items in a single `<details>`.
  - "Fast" appears 5 times: line 4 ("very fast"), line 10 ("Fast"), line 12 ("Fast diffing"), line 35 (FAQ "Is it fast?"), line 36 ("Yes, it is very fast."). None carries evidence. → Keep one claim next to the one sourced number.
  - 10,000 pages per minute appears twice in the same line, line 26: "Pagewatch checks 10,000 pages per minute on a laptop. Pagewatch checks 10,000 pages per minute." → Delete the second sentence; the number appears once.
  - Features (lines 8-12) is a five-item bullet list. "Watches pages" restates the first line of the README, and "Notifications" and "Config file" are labels, not features. → Cut it down to real differentiators, or make them cards.
  - Creative value is 0 of the required 2. There is no scenario, no before/after, no comparison with the obvious alternatives, no journey and no troubleshooting. → Add a before/after (manual refresh or cron + curl vs. pagewatch) and one real-world scenario (e.g. "alert me when a price page changes").

P2 (visual and scan-speed gaps)
  - No banner, no SVG, no Mermaid, no screenshot or terminal output. A project that watches pages has no picture of an alert. → Add a hero terminal SVG and one Mermaid flowchart (fetch, diff, notify).
  - No `<details>`, no anchors, no badges, no TOC. Navigation scores 1 only because the file is short. → Add a badge row (release, Go version, license) as the navigation, or a TOC, not both.
  - The FAQ is one question with a non-answer. → Replace with questions people actually have (how diffs are computed, selectors, politeness to servers) or delete it.
  - Usage (lines 24-26) is prose with no example command. → Show one fenced `pagewatch <url>` example with its output.

P3 (polish)
  - Line 38: "MIT" sits directly under the heading with no blank line, unlike the other sections. Add the license badge or a link to LICENSE.
  - Lines 3-4 are a hard-wrapped paragraph; the rest of the file is not. Pick one style.

Next: write, because the hook, features, usage and structure all need new content, not trimming. `distill` would have almost nothing to cut. Run `init` first if you want the fact sheet to hold the benchmark source, real module path and licence confirmation. Questions I need answered before `write` (I will not guess these):
  1. What is the source and setup for the 10,000 pages/minute figure?
  2. Real module path and confirmed licence file?
  3. Exact CLI syntax for `-every` and for each notifier?
  4. Who are the alternatives you want compared (if any)?
