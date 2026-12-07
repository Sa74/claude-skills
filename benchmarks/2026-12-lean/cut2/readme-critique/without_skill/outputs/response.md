# Critique of work/README.md (pagewatch)

Verdict: this README does not yet let a stranger decide to try pagewatch or get it running. It has no example, no output, no differentiator, and two structural errors. Most of the fixes are cheap.

## Must fix

1. **Installation appears twice.** The first section covers the binary and `go install`. A second section further down covers `brew install`. Merge them into one section. Someone who stops reading after the first section never learns Homebrew is an option.
2. **A sentence is duplicated.** "Pagewatch checks 10,000 pages per minute on a laptop." appears twice in a row. This looks like a copy-paste slip and makes the README feel unproofread.
3. **The `go install` command is not in a code block.** Neither is `brew install`. Every command should be fenced with a language tag (```sh) so it renders monospaced and can be copied.
4. **There is no usage example.** "Run pagewatch with a URL" never shows the command. Show `pagewatch https://example.com`, then `pagewatch -every 1m https://example.com`, and show what output looks like when a page changes. Right now a reader can't tell whether this is a CLI, a daemon, or a service.
5. **Notifications are one line with no how-to.** "It can send a notification to Slack, email or a webhook" gives no flags, config keys, or example. Email needs SMTP settings, Slack needs a webhook URL. None of that is covered. This is a headline feature, so it needs a real example for each channel.

## Claims you can't back up

6. **"Very fast and lightweight and easy to use and has many features"** is the weakest sentence in the file. Each adjective is unsupported, and "many features" is followed by a list of five items, two of which are the same.
7. **"10,000 pages per minute on a laptop"** is the only hard number, and it has no context. Which laptop? Over what network? Were the pages cached, local, or live? Fetching 10,000 real remote pages a minute is about 170 requests per second, which will get most users rate-limited or blocked, so the claim invites doubt. Either say how it was measured (hardware, setup, a link to the benchmark script) or cut it.
8. **The FAQ answers "Is it fast?" with "Yes, it is very fast."** This repeats the claim without adding information. Replace it with questions people actually have: How does it detect changes (hash, text diff, CSS selector)? Does it render JavaScript? How do I ignore ads or timestamps? Does it respect robots.txt? Where is state stored? What happens if the site is down?

## Content gaps

9. **No explanation of what "change" means.** This is the central question for a tool like this. Is it a byte-level diff, a text diff, or a selector-scoped comparison? Dynamic pages with timestamps, ads, and CSRF tokens will trigger constant false alarms unless you can scope or ignore parts of the page. Say what is supported.
10. **The Features list says nothing.** "Watches pages" restates the title. "Fast" and "Fast diffing" duplicate each other. "Config file" gives no format, location, or example. "Notifications" has no channels listed, even though they are named later. Replace the list with concrete capabilities, for example CSS-selector watching, ignore rules, Slack/email/webhook alerts, and a YAML config, each with a link or example.
11. **No differentiator.** There is no mention of why this is better than existing tools (changedetection.io, Distill, a cron job running `curl | diff`). You don't need a comparison table. One honest sentence on the niche, such as a single static binary with no browser or server needed, would do.
12. **The config file is mentioned and never shown.** Add a minimal sample and say where the default location is.
13. **Platform, version, and requirements are missing.** Which OSes are supported? Does the binary need Go installed? Which Go version does `go install` need? Name the releases page with a link instead of "the releases page."
14. **The `-every` flag has no value format.** Is it `5m`, `300`, `5 minutes`? Show an example. Also list the other flags, or point to `pagewatch -h`.
15. **No project signals.** There are no badges, link to docs, contributing section, or issue tracker. The License section is just the word "MIT" on a heading with no blank line or link to the LICENSE file.

## Prose and style

16. The first paragraph begins "pagewatch is a tool." That says nothing, because everything is a tool. Lead with the job: "pagewatch watches web pages and alerts you when they change." Then add one sentence on how.
17. The name is capitalized inconsistently ("pagewatch" in the intro, "Pagewatch" later). Pick one.
18. "Written in Go" is a fact for contributors, not a selling point to users. It can sit lower down or be shown as a badge.
19. Heading structure is flat and in the wrong order. A conventional order is: one-line pitch, demo or example, install, usage, configuration, FAQ, license.

## Suggested structure

1. Title and one-sentence pitch.
2. Quick example: install and run in 3 lines, with sample output.
3. Install (one section: brew, go install, binary download).
4. Usage and flags.
5. Notifications (Slack, email, webhook), each with an example.
6. Configuration file, with a sample.
7. How change detection works, and its limits.
8. Benchmarks (only if reproducible).
9. FAQ with real questions.
10. License, with a link to the file.

## What is already fine

The scope is clear and small, and the install options (binary, `go install`, brew) cover the usual routes. The content is short enough that a rewrite is quick once the missing facts are filled in.

## Questions I could not answer from the file

- How are changes detected, and does it render JavaScript?
- What is the config file format, and where does it live?
- How was the 10,000 pages/min figure measured?
- Is the Homebrew formula in the default tap or a custom one? As written, `brew install pagewatch` may not work.

I can draft the rewritten README if you send answers to these.
