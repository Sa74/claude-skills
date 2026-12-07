Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features · 2 fixes
Recommend: 2.0.0 (major), because one commit is marked breaking (`feat!`, with a `BREAKING CHANGE:` footer): settings move from `~/.pockettimer.json` to `~/Library/Application Support/PocketTimer/settings.json`, and the old file is migrated once and then no longer read.

Breakdown of the 8 commits since v1.3.0:
- Breaking: settings location move.
- Features: remaining time on the Dock icon; keyboard shortcut to restart the last timer.
- Fixes: timer drift after wake from sleep; notification sound respecting Focus mode.
- No user-facing change: TimerEngine refactor, swift-format bump, CONTRIBUTING docs.

You can choose a lower level. Minor (1.4.0) would be the pick if you decide the automatic migration makes the move non-breaking for users, but major is the default for a breaking-marked commit. The version is not 0.x, so the 0.x leniency does not apply.

Checks and caveats:
- On `main` with a clean tree, as required.
- The sync check against origin could not run: this repo has no `origin` remote, so `git fetch` failed. I did not verify that local `main` matches origin.
- The merged-PR lookup also failed: `gh` could not resolve `example-org/pocket-timer`. The recommendation rests on the commit history alone.
- Nothing was tagged or written.

To ship it, run `/release ship 2.0.0`.
