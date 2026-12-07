Here is the draft for the next release. I changed nothing in the repo; this is only a draft.

**Suggested version: 2.0.0.** One commit since v1.3.0 is a breaking change (`feat!: move settings to Application Support`), so by semver this is a major bump. If you would rather not call it 2.0, 1.4.0 is the alternative, but then the breaking change isn't signalled by the number.

It follows the existing style in `RELEASE_NOTES.md` (New / Fixed, plain tone).

```markdown
## 2.0.0

### Changed
- Settings now live in ~/Library/Application Support/PocketTimer/settings.json instead of ~/.pockettimer.json. Your existing settings are moved over the first time you open the app. The old file is not read after that, so if you edit settings by hand or keep them in a dotfiles repo, point to the new location.

### New
- The Dock icon now shows the time remaining on your timer.
- A new keyboard shortcut restarts the last timer you used.

### Fixed
- Timers no longer drift after your Mac wakes from sleep.
- The notification sound now respects Focus mode.
```

Left out on purpose because they don't affect users: the TimerEngine refactor, the swift-format bump, and the CONTRIBUTING update.

Things to check before you use it:
- I don't know the name of the keyboard shortcut (the commit doesn't say). If you want it in the notes, add the keys.
- The Dock icon commit says "remaining time" but not whether it is on by default or a setting. I wrote it as always on. Fix this if that's wrong.
- The notes would go in `RELEASE_NOTES.md` above the 1.3.0 section.
