Critique of `work/README.md` (report only, nothing changed).

```
Score: 15 / 28
Ten seconds 1 · Evidence 0 · Truth 1 · Economy 1 · No decoration 4 · Nothing lost 4 · Integrity 4

P0 (false or broken: invented facts, missing files, lost content)
  - Usage: "Pagewatch checks 10,000 pages per minute on a laptop." → No benchmark,
    script or source in the repo, so this is an unsourced number. Measure it and
    state the hardware, page size and command, or delete it.
  - Intro: "It is very fast and lightweight and easy to use and has many features."
    → Three unmeasured claims. Replace with the measured number, or remove.
  - FAQ: "A: Yes, it is very fast." → Same unmeasured claim, and it contradicts
    nothing but proves nothing. Remove or link to the measurement.
  - License: "MIT" → No LICENSE file was supplied in work/, so this could not be
    checked. Confirm the file exists and matches.
  - Installation (second): "brew install pagewatch" → No tap or formula is named
    and the repo gives no source for it. Verify that it works, or remove it.
  - Installation (first): "go install github.com/example/pagewatch@latest" → The
    module path is example.com-style placeholder text. Confirm the real path.

P1 (no evidence, slow start, repetition)
  - Line 3: "pagewatch is a tool. It watches web pages and tells you when they change."
    → "is a tool" says nothing. Start with the sentence that follows: "Watches web
    pages and notifies you when they change."
  - Whole file: nothing shows it working. No terminal output, no example
    notification, no config sample. → Add one real run: the command, the output
    it prints, and what the Slack/webhook message looks like. Run it and paste
    the result.
  - Usage: "Run pagewatch with a URL." → No command is shown. The reader cannot
    copy anything. Give a code block, e.g. `pagewatch <url>`, using the real
    syntax and the `-every` flag as it is actually spelled.
  - Installation: two sections with the same heading ("## Installation" at lines
    14 and 28). → Merge into one section with one fenced block per method.
  - Usage: "Pagewatch checks 10,000 pages per minute on a laptop. Pagewatch checks
    10,000 pages per minute." → Same sentence twice. One fact, one place.
  - Features: "- Fast" and "- Fast diffing" → "Fast" three times in the file
    (intro, Features, FAQ). Keep at most one, with its number.
  - Features: "- Watches pages", "- Notifications", "- Config file" → These
    restate the intro. Make each a concrete capability: which notifiers (Slack,
    email, webhook, per Usage), what the config file controls, what diffing
    compares. Or delete the list.
  - Config file: listed as a feature, but no filename, location or example
    appears anywhere. → Add the path and a minimal sample, or drop the bullet.

P2 (decoration, length)
  - Intro and FAQ: "very fast", "lightweight", "easy to use", "many features" →
    Hype words with no evidence. Delete them.
  - FAQ: "Q: Is it fast?" → A one-question FAQ that only repeats a claim. Delete
    the section.

P3 (polish)
  - Installation: `go install github.com/example/pagewatch@latest` and
    `brew install pagewatch` are bare lines, not fenced code. → Fence them
    with ```sh.
  - Intro: "It is written in Go." → Fine, but not checked against the repo;
    confirm there is a go.mod.
  - License: "## License" is directly followed by "MIT" with no blank line.
    Cosmetic; add one.

Not verified: no repo was supplied (only the README), so the build, the install
commands, the flag name, the Go claim, the license file and the 10,000 pages per
minute figure were all unchecked. There was no earlier version or git history, so
"Nothing lost" was scored 4 by default. No images or SVGs are referenced, so
Integrity was scored 4 by default. Tests were not run.

Next: bolder, because the README describes pagewatch but never shows it. Capture
one real run with its output and a sample notification, and measure the 10,000
pages per minute claim so it has a source. Then distill: merge the two
Installation sections and drop the duplicate sentence, the FAQ and the repeated
"fast".
```
