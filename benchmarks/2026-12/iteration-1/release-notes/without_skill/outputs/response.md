Here is the draft for the next release. I changed nothing in the repo; this is only shown here.

**Version:** 2.0.0. The last tag is v1.3.0, and one commit is marked as a breaking change (settings move), so semver calls for a major bump. If you would rather ship it as 1.4.0, say so, but then the notes must still call out the settings move clearly.

```markdown
## 2.0.0

### Changed
- Settings now live in `~/Library/Application Support/PocketTimer/settings.json` instead of `~/.pockettimer.json`. Your existing settings are migrated automatically the first time you launch this version. After that the old file is no longer read, so edit the new one if you change settings by hand.

### New
- The Dock icon now shows the time remaining on your timer.
- A new keyboard shortcut restarts the last timer you used.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- The notification sound now respects Focus mode.
```

Left out on purpose, because they do not affect users: the TimerEngine refactor, the swift-format bump, and the CONTRIBUTING update.

Things to check before you use it:
- The commits do not say what the restart shortcut is. If you want the key combination in the notes, give it to me.
- The notes format matches the existing `RELEASE_NOTES.md` (New / Fixed sections). I added a "Changed" section for the settings move, since 1.3.0 had no precedent for a breaking change.
- This covers the 8 commits after `v1.3.0` (`git log v1.3.0..HEAD`). No GitHub remote exists, so I could not cross-check PR descriptions (#41, #42, #44, #45); the wording comes from commit messages only.
