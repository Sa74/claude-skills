Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features · 2 fixes
Not counted: refactor: extract TimerEngine from AppDelegate (internal); docs: update CONTRIBUTING; chore: bump swift-format to 601.0.0
Recommend: 2.0.0 (major), because "feat!: move settings to Application Support" carries a BREAKING CHANGE footer (the old ~/.pockettimer.json is migrated once, then no longer read), and a breaking commit defaults to major. The version is 1.x, so the 0.x rule that keeps breaking changes at minor does not apply.

Alternatives: minor 1.4.0 (two features, the Dock icon countdown and the restart shortcut) or patch 1.3.1. Both would hide the breaking change from users. You can pick a lower level, but the break is real. The settings file moves, and anything that reads the old path stops working.

Checks and caveats:
- On branch main, working tree clean, VERSION reads 1.3.0, last tag v1.3.0.
- Could not confirm sync with origin: the repo has no remote, so `git fetch origin` failed. I did not check the merged-PR list either: `gh pr list` failed, since the repo is not on GitHub. The count comes from the commits alone.

Nothing was tagged or written.
