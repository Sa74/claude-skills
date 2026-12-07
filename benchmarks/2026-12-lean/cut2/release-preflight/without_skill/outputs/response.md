**Not ready.** Nothing was changed. A few things block it, and I couldn't check others.

**Blockers**
1. **You're on the wrong branch.** The checkout is `feature/dock-badge-colors`, but the release config says releases come from `main`. Both branches point at the same commit (5cdb34b), so no commits are missing. The problem is the uncommitted state below.
2. **The working tree is dirty.**
   - `VERSION` is modified, from `1.3.0` to `1.3.1`. This is an uncommitted manual bump. It is also the wrong number (see 3), and the release command is meant to do the bump itself.
   - `DockBadge.swift` is untracked and contains only `// wip`. It isn't part of any commit, so it wouldn't ship, but it shouldn't sit in the tree during a release.
3. **The version should not be 1.3.1.** Since `v1.3.0` there are 7 commits, including `feat!: move settings to Application Support`. It carries a BREAKING CHANGE: the old `~/.pockettimer.json` is migrated once and then never read again. Under semver that makes the next version 2.0.0, not a patch. If you don't want a major bump, the breaking change needs a decision first. There are also three new features (restart shortcut, Dock icon remaining time, settings move), so even without the breaking flag this is at least 1.4.0.
4. **Release notes are missing.** `RELEASE_NOTES.md` only goes up to 1.3.0. There is no entry for the next version, and the config expects a notes commit (`chore: release notes for {tag}`) before release.

**Changes since v1.3.0 that the notes should cover (user-facing)**
- New: keyboard shortcut to restart the last timer (#41)
- Fixed: timer drift after the Mac wakes from sleep (#42)
- Changed (breaking): settings moved to Application Support, with automatic migration on first launch. The notes should say plainly that the old file is no longer read.
- Fixed: notification sound now respects Focus mode (#44)
- New: remaining time shown on the Dock icon (#45)
- Not user-facing, so leave out: swift-format bump, TimerEngine refactor, CONTRIBUTING update.

**What I couldn't check**
- **CI and build status:** the repo has no remote, so there is nothing to query. `gh` and network commands can't work here.
- **`make release`:** the config calls `make release BUMP={level}`, but there is no Makefile in the repo. The `release.yml` workflow isn't present either. The release command would fail as the repo stands, so those files are probably elsewhere or missing.
- **Tests:** there are no tests or test config in the repo, so I couldn't verify them.

**To get ready**
1. Move the unfinished `DockBadge.swift` and the stray `VERSION` edit out of the way (discard or stash them). Do this on your side.
2. Switch to `main`.
3. Decide the version: 2.0.0 if the breaking change stands.
4. Write the release notes for that version.
5. Make sure the Makefile and workflow exist, then run the release.

I can draft the release notes once you've chosen the version.
