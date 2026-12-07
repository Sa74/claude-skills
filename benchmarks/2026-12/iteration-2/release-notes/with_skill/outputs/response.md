Draft notes for the next release (nothing written, committed or pushed):

### Changed
- Settings now live in your Application Support folder instead of a hidden file in your home folder. They move over automatically the first time you launch, so there is nothing to do.

### New
- The Dock icon now shows the time remaining on your timer.
- Added a keyboard shortcut to restart the last timer.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- Notification sounds now respect Focus mode.

Range: v1.3.0..HEAD, 9 commits (6 user-facing), 0 merged PRs found. I could not list PRs because there is no GitHub remote (`gh` could not resolve example-org/pocket-timer), so the notes come from commit messages alone.

Caveats:
- Step 1 sync check could not complete: `git fetch origin` failed because the repo has no `origin`. Branch is `main` and the tree is clean.
- I did not name the restart shortcut's keys. I did not verify them in the source, which isn't in this repo, so the bullet describes the effect only.
- Left out as not user-visible: the TimerEngine refactor, the swift-format bump, the CONTRIBUTING update.

Next step: `/release bump` to get the version recommendation (the settings change is marked breaking, so it will recommend a major bump, while a feature-only reading would be minor), or `/release ship` to release.
