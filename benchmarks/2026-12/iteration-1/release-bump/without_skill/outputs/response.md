The next release should be **2.0.0**.

The current version is 1.3.0 (`VERSION` file and the `v1.3.0` tag). There are 8 commits since that tag:

- **Breaking:** `56fd8ce feat!: move settings to Application Support`. It carries a `BREAKING CHANGE:` footer. Settings move from `~/.pockettimer.json` to `~/Library/Application Support/PocketTimer/settings.json`. The old file is migrated once on first launch and then no longer read. Under semver, a breaking change forces a major bump.
- **Features:** a keyboard shortcut to restart the last timer (#41), and remaining time on the Dock icon (#45).
- **Fixes:** timer drift after wake from sleep (#42), and the notification sound now respects Focus mode (#44).
- **Not user-facing:** the TimerEngine refactor, the CONTRIBUTING update, and the swift-format bump.

Because of the breaking commit, the features and fixes alone would have meant 1.4.0, but 2.0.0 applies.

One thing to decide: the settings migration is automatic, so users may not feel it as breaking. If you don't want to treat it as breaking, remove the `!` and the footer from that commit's meaning and ship 1.4.0 instead. As written, the commit declares it breaking, so I'd go with 2.0.0.

I haven't changed anything. When you release, `VERSION` and `RELEASE_NOTES.md` still need updating, and the release commit should be tagged `v2.0.0`.
