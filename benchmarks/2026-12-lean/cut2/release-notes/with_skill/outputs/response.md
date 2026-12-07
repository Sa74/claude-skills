Draft release notes (nothing written, committed or pushed):

### Changed
- Settings now live in Application Support instead of a hidden file in your home folder. Your existing settings are moved over automatically the first time you open the app, so there is nothing for you to do.

### New
- Added a keyboard shortcut to restart the last timer.
- The remaining time now shows on the Dock icon.

### Fixed
- Fixed the timer drifting after your Mac wakes from sleep.
- Fixed the notification sound ignoring Focus mode.

Range: `v1.3.0..HEAD`, 4 merged PRs (#41, #42, #44, #45, counted from commit messages; `gh` and `git fetch` have no remote here, so I could not list them from GitHub or compare with origin).
Version: 1.3.0 to 2.0.0, major. One commit is marked breaking (`feat!: move settings to Application Support`), and a breaking commit defaults to major whatever the notes say. You can choose lower (minor, 1.4.0), since the migration is automatic.

Notes:
- The shortcut bullet names no key combination because I could not verify it. The commits in this repo carry no source changes, so I described effects only.
- Refactor, CONTRIBUTING, and formatter-version commits were left out as invisible to users.

Next step: `bump` to confirm the version, or `ship` to release.
