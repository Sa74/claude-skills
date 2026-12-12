---
name: release
description: >
  Ship an app release end to end from a git repo that releases through GitHub.
  Drafts user-facing release notes from merged work and checks them against
  the project's own rules and past corrections, recommends a semantic version
  bump, runs a config-driven readiness gate, runs your release command (or a
  built-in bump, tag and push), waits for the CI build and handles the
  project's known build failures, publishes, verifies the update feed, and
  reports what shipped. On first use it detects the setup, asks once, and
  saves the answers to .release-orchestrator.json. USE THIS when the user wants
  to release, ship or publish a new version, cut a release, draft release
  notes, or check release readiness. Works well for macOS apps shipped as
  notarized builds with a Sparkle update feed, and for any project that tags
  releases on GitHub. Also builds a local HTML dashboard of how releases are
  doing: GitHub Releases download counts and, optionally, Google Analytics 4
  active users by app version (Firebase Analytics included); use it for "how
  is the release doing", adoption per version, download stats. Commands:
  setup, preflight, notes, bump, ship, verify, dashboard.
user-invocable: true
argument-hint: "[setup | preflight | notes | bump | ship | verify | dashboard] [version]"
metadata:
  family: errata
---

# Release Orchestrator

You write the notes and make the calls; the project's own scripts and CI do
the building. Everything project-specific lives in `.release-orchestrator.json`
at the repo root, including what this project's builds have failed on before
and how the user rewrote past notes. That file is what makes each release
faster than the last: read it, act on it, add to it.

The scripts in `scripts/` (this skill's directory) do the gathering, checking
and waiting in one call each. Use them instead of running the git and gh
commands yourself.

| Script | One call that |
|---|---|
| `gather.py` | returns branch, sync, last tag, version, every commit since the tag sorted into breaking / feature / fix / internal (reverts removed, minimum-OS changes flagged), merged PRs, the recommended bump, the last notes block, saved corrections and known failures |
| `gather.py --detect` | returns proposed answers for setup |
| `preflight.sh [--next-version <tag>]` | runs the readiness gate |
| `audit.py <draft> --gather <json>` | checks drafted notes: headings, raw material, the notes file's own rules, a missing Changed group, bullet length against past notes and corrections, names not in the source, dry openers in the witty tone |
| `wait_release.py <tag>` | blocks until the build has assets or failed, and matches a failure against `knownFailures` |
| `verify_release.py [tag]` | checks a published release: draft state, empty assets, notes against the file, the update feed |
| `corrections.py add <before> <after>` | saves how the user rewrote a draft |

## Commands

| Command | Does | Read |
|---|---|---|
| `setup` | Detect, ask once, write the config | [setup.md](references/setup.md) |
| `preflight` | The readiness gate; report and stop | [preflight.md](references/commands/preflight.md) |
| `notes` | Draft and check the notes; write nothing | [notes.md](references/commands/notes.md) |
| `bump` | Recommend the version; tag nothing | [bump.md](references/commands/bump.md) |
| `ship [version]` | The whole release, one approval gate | this file, then [ship.md](references/ship.md) |
| `verify [tag]` | Check a published release | [verify.md](references/commands/verify.md) |
| `dashboard` | Local HTML dashboard of downloads and GA4 users | [dashboard.md](references/commands/dashboard.md) |

**Routing.** A command word: read its file first. A request without one:
"release this", "ship v1.4" → `ship`; "are we ready" → `preflight`; "draft the
notes" → `notes`; "what version" → `bump`; "did it go out" → `verify`; "how is
it doing", downloads → `dashboard`. The command alone with no request: run
`gather.py`, recommend the two commands that fit (no config → `setup`; commits
since the tag → `preflight` then `ship`; a release in the last few days →
`verify`), and run nothing until the user picks.

## Ground rules

- **No config, or a field a step needs is missing:** run `setup` first.
- **Wrong branch, dirty tree or out of sync** (from `gather.py`): stop and say
  so. Never check out, stash or pull on your own.
- **Notes never contain raw material:** no PR titles or numbers, ticket ids,
  branch names, file paths or class names.
- **The notes are committed and pushed before the release command runs.**
- **One approval gate, then run to the end.** Never a second "confirm push?".
- **Credential files** (`.env*`, keys) are never opened, quoted or copied.
  Secret names only.

## Ship, steps 1 to 5

1. **Gather and gate.** Run `gather.py > <tmp>/gather.json` and
   `preflight.sh` in the same turn. Any ✗ → stop and say what fixes it.
   ⚠ items go into the gate message and the brief.
2. **Draft the notes** from the gathered commits, following
   [release-notes-style.md](references/release-notes-style.md). Before writing
   a word, read `notes.lastBlock` and every `notes.corrections` pair: the
   "after" side is how this user wants notes to read. Ignore commits marked
   internal unless `gather.py` flagged them `userFacing`.
3. **Check the draft** with `audit.py <draft> --gather <tmp>/gather.json`. Fix
   every error. Fix every warning too, unless you can say why it is wrong
   here; name any you keep in one line under the notes. A length warning
   built from saved corrections is the user's own bar: cut, don't keep. Run
   it again until it passes. The user sees only a draft that passes.
4. **The bump** is `recommend` from `gather.py`. If the user already named a
   level, use it, and if a commit is breaking, say in one line why major is
   the default.
5. **The gate.** Send the full notes as their own plain message, then ask
   together: approve or edit the notes, and choose the level (skip this
   question if the user named it). If the user already approved the notes in
   their request, there is no gate: continue. If the user edits the notes,
   save the pair with `corrections.py add <before> <after>` before going on.
   Once answered, lock the tag and run `preflight.sh --next-version <tag>`.

Steps 6 to 10 (write and push the notes, release, wait, publish, brief) are in
[ship.md](references/ship.md).
