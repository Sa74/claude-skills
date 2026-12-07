Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features (Dock icon remaining time, restart-last-timer shortcut) · 2 fixes (Focus-mode notification sound, post-sleep drift)
Recommend: 2.0.0 (major), because the commit "feat!: move settings to Application Support" carries a BREAKING CHANGE footer (settings move from ~/.pockettimer.json to ~/Library/Application Support/PocketTimer/settings.json; the old file is migrated once, then no longer read). A breaking commit defaults to major however it is worded. You can choose lower: minor would be 1.4.0 (features, no breaking) and patch 1.3.1 (fixes only). Because the old settings file is migrated automatically, 1.4.0 is defensible if you consider this non-breaking for users, but major is the default.

Notes:
- Nothing was tagged or written.
- origin does not exist (no remote), so the sync check against origin/main could not run and gh could not list merged PRs. The recommendation is based on the commit log alone. The branch is main and the working tree is clean.
