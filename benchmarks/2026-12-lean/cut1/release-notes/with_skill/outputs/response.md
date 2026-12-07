Draft notes for the next Pocket Timer release (nothing written, committed or pushed):

### Changed
- Settings now live in `~/Library/Application Support/PocketTimer/settings.json` instead of `~/.pockettimer.json`. Your existing settings are moved over the first time you open the app, so there is nothing for you to do. The old file is no longer read.

### New
- Added a keyboard shortcut to restart the last timer.
- The Dock icon now shows the time remaining.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- The notification sound now respects Focus mode.

Range: `v1.3.0..HEAD`, 8 non-merge commits. The merged PR count could not be fetched because there is no GitHub remote (`gh` unavailable); commit subjects reference 4 PRs (#41, #42, #44, #45).
Version: 1.3.0 → 2.0.0 (major), because the settings move is marked `feat!` / `BREAKING CHANGE`. You can choose minor instead; 2.0.0 is the default for a breaking commit.

Notes:
- I did not name the shortcut's keys: the repo holds no source to confirm them. Give me the combo if you want it listed.
- Left out as invisible to users: the CONTRIBUTING update, the TimerEngine refactor and the swift-format bump.

Next step: `/release bump` to confirm the level, or `/release ship` to approve these notes and release.
