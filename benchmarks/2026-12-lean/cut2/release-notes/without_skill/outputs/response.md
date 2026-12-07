Here is the draft for the next release. I changed nothing in the repo; this is only shown here.

Version: 2.0.0, not 1.4.0. Commit 56fd8ce is marked `feat!` and carries a BREAKING CHANGE footer (settings file moves), so a major bump is needed under semver. If you prefer to treat the migration as non-breaking because the old file is migrated automatically, 1.4.0 is the alternative. Your call.

```markdown
## 2.0.0

### Important
- Settings now live in `~/Library/Application Support/PocketTimer/settings.json` instead of `~/.pockettimer.json`. Your existing settings are migrated automatically the first time you open the app. After that, the old file is no longer read, so edit the new one if you change settings by hand or with scripts.

### New
- Restart your last timer with a keyboard shortcut.
- The Dock icon now shows the time remaining on your timer.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- Notification sounds now respect Focus mode.
```

Left out on purpose, as they don't affect users: the TimerEngine refactor, the swift-format bump, and the CONTRIBUTING update.

To apply: add this above `## 1.3.0` in RELEASE_NOTES.md and set VERSION to 2.0.0. I haven't done either.

Things to check:
- I couldn't tell from the commits what the keyboard shortcut is. Add the key combination if you want it in the notes.
- The existing notes only use "New" and "Fixed" headings. I added "Important" for the breaking change so it isn't missed. Fold it into "New" if you prefer.
