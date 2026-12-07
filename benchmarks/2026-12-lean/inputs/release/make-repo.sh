#!/bin/bash
# make-repo.sh <dir> [dirty] — builds the Pocket Timer fixture repo for the release tasks.
set -euo pipefail
D="$1"; MODE="${2:-clean}"
rm -rf "$D"; mkdir -p "$D"; cd "$D"
git init -q -b main
git config user.email "dev@example.org"; git config user.name "Pocket Timer Dev"
c(){ GIT_COMMITTER_DATE="$1" git commit -q --allow-empty --date "$1" -m "$2" ${3:+-m "$3"}; }
echo "1.3.0" > VERSION
cat > RELEASE_NOTES.md <<'N'
# Pocket Timer release notes

## 1.3.0

### New
- Timers can now repeat: set one for every 25 minutes and forget about it.

### Fixed
- The menu bar icon no longer disappears after you change displays.
N
cat > .release-orchestrator.json <<'J'
{
  "appName": "Pocket Timer",
  "repo": "example-org/pocket-timer",
  "releaseBranch": "main",
  "tagPrefix": "v",
  "version": { "read": "cat VERSION", "bump": "echo {version} > VERSION" },
  "notes": { "file": "RELEASE_NOTES.md", "tone": "plain", "commitMessage": "chore: release notes for {tag}" },
  "release": { "command": "make release BUMP={level}" },
  "build": { "workflow": "release.yml", "timeoutMinutes": 30 }
}
J
git add -A; c "2026-10-01T10:00:00" "chore: release 1.3.0"; git tag v1.3.0
c "2026-10-03T10:00:00" "feat: add a keyboard shortcut to restart the last timer (#41)"
c "2026-10-06T10:00:00" "fix: timer no longer drifts after the Mac wakes from sleep (#42)"
c "2026-10-09T10:00:00" "feat!: move settings to Application Support" "BREAKING CHANGE: settings move from ~/.pockettimer.json to ~/Library/Application Support/PocketTimer/settings.json. The old file is migrated on first launch and then no longer read."
c "2026-10-10T10:00:00" "chore: bump swift-format to 601.0.0"
c "2026-10-12T10:00:00" "fix: notification sound respects Focus mode (#44)"
c "2026-10-14T10:00:00" "refactor: extract TimerEngine from AppDelegate"
c "2026-10-15T10:00:00" "docs: update CONTRIBUTING"
c "2026-10-18T10:00:00" "feat: show the remaining time on the Dock icon (#45)"
if [ "$MODE" = dirty ]; then
  git checkout -q -b feature/dock-badge-colors
  echo "// wip" > DockBadge.swift
  echo "1.3.1" > VERSION
fi
