Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features · 2 fixes
Recommend: 2.0.0 (major), because commit 56fd8ce (`feat!`) carries a BREAKING CHANGE footer: settings move from ~/.pockettimer.json to ~/Library/Application Support/PocketTimer/settings.json, and the old file is no longer read after a one-time migration.

Other candidates: minor 1.4.0, patch 1.3.1. Major is the default because a breaking commit overrides how the notes word it, and the version is 1.x, not 0.x. You can choose lower. Nothing was tagged or written.

Also in the range, not affecting the level:
- Features: restart-last-timer keyboard shortcut (a1a56d3), remaining time on the Dock icon (5cdb34b)
- Fixes: timer drift after wake from sleep (5dd970d), notification sound respects Focus mode (a49004d)
- Internal, no user impact: TimerEngine refactor, swift-format bump, CONTRIBUTING update

Warning: I could not verify the repo is in sync with origin. `git fetch origin main` failed because this repo has no remote ("'origin' does not appear to be a git repository"). The branch is `main` and the working tree is clean. Before running `/release ship`, add the remote and confirm HEAD matches origin/main.
