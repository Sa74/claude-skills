Draft release notes (plain tone, nothing written, committed or pushed):

### New
- Added a keyboard shortcut to restart the last timer.
- The Dock icon now shows the time remaining on your timer.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- The notification sound now respects Focus mode.

### Improved
- Settings now live in the Application Support folder. Your existing settings are migrated automatically on first launch.

Range: `v1.3.0..HEAD`, 8 non-merge commits, 4 of them carrying PR numbers (#41, #42, #44, #45). I could not list merged PRs: there is no GitHub remote, so `gh pr list` and `git fetch origin` both fail. The tree is clean on `main`, but I could not confirm it matches origin.

Notes on what I left out or kept vague:
- The commits have no bodies besides the settings one, and the repo has no source files (only `RELEASE_NOTES.md`, `VERSION` and the config). I could not check any behaviour in code, so the restart shortcut bullet does not name a key combination.
- Left out as invisible to users: the TimerEngine refactor, the swift-format bump, the CONTRIBUTING update.
- The settings move is marked breaking in its commit (`feat!`, old `~/.pockettimer.json` no longer read after migration). I listed it under Improved because the migration is automatic. If you would rather flag it as a change users need to know about, say so and I will reword it.

Version note for `bump`: current version is 1.3.0. There are two new features and a breaking-marked change, so the recommendation would be minor (1.4.0). Major (2.0.0) only if you want the settings move treated as a milestone.

Next step: type `/release bump` to settle the version, or `/release ship` to approve these notes and release.
