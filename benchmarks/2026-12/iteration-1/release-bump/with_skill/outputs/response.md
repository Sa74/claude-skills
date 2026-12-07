Current: 1.3.0
Since v1.3.0: 1 breaking · 2 features · 2 fixes
Recommend: 2.0.0 (major), because one commit is marked as a breaking change: settings move from ~/.pockettimer.json to ~/Library/Application Support/PocketTimer/settings.json, and the old file is no longer read after the first-launch migration.

Alternatives: 1.4.0 (minor) and 1.3.1 (patch). Minor is defensible, since the migration is automatic and users won't have to do anything. I still recommend major because the commit declares it breaking and the old file is abandoned, so a downgrade would not see the new settings. Major is your call.

Not counted: 3 commits are internal only (formatter bump, TimerEngine refactor, CONTRIBUTING docs).

Caveats from the checks:
- The repo has no `origin` remote, so `git fetch` failed and I could not confirm the branch is in sync with origin. A real release would stop here. Local state is clean on `main`, which is the configured release branch.
- `gh pr list` failed because example-org/pocket-timer is not reachable. I used commit messages only, so any PR text or labels were not read.

Nothing was tagged, written or committed. To continue, run `/release ship 2.0.0` (or name another level).
