# Critique of work/README.md (pagewatch)

**Verdict:** This README does not yet tell a stranger what pagewatch does better than the alternatives, how to run it, or why to trust the speed claim. Most of the problems are fixable in an hour. The numbers and the missing usage detail are the ones that matter.

## Highest-impact problems

1. **The opening is empty.** "pagewatch is a tool" says nothing. "Very fast and lightweight and easy to use and has many features" is four unsupported adjectives. A reader can't tell what it's for. Who uses it, and for what? Price tracking, docs changes, status pages? Replace it with one concrete sentence plus one differentiator. Example shape: "pagewatch checks web pages on a schedule and alerts you (Slack, email, webhook) when the content changes."

2. **"Fast" is claimed five times and proven once, badly.** It shows up in the intro, the Features list (twice: "Fast", "Fast diffing"), the FAQ ("Yes, it is very fast"), and the Usage claim of 10,000 pages per minute. That claim has no hardware, network, page size, concurrency setting or method behind it. 10,000 pages/min is about 167 requests/sec, which is network-bound and implausible on a laptop without heavy concurrency and polite-crawling caveats. Either publish how you measured it (machine, page set, flags, command to reproduce) or delete it. The FAQ entry is circular and should go. An unsupported number is worse than none, because it makes readers doubt the rest.

3. **The claim is stated twice in a row.** "Pagewatch checks 10,000 pages per minute on a laptop. Pagewatch checks 10,000 pages per minute." This is a copy-paste duplicate and reads as unreviewed.

4. **Usage is not usable.** There is no command example. "Run pagewatch with a URL" doesn't show the syntax, and `-every` has no value format (`-every 10m`? seconds?). Notifications to "Slack, email or a webhook" give no flags, config keys or credentials setup. There is no sample output, so the reader can't tell what a change alert looks like. Add a copy-pasteable quickstart, for example `pagewatch https://example.com -every 10m -notify slack`, and show the resulting notification or diff. Use the real flags.

## Structure and consistency

5. **Two "Installation" sections, split by Usage.** Go install and download are in one, brew in another after Usage. Merge them into one section placed before Usage. The reader should not hit an install section, then usage, then another install.

6. **Code is not formatted.** `go install ...`, `brew install pagewatch` and `-every` need code fences and inline code. As written, commands run into prose and can't be copied cleanly. Fence them with `bash`.

7. **Features list is a list of nouns, not features.** "Watches pages" restates the title. "Notifications" doesn't say which. "Config file" doesn't say the format or location. "Fast" and "Fast diffing" are duplicates with no content. Make each item specific: what is diffed (raw HTML, rendered text, CSS selector?), which notification channels, config format and an example.

8. **Config file is mentioned but never documented.** There is no schema, no location, no example, no precedence against flags. If the config is a headline feature, it needs a short example block.

## Missing content a reader will look for

9. **No explanation of what "change" means.** Whole-page hash, text diff, or a selector? Dynamic or JS-rendered pages? Ads and timestamps that change on every load are the usual false-positive source, so say how they're handled (or that they aren't). This is the main thing deciding whether the tool is useful.

10. **No comparison or positioning.** Existing tools (changedetection.io, urlwatch, Visualping, etc.) already cover this. Say in a line or two why someone would pick pagewatch, and what it doesn't do.

11. **No requirements or platform notes.** Which OS and architectures have release binaries? Which Go version does `go install` need? `@latest` is fine, but without a minimum Go version it may fail. Also confirm the brew formula exists (see the open question below).

12. **No operational basics.** Missing: how state is stored between runs, how to run it as a daemon or service, behaviour on network errors or non-200 responses, and robots.txt or rate-limit behaviour, which matters given the throughput claim.

13. **No project hygiene links.** Missing: build status, contributing guide, issue tracker pointer, changelog or release link. The license says "MIT" with no heading level separation, and it should link to a LICENSE file. "## License" followed directly by "MIT" is fine but thin.

## Smaller points

- The "It is written in Go" sentence is fine, but "It is" repeated four times in the first lines gives a choppy rhythm. Merge into one sentence after the new opening.
- The FAQ has one question, a circular one. Delete it, or replace with real questions: JS-rendered pages? How do I avoid false alerts? Does it respect robots.txt?
- The headings are ordered Features, Installation, Usage, Installation, FAQ, License. A conventional order is: what it is, install, quickstart, configuration, FAQ, license.
- No screenshot, terminal recording or sample output anywhere. For a CLI that emits alerts, one example output is worth more than the entire Features list.

## What works

- It is short and has a recognizable section skeleton.
- Two install routes (binary and `go install`) are the right ones to offer, plus brew if it actually exists.
- Naming the notification channels (Slack, email, webhook) in Usage is the one concrete selling point, and it should be moved up to the opening.

## Suggested order for a rewrite

1. One-sentence description plus the one differentiator.
2. A 5-line terminal example with its output.
3. Install (all methods, merged, with a Go version).
4. Usage and flags table (`-every` with format and default).
5. Notifications and config (with an example file).
6. How change detection works, and its limits.
7. Benchmarks, only with method and reproduction steps, or drop them.
8. FAQ with real questions, then License with a link.

## Open questions I could not resolve from the README alone

- Does the Homebrew formula `pagewatch` exist, in core or in a tap? If it's a tap, the command is `brew install <user>/<tap>/pagewatch`, and the bare command will fail for most people.
- Where does the 10,000 pages per minute figure come from, and can it be reproduced?
- What are the real flags and config format? I have not seen the code, so all example commands above are placeholders.
