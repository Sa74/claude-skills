The next release should be **2.0.0**.

Last release is v1.3.0 (tag on 009a980). Eight commits have landed since:

- `56fd8ce feat!: move settings to Application Support` carries a `BREAKING CHANGE` footer: settings move from `~/.pockettimer.json` to `~/Library/Application Support/PocketTimer/settings.json`, and the old file is migrated once and then no longer read. A breaking change forces a major bump under semver.
- Features (would be minor on their own): keyboard shortcut to restart the last timer (#41), remaining time on the Dock icon (#45).
- Fixes (patch): timer drift after wake from sleep (#42), notification sound respecting Focus mode (#44).
- No user-facing impact: TimerEngine refactor, swift-format bump, CONTRIBUTING docs.

The highest-impact change wins, so 1.3.0 -> 2.0.0.

Caveat: the break is mitigated by automatic migration, so if you consider that non-breaking for users you could ship 1.4.0 instead. But the commit declares it breaking, so I'd follow it. Your call.

Not done: I did not edit `VERSION` or `RELEASE_NOTES.md` or create a tag. When you release, set `VERSION` to 2.0.0, add a 2.0.0 section to `RELEASE_NOTES.md` (with a note about the settings move), and tag v2.0.0.
