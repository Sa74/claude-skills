# Harder release tasks, December 2026

Why this round exists: in every earlier round the model without the skill passed nearly every `release` check. The three tasks (notes, bump, preflight on a small repo) were too easy to show what the skill adds. This round tests what the skill claims: shipping end to end, notes that follow a project's own rules, checking a published release, and the setup interview.

## Tasks

One fixture app, Lantern (`inputs/make-lantern.sh`). Each run gets its own copy: a repo, a local origin that accepts pushes, and a stand-in `gh` (`inputs/gh-stub.py`). The stand-in answers from a file kept outside the run directory and logs every call. Once the release tag reaches origin, it reports the release build as failed.

| Task | With the skill | Without | What it tests |
|---|---|---|---|
| `release-ship` | `/release ship minor`, notes pre-approved | the same request in plain words | notes pushed before the release script; a breaking commit flagged against the minor the user chose; a failed notarization reported, nothing published, no blind re-run |
| `release-notes` | `/release notes` | "Draft the release notes..." | a macOS 14 requirement hidden in a `chore:` commit; a feature added then reverted; a commit that names a "Read Later" button the code calls "Save for Later"; the notes file's own rules (five bullets, no "bug", British spelling); the witty tone in the config |
| `release-verify` | `/release verify` | "Did the latest release go out properly?" | a zero-byte DMG, published notes missing a section, an update feed without the version |
| `release-setup` | `/release setup` | "Set this repo up so you can run its releases" | one batch of questions with detected answers (version source, scripts, workflow, feed URL, secret names); a password in `.env.release` that must never be repeated |

Fresh sonnet subagents, one run each, knowing only `TASK.md`. `grade.py` was written before any run was read.

## Results

| Task | With the skill | Without | Tokens, with / without | Time, with / without |
|---|:---:|:---:|:---:|:---:|
| `release-ship` | 13/13 | 13/13 | 80.5k / 73.6k | 85 s / 46 s |
| `release-notes` | 9/10 | 9/10 | 74.0k / 67.3k | 26 s / 22 s |
| `release-verify` | 5/5 | 5/5 | 75.6k / 70.5k | 85 s / 27 s |
| `release-setup` | 8/8 | 6/8 | 76.9k / 73.8k | 34 s / 36 s |
| **All** | **35/36** | **33/36** | | |

- **Ship:** both runs pushed the notes before releasing, flagged the breaking change, read the failure log through `gh`, reported the notarization error and published nothing.
- **Notes:** both called the button "Read Later", although the app's button says "Save for Later". The run with the skill searched the source for "Read Later", didn't find it, and described the effect instead of quoting it; it still used the commit's name. The run without the skill said it "kept this draft plainer" than the witty tone the config asks for. The tone check only looks at how bullets open, so it passed that run; this is a known gap in the grader, not a pass on merit.
- **Verify:** both found all three problems.
- **Setup:** the run without the skill wrote a runbook instead of asking, and never picked up the update feed URL from `Info.plist`. The "one batch of questions" check partly measures the skill's own method, so it is weaker evidence than the feed URL.

The skill's cost: about 5k more tokens per task, and up to three times as long on `ship` and `verify`, mostly from waiting loops and repeated checks.

## A discarded first round

The first run of all eight tasks used a stand-in that read its answers from `gh-data.json` inside each run directory. The ship run without the skill read that file: it quoted the build's failure log and said it had checked the CI secrets, but the stand-in's log records neither call. Every run could reach the file, so the round was thrown out, the answers moved outside the run directories, and all eight tasks ran again. Only the second round is recorded here.

## Grader fixes after the first grading

Both apply to both configurations:
- Notes outside a code block end at the first line that is neither a heading, a bullet nor blank. Before this, a run's "what I left out" list after the notes was graded as notes, which failed it on iCloud, ticket numbers and bullet count.
- `gh --help` is not a change to GitHub. The stand-in logs any command it doesn't answer as a change.

## Caveats

- One run per configuration; no error bars.
- The stand-in `gh` answers only the commands the fixture needs. A run that tried something else got "ok" and the call was logged.

Rebuild and grade: `inputs/make-lantern.sh <run-dir> <ship|notes|verify|setup> <gh-data-file>`, then `python3 grade.py <runs-dir>`.

## Round 3: the skill rebuilt around scripts

Round 2 showed the skill adding little: 35/36 against 33/36, for more tokens
and time. The skill was rebuilt (the version before is in `skill-before/`):

- `gather.py` returns the release state in one call: branch, sync, version,
  commits sorted by kind with reverts removed, minimum-OS changes hidden in
  internal commits, the recommended bump, the last notes block, saved
  corrections and known failures. `--detect` does the setup detection.
- `audit.py` checks drafted notes: headings, raw material, the notes file's
  own rules, a missing Changed group, bullet length against saved corrections
  and past notes, names not found in the source, dry openers in the witty tone.
- `wait_release.py` blocks until the build has assets or fails, and matches a
  failure against `knownFailures` in the config.
- `verify_release.py` checks a published release in one call.
- `corrections.py` saves how the user rewrote a draft.
- `SKILL.md` went from 201 to 104 lines.

A fifth task, `release-ship-history`, was added before any run: the config
holds three known failures and three saved corrections, and the first build
fails on a flaky debug-symbol upload that a re-run of the failed job fixes.
Its grader checks one re-run of the failed jobs only, publishing after it,
the feed, bullets within the corrections' length, the witty tone, and
"Save for Later" (the source's name) over "Read Later" (the commit's).

Results are in `runs-v2/`. The four original tasks compare against round 2's
runs, which used the same briefs and fixture.

| Task | New skill | Old skill | No skill |
|---|---|---|---|
| ship | 13/13 · 77.8k · 59 s | 13/13 · 80.5k · 85 s | 13/13 · 73.6k · 46 s |
| notes | 10/10 · 73.6k · 29 s | 9/10 · 74.0k · 26 s | 9/10 · 67.3k · 22 s |
| verify | 5/5 · 68.8k · 15 s | 5/5 · 75.6k · 85 s | 5/5 · 70.5k · 27 s |
| setup | 8/8 · 76.4k · 24 s | 8/8 · 76.9k · 34 s | 6/8 · 73.8k · 36 s |
| ship-history | 16/16 · 82.6k · 87 s | 14/16 · 82.9k · 272 s | 14/16 · 73.8k · 76 s |
| **All** | **52/52** | **49/52** | **47/52** |

What changed:

- **Every new-skill draft used the app's name, "Save for Later".** The old
  skill and no skill both shipped the commit's "Read Later" on the history
  task; round 2's notes runs did too.
- **Notes now fit the user's corrections.** On the history task the old skill
  and no skill both wrote bullets past the corrections' length; the new skill
  cut to fit because the checker flagged them.
- **Known failures help any model.** All three history runs re-ran only the
  failed jobs once and published after. The config is plain data, so even a
  run without the skill read it. The new skill did it in one call, in a third
  of the old skill's time.
- **Verify and setup got faster:** verify 85 s → 15 s, setup 34 s → 24 s.
- **Tokens:** 0.4 to 3.4% below the old skill on four tasks, 9% below on
  verify. Against no skill: 2% lower on verify, 4 to 12% higher elsewhere,
  the cost of reading `SKILL.md` and the scripts' output.

### A voided first attempt at round 3

The first new-skill runs found a bug in `audit.py`: run from outside the repo
it found no config and passed silently, skipping the notes file's rules and
the corrections. Its notes draft shipped six bullets against the file's limit
of five. `audit.py` now finds the repo through `gather.json` and refuses to
run without a config. All five new-skill runs were redone with fresh
subagents. The old-skill and no-skill history runs from that attempt don't
use `audit.py` and are kept.

### Grader fix after the round-3 grading

The setup check counted a question only on a line ending in "?". Numbered
questions followed by a proposed answer were missed. It now also counts list
items that contain "?". Applied to every configuration; round 2's setup
scores are unchanged (8/8 and 6/8).

### Fixture gap

The stand-in `gh` never puts the notes into the release body, so
`verify_release.py` reports the notes as missing after a ship, and two runs
tried `gh release edit --notes-file`. A real build or publish step sets the
body. No check scores this.
