Here are the draft notes. Nothing has been written, committed or pushed.

### Changed
- The Pocket import has gone, because Pocket shut down the export it relied on. Lists you already imported stay in Lantern, so there is nothing for you to do.
- Lantern now needs macOS 14 or later. Anyone still on macOS 13 should stay on the current version.

### New
- Highlight passages as you read, then export your highlights as Markdown. Your yellow marker finally has a job.
- The share menu now has a Read Later option, for articles that are not for today.

### Fixed
- Right-to-left articles stopped rendering backwards, and the unread badge stopped counting articles you had already archived.

Range: v2.3.0..HEAD, 0 merged PRs (the PR list came back empty, so this draft comes from the 11 commits). The version goes 2.3.0 to 3.0.0, a major bump, because removing the Pocket import is marked breaking. You can choose minor instead. Next step: `bump` or `ship`.

Choices I made, in case you disagree:
- **Left out:** the iCloud reading-position sync, because it was added and then reverted in the same range and does not ship. I also left out the article store refactor, the snapshot tests, the CI caching change and the ticket id.
- **Bullet limit:** the repo's five-bullet limit forced me to merge the two fixes into one bullet.
- **macOS 13 claim:** I based it on the deployment target moving from 13.0 to 14.0 in the project file.
- **Read Later wording:** I could not find "Read Later" in the app source, so I described the effect instead of quoting a button label.
- **Highlights:** the highlights feature is not in the source either. It rests on the commit message alone, so please confirm it ships.
