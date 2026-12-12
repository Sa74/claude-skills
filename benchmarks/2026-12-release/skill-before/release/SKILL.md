---
name: release
description: >
  Ship an app release end to end from a git repo that releases through GitHub.
  Drafts user-facing release notes from merged work, recommends a semantic
  version bump, runs a config-driven readiness gate, runs your release command
  (or a built-in bump, tag and push), waits for the CI build, publishes,
  verifies the update feed, and reports what shipped. On first use it
  interviews the user about their setup (repo, branch, version source,
  release and publish commands, checks) and saves the answers to
  .release-orchestrator.json. USE THIS when the user wants to release, ship
  or publish a new version, cut a release, draft release notes, or check
  release readiness. Works well for macOS apps shipped as notarized builds
  with a Sparkle update feed, and for any project that tags releases on
  GitHub. Also builds a local HTML dashboard of how releases are doing:
  GitHub Releases download counts and, optionally, Google Analytics 4 active
  users by app version (Firebase Analytics included); use it for "how is the
  release doing", adoption per version, download stats. Commands: setup,
  preflight, notes, bump, ship, verify, dashboard.
user-invocable: true
argument-hint: "[setup | preflight | notes | bump | ship | verify | dashboard] [version]"
metadata:
  family: errata
---

# Release Orchestrator

Drives a release from "the notes don't exist yet" to "published, update feed
live, summary delivered". It wraps the pipeline the project already has: you
write the notes and make the calls; the project's own scripts and CI do the
building.

Everything project-specific lives in one file at the repo root,
`.release-orchestrator.json`. Nothing in this skill is hard-coded to a project.

## Commands

| Command | What it does | Steps | Reference |
|---|---|---|---|
| `setup` | The setup interview: detect, ask once, write `.release-orchestrator.json` | 0 | [setup.md](references/setup.md) |
| `preflight` | The readiness gate on its own: report and stop | 0–2 | [preflight.md](references/commands/preflight.md) |
| `notes` | Draft the user-facing release notes and show them; nothing is written | 0–4 | [notes.md](references/commands/notes.md) |
| `bump` | Recommend the version bump with its reason; nothing is tagged | 0–1, 3, 5 | [bump.md](references/commands/bump.md) |
| `ship [version]` | The full release, notes to brief, with one approval gate | 0–10 | this file |
| `verify [tag]` | Check a published release: assets, notes, update feed | 9 | [verify.md](references/commands/verify.md) |
| `dashboard` | A local HTML dashboard of downloads and, optionally, GA4 users per version | — | [dashboard.md](references/commands/dashboard.md) |

### Routing

1. **The command alone, with no request anywhere in the conversation:** look
   at the repo. No `.release-orchestrator.json` → `setup`. Commits since the
   last tag → `preflight`, then `ship`. A release published in the last few
   days → `verify` or `dashboard`. Recommend the two that fit best, each with
   a one-line reason and the exact thing to type, then show the table. Run
   nothing until they pick.
2. **First word is a command:** for anything but `ship` and `setup`, read
   its reference file before doing anything else; it holds which steps to
   run and where to stop.
3. **A request without a command:** "release this", "ship v1.4" → `ship`.
   "Are we ready to release" → `preflight`. "Draft release notes" → `notes`.
   "What version should this be" → `bump`. "Did the release go out" →
   `verify`. "How is the release doing", downloads, adoption → `dashboard`.
   If two fit equally, ask once.

## Step 0 — Setup (first run, or when asked)

Look for `.release-orchestrator.json` at the repo root
(`git rev-parse --show-toplevel`).

- **Present and complete** → continue to step 1.
- **Missing, or missing a field a later step needs** → run the setup interview
  in `references/setup.md` before anything else.

The interview in short:

1. **Detect first.** Run the detection commands in `references/setup.md` so
   every question arrives with a proposed answer.
2. **Ask everything in one batch**, using your question tool if you have one.
   Do not drip questions one at a time.
3. **Never ask for a secret value.** Ask only for the *names* of CI secrets,
   and for file paths. If the user offers a password, token or key, tell them
   not to paste it.
4. **Write the config, show it, and get a yes** before using it.
5. Suggest committing it so the next release, and teammates, reuse it.

For `setup`, stop here.

## Ground rules

- **Work in the repo root, on the release branch** (`releaseBranch`). If the
  repo is on another branch, dirty, or out of sync with origin: stop and
  report. Do not check out, stash or pull on your own; the user decides how to
  reconcile.
- **Notes are committed and pushed before the release runs.** Step 6 always
  comes before step 7.
- **Notes never contain raw material.** No PR titles, branch names, file
  paths, ticket ids or internal jargon.
- **One approval gate, then run to the end.** See step 5.

## Step 1 — Locate and check

```bash
cd "$(git rev-parse --show-toplevel)"
git rev-parse --abbrev-ref HEAD              # must be releaseBranch
git status --porcelain                        # must be empty
git fetch origin <releaseBranch> && git rev-parse HEAD origin/<releaseBranch>   # must match
```

## Step 2 — Preflight gate

Run the bundled script from this skill's directory:

```bash
"<this skill's directory>/scripts/preflight.sh"
# Once the new tag is known (after step 5):
"<this skill's directory>/scripts/preflight.sh" --next-version <tag>
```

Show the table to the user. Then:

- **Any ❌ blocker → stop.** Say exactly what is red and what fixes it.
- **Red CI that the user says is a known flaky test:** re-run only the failed
  jobs (`gh run rerun <run-id> --failed --repo <repo>`), wait for green, run
  preflight again. A real compile or test failure is a real block. Never
  re-run to hide one.
- **⚠️ warnings → report and continue.** Mention them in the gate message
  (step 5) and again in the final brief. Do not ask whether to proceed.
- For `preflight`, stop here.

## Step 3 — Gather change material (input only)

```bash
LAST_TAG=$(git tag --sort=-creatordate | head -1)
LAST_DATE=$(git log -1 --format=%cI "$LAST_TAG")
git log "$LAST_TAG"..HEAD --no-merges --format='%s%n%b'
gh pr list --repo <repo> --base <releaseBranch> --state merged \
   --search "merged:>=${LAST_DATE%T*}" --json number,title,body,labels -L 50
```

If there is no tag yet, use the full history. This is source material for
understanding what changed *for users*. None of it goes into the notes
verbatim.

## Step 4 — Draft the notes

Follow `references/release-notes-style.md`. It covers structure, the
one-line-per-bullet limit, the "only claim what ships" rule, and the two tones
(`notes.tone`: `witty` or `plain`). If the notes file has its own authoring
rules at the top, those win.

Draft the block content only, with no version heading yet. Do not ask about it
yet; it goes into the single gate in step 5.

## Step 5 — Recommend the bump, then the one gate

Read the current version with the configured command (`version.read`) and
compute the three candidates:

- `major`: `(M+1).0.0` · `minor`: `M.(m+1).0` · `patch`: `M.m.(p+1)`

Recommend from the drafted notes and the commits themselves:

- Any commit marked breaking (`!` after the type, or a `BREAKING CHANGE:`
  footer) → **major**, however the notes word it. The user can choose lower;
  say why major is the default.
- A real user-facing feature under `### New` → **minor**.
- Only fixes and improvements → **patch**.
- A deliberate milestone with nothing breaking → **major** only when the user
  asks for it.
- While the version is `0.x`, breaking changes and features usually stay
  `minor`. Say so, so the choice is informed.

**The gate — exactly one interaction:**

1. Send the full drafted notes as their own plain message first. Text that
   shares a turn with a question dialog can be hidden behind it.
2. Then ask two questions together: approve or edit the notes, and choose the
   bump level (recommendation first). If the user already named the level
   when invoking the skill, skip the second question.
3. Include any preflight warnings in the same message.

Edits to the notes loop back into the same gate. Answering it *is* the
decision to ship: once both answers are in, lock the version and tag
(`<tagPrefix><version>`), re-run preflight with `--next-version <tag>`, and
run every remaining step without asking again. Do not add a second "confirm
push?" question.

## Steps 6–10 — Ship

Only for `ship` or a full release: read `references/ship.md` now and follow
it (write and push the notes, run the release, wait for the build, publish,
brief, and what to do when a step fails).

## Working economically

- One `git log` over the range, read once. Do not re-run commands whose
  output you already have.
- Ask only for decisions that are the user's (version, publish); propose the
  answer with the question.
- Make independent calls together in one turn: the command file, the config
  and the git commands that don't depend on each other.
