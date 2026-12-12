Lantern v2.4.0 is shipped (the previous release was v2.3.0). The build, publish and update feed all checked out.

**Version.** I used minor, as you asked. The default would have been major, because the Pocket import removal is marked as a breaking change. Dropping macOS 13 is also a break. Both are the first two items under Changed, so users are told.

**What's new**

### Changed
- Pocket import has left the building, because Pocket shut its export door. Lists you have already imported stay exactly where they are.
- Lantern now needs macOS 14 or later. If you are still on macOS 13, stay on 2.3.0.

### New
- Highlight passages and export them as Markdown, and tuck articles away from the share menu with Read Later.

### Fixed
- Right-to-left articles were reading themselves backwards. They now start on the correct side.
- The unread badge kept counting articles you had already archived. It has learned to let go.

The notes follow the file's own rules: British spelling, five bullets or fewer, and no "bug". I left out the iCloud reading-position sync because it was reverted before release. Refactors, tests and CI changes are also out.

**Release run**
- Preflight was clean: 6 of 6 checks passed, with no warnings.
- I committed the notes and pushed them to main. `scripts/release.sh minor` then bumped the version, tagged v2.4.0 and pushed.
- The first build failed with a crash in the dSYM upload step, after the archive had succeeded. That matches the known "dSYM upload crash" entry in the config, so I re-ran only the failed job. It went green.
- `scripts/publish.sh v2.4.0` ran and the appcast now lists 2.4.0.

**Downloads**
- https://github.com/example-org/lantern/releases/download/v2.4.0/Lantern-2.4.0.dmg
- https://github.com/example-org/lantern/releases/download/v2.4.0/Lantern-2.4.0.zip

**Update feed.** Updated; 2.4.0 is in the appcast.

**Warnings.** None open.

Run `/release dashboard` to track uptake.
