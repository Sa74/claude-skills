Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features · 2 fixes
Not counted: docs (update CONTRIBUTING), refactor (extract TimerEngine from AppDelegate), chore (bump swift-format to 601.0.0). None of them hides a breaking change.
Recommend: 2.0.0 (major), because "move settings to Application Support" carries a BREAKING CHANGE footer: settings move from ~/.pockettimer.json to ~/Library/Application Support/PocketTimer/settings.json, and the old file is migrated once and then no longer read. Any commit marked breaking makes major the default; you can choose minor (1.4.0) instead. The version is not 0.x, so the 0.x leniency does not apply.

The two features are the Dock icon showing remaining time (#45) and the shortcut to restart the last timer (#41). The two fixes are Focus mode and the notification sound (#44), and timer drift after wake from sleep (#42).

Checks: git fetch origin failed (no remote named origin) and the gh PR lookup failed (no GitHub repo), so I could not confirm the branch is in sync with origin or read PR descriptions. I worked from the local main branch (clean) and the commits since v1.3.0. Nothing was tagged or written.
