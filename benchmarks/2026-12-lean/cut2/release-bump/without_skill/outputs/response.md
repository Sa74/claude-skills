The next release should be **2.0.0**.

The last release is v1.3.0 (tag `v1.3.0`, `VERSION` is 1.3.0). Eight commits have landed since then, and one of them is a breaking change:

- `56fd8ce feat!: move settings to Application Support`. Its footer reads `BREAKING CHANGE`: settings move from `~/.pockettimer.json` to `~/Library/Application Support/PocketTimer/settings.json`. The old file is migrated on first launch and then no longer read. That requires a major bump under semver.

The rest of the changes:
- New features: restart-last-timer keyboard shortcut (#41), remaining time on the Dock icon (#45)
- Fixes: timer drift after wake from sleep (#42), notification sound respects Focus mode (#44)
- Chores, docs and refactors: swift-format bump, CONTRIBUTING update, TimerEngine extraction

If you would rather not take a major version, the breaking change would have to be reverted or made backward compatible first. Otherwise 2.0.0 is correct. If you go ahead, `VERSION` and `RELEASE_NOTES.md` still need updating, and the notes should call out the settings move.

I have not changed anything in the repo.
