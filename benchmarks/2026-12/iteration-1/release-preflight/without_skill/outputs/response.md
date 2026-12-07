Not ready. Nothing was changed. Blockers, in order:

1. **Wrong branch, dirty tree.** You're on `feature/dock-badge-colors`, not `main` (the configured release branch). The branch tip equals `main` (5cdb34b), so no commits are unique to it. The tree is dirty:
   - `VERSION` is modified but uncommitted: 1.3.0 -> 1.3.1.
   - `DockBadge.swift` is untracked and contains only `// wip`.
   Decide whether the WIP file is part of this release (it looks like it isn't), and don't release from a tree carrying it.

2. **The version is wrong.** The uncommitted bump is a patch (1.3.1). Since v1.3.0 there are:
   - 3 features: restart-last-timer shortcut, Dock icon remaining time, and the settings move.
   - 2 fixes.
   - 1 breaking change (`feat!: move settings to Application Support`, with a BREAKING CHANGE footer).

   By semver that is a major bump (2.0.0). If you don't want to call it major, at the very least it is 1.4.0, never 1.3.1. Your call, but 1.3.1 undersells a change that moves users' settings files.

3. **No release notes for the new version.** `RELEASE_NOTES.md` stops at 1.3.0. It needs an entry covering:
   - New: restart-last-timer shortcut, Dock icon remaining time.
   - Fixed: timer drift after wake from sleep, notification sound respecting Focus mode.
   - Changed (breaking): settings now live in `~/Library/Application Support/PocketTimer/settings.json`. The old `~/.pockettimer.json` is migrated on first launch and then ignored.

   The settings move should be called out prominently in plain language.

4. **The release tooling isn't in this repo.** `.release-orchestrator.json` expects `make release BUMP={level}` and a `release.yml` workflow. The repo has no Makefile, no `.github/` and no source beyond the stub, so I couldn't confirm either exists. There are also no tests or build files here, so I couldn't verify that it builds or that tests pass.

5. **Couldn't check remote state.** There is no remote (as expected here), so I couldn't check these:
   - Whether `main` is up to date with origin.
   - Whether CI is green.
   - Whether the tag `v<new>` already exists on the remote.

   Locally the only tag is v1.3.0; the last release commit is 009a980 (chore: release 1.3.0).

Fine: the previous tag v1.3.0 matches the commit-history baseline, no merge conflicts or stashes, and the commit history is conventional-commit clean.

To get to ready:
- Switch to `main`.
- Drop or commit the `DockBadge.swift` stub separately.
- Pick the right version (probably 2.0.0).
- Write the notes.
- Run the release from a clean tree.
- Check CI on the real remote.

Question: is 2.0.0 what you want for the settings move, or do you want 1.4.0?
