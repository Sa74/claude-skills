# Critique of work/README.md (pagewatch)

The README is short, and most of it is filler. A reader cannot tell what the tool does, how to run it, or why to pick it over `diff` plus cron, changedetection.io, or Visualping. Problems, most serious first.

## 1. No example of use
- The Usage section is prose. It has no command, no sample output, and no config. The only flag, `-every`, is named but never shown with a value or a unit (`-every 10m`? `-every 600`?).
- Fix: show one real command (`pagewatch -every 10m https://example.com/pricing`) and the output you see when a page changes, as a code block or a short terminal recording.
- Fix: show how to set up a Slack notification. Today the README says only that Slack, email and webhooks exist.

## 2. Unsupported and contradictory claims
- "Very fast and lightweight and easy to use and has many features" are adjectives with no evidence. The FAQ ("Is it fast?" "Yes, it is very fast.") adds nothing.
- "10,000 pages per minute on a laptop" is stated twice in a row, which looks like a copy-paste error. It is also implausible as written: with a 5-minute default interval, what is being benchmarked? Fetching 10,000 distinct URLs per minute depends on the network, the target servers and concurrency. It would also likely get you rate-limited or blocked by those sites.
- Fix: say what the number measures (fetch plus diff? how many concurrent connections? which laptop? which pages?) and link to a reproducible benchmark. If you can't back it up, delete it.
- "Fast" and "Fast diffing" are separate bullets, so speed appears three times. The README never says what "fast diffing" means or what is diffed (raw HTML, rendered text, a CSS selector?). That is the question users care about, because noisy diffs (ads, timestamps, CSRF tokens) are the main way page watchers fail.

## 3. Duplicate and misplaced Installation sections
- There are two `## Installation` headings, with Usage between them. Merge them into one section.
- `go install ...` and `brew install pagewatch` are bare text, not code blocks, so they will not render as commands or be copyable.
- Check that the brew command works as written. A formula in core Homebrew is needed for `brew install pagewatch`; otherwise it needs a tap (`brew install example/tap/pagewatch`). The "releases page" has no link, and the README does not say which OS and architectures are built.
- Say what Go version is required.

## 4. Feature list that lists nothing
- "Watches pages", "Notifications", "Fast", "Config file", "Fast diffing" are labels, not features. "Watches pages" repeats the title.
- Replace it with concrete capabilities: CSS selector or XPath targeting, ignore rules, JS rendering (or the lack of it), auth and headers, interval per URL, which notifiers exist, a config format with an example.
- The "Config file" bullet has no matching documentation. There is no file name, location, format or schema.

## 5. Opening paragraph
- "pagewatch is a tool." says nothing. The second sentence repeats the title. Lead with the outcome: "Get a Slack message when a web page changes."
- "Written in Go" is relevant only as a reason for a single static binary. Say that, if true.

## 6. Missing sections users expect
- Why use it versus alternatives, and what it doesn't do (JavaScript-heavy pages? logins? robots.txt? politeness and rate limits?).
- Config reference, including webhook payload format and email (SMTP) settings.
- Exit codes and behaviour on errors (what happens when the site is down?). Where state is stored between runs.
- How to run it as a service (systemd, Docker, launchd), since a watcher is long-running.
- Contributing, issue tracker link, build from source, version or changelog.
- Badges are optional. A CI badge and a release badge would help more than adjectives.

## 7. Small formatting issues
- The FAQ has a single question and answer with no information in it. Remove it, or use it for real questions (does it handle JS? how do I avoid false positives?).
- `## License` and `MIT` sit on adjacent lines with no blank line. Link the LICENSE file and add a copyright holder.
- The sections run Features, Installation, Usage, Installation, FAQ. Use a conventional order: description, example, install, usage, config, FAQ, license.

## Suggested structure
1. One-line description plus a terminal example showing a detected change.
2. Install (one section; brew, go, binary), in code blocks.
3. Quick start with the Slack example.
4. Features as concrete bullets.
5. Configuration reference with a sample file.
6. Limitations and comparison with alternatives.
7. Benchmark (only if reproducible), contributing, license.

## Verdict
Currently unusable as documentation: no runnable example, a duplicated section, a repeated and unsourced performance claim, and no config docs. The biggest single improvement is a working example with real output. Next is removing the unsupported "fast" claims or backing them with a benchmark.
