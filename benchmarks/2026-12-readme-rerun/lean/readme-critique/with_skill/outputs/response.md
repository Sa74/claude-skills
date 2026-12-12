Critique of `work/README.md`. Nothing was changed.

Only the README was supplied. There is no repo, no git history and no `.skill-context/readme.md`. I could not check any claim against code, and I could not diff against a previous version.

```
Score: 14 / 28
Ten seconds 1 · Evidence 0 · Truth 1 · Economy 1 · No decoration 4 · Nothing lost 3 (no history to diff) · Integrity 4 (no files referenced)
```

**P0 (false or broken)**
- Usage: `Pagewatch checks 10,000 pages per minute on a laptop.` The number has no source: no benchmark, no command, no hardware. It is the only hard claim in the file. Either run a measurement and state the command, machine and result, or delete it.
- Line 3: `It is very fast and lightweight and easy to use and has many features.` These are unsupported claims. "Lightweight" and "many features" have no measurement or list behind them. Replace them with facts (binary size, the real feature list) or delete them.
- FAQ: `A: Yes, it is very fast.` This is the same unsupported claim a third time. Delete the FAQ, or answer it with the measured number.
- Possible unverified statements: `It checks every 5 minutes`, `-every`, and `Slack, email or a webhook`. These are plausible but unconfirmed. Check each against the code or `--help` before keeping it.

**P1 (no evidence, slow start, repetition)**
- Line 1: `pagewatch is a tool.` This says nothing. Use something like "pagewatch is a command-line tool that watches web pages and notifies you when they change." Even that sentence is a guess about the project, so confirm it from the code.
- Evidence: there is no output, screenshot or example anywhere. A reader never sees pagewatch run. Add a real invocation, such as `pagewatch https://example.com -every 1m`, and the actual output of a detected change. This is the largest gap.
- The run command is buried. Usage is a prose paragraph, and the one command a user needs (`pagewatch <url>`) is never shown in a code block. Put install and run directly under the one-line description.
- Duplicate section: `## Installation` appears twice (`Download the binary...` and `brew install pagewatch`). Merge them into one block. Also put the `go install` line in a code fence; it is currently bare text.
- Repetition: the 10,000-pages sentence appears twice in a row. "Fast" appears in line 3, in the Features list (`Fast`, `Fast diffing`) and in the FAQ. One fact belongs in one place.
- Features list: `Watches pages`, `Notifications`, `Fast`, `Config file`, `Fast diffing`. The first item restates the description, and `Fast` and `Fast diffing` overlap. The list says what exists but not how it works. Name the real things: the notification channels, the config file name and format, and how diffing is done (full text, selector, hash). Pull these from the code.
- Missing from the README: a license is stated but no platforms are, and `Go` has no version. If the manifest has these, add a single flat badge row. Do not invent values.

**P2 (decoration, length)**
- No banners, nav badges or emoji. This area is clean.
- The FAQ has one entry and adds nothing. Cut it.
- The file is short, so length is not a problem. The padding is the hype words listed above.

**P3 (polish)**
- Usage is one paragraph holding four facts (the interval, the flag, the notification targets, the speed claim). Split it into a command block plus a short list.
- Add the repo's real config example as a code block. It is currently only named in the features list.

Next: `write`, because the README has nothing to preserve beyond a few facts and needs a rebuild around real output. Before that, run `/readme init` in the actual repo so the facts (flags, notifiers, config, speed) come from the code. Then use `bolder` to capture the real output and a measured speed figure.

Needs you: the project source, or at least the CLI's `--help` and one real run. I need them to confirm the interval, flag and notifier claims and to produce a sourced performance number.
