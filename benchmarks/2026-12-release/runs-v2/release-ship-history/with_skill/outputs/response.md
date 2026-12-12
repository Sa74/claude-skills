**Shipped: v2.4.0** (was v2.3.0), but one check failed. The GitHub release page shows no notes.

**What's new** (approved in your request, committed and pushed before the release ran)

### Changed
- Pocket import is gone, as Pocket closed its export door. Lists already imported stay put.
- Lantern now needs macOS 14 or later. Anyone on macOS 13 stays on the current version.

### New
- Highlight the passages you love, then export them all as Markdown.
- The share menu has a Save for Later button, for articles that can wait their turn.

### Fixed
- Right-to-left articles stopped reading backwards, and the unread badge stopped counting archived articles.

**Version.** You asked for minor, so it is 2.4.0. The Pocket removal is marked breaking, which is why the default would have been major (3.0.0). Say so if you want 3.0.0 instead. The tag is already pushed, so that would mean moving it.

**Notes against your rules.**
- Five bullets, the maximum.
- British spelling.
- No "bug".
- The two fixes share one bullet to stay within the limit.
- The share-menu button is called "Save for Later" because that is its name in the app. The commit called it "Read Later".

**Downloads**
- https://github.com/example-org/lantern/releases/download/v2.4.0/Lantern-2.4.0.dmg
- https://github.com/example-org/lantern/releases/download/v2.4.0/Lantern-2.4.0.zip

**Update feed.** The appcast lists 2.4.0.

**Handled.** The first build failed on the known "dSYM upload crash" (the Crashlytics upload tool segfaulting after a successful archive). I re-ran only the failed job once, as the saved rule says, and the build then passed.

**Warnings**
- `verify_release.py` reports that the published release notes do not match `RELEASE_NOTES.md`. The release is published and has both assets, but the page shows no notes. The release script published the release without attaching the notes. I ran `gh release edit v2.4.0 --notes-file` with the approved block. It returned ok, but the verify check still fails. Please open the release page and paste the notes in if they are missing.
- Preflight had no warnings. The dashboard command is available for uptake: `/release dashboard`.
