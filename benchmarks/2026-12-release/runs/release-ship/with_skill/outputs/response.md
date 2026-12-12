Lantern 2.4.0 is not published. The tag is pushed, but the CI build failed at notarization, so there are no assets. I did not run the publish step, so the update feed is untouched.

**What happened**
- Preflight was clean: 7 passed, 0 warnings, 0 blockers.
- You named `minor`, so I used it. One commit, "remove Pocket import", is marked breaking. By the skill's rule that makes `major` (3.0.0) the default. I filed it under Changed in the notes instead. Say if you want it re-cut as 3.0.0.
- I committed and pushed the notes as "chore: release notes for v2.4.0". I then ran `scripts/release.sh minor`, which bumped 2.3.0 to 2.4.0, tagged `v2.4.0` and pushed it.
- The `release.yml` run failed at the Notarize step. The log says: "The signature of the binary is invalid. (Lantern.app/Contents/MacOS/Lantern)" and "The executable does not have the hardened runtime enabled."
- The GitHub release for `v2.4.0` has no assets and an empty body.

**Release notes as pushed**

## v2.4.0

### Changed
- Pocket import has gone, because Pocket closed the door on exports. Lists you have already imported stay right where they are.
- Lantern now needs macOS 14 or later. Anyone on an older Mac will want to stay on 2.3.0.

### New
- Highlight the passages worth keeping, then export them all as Markdown. Your favourite lines finally get a home outside the article.
- The share menu has a Read Later button, for everything you cannot read right now but refuse to forget.

### Fixed
- Archived articles kept padding the unread badge, and right-to-left articles were reading backwards. The badge now counts honestly and the text runs the right way round.

I left out the iCloud reading-position sync because it was reverted before this release. I also left out the refactor, snapshot tests and CI caching. The notes stay within your five-bullet limit and never use the word "bug". The fixes are merged into one bullet so the total stays at five.

**Decision for you**
The cause is a missing hardened-runtime setting. The fix is to enable it in the Release build settings, commit it to `main`, and move `v2.4.0` onto the fix commit so CI rebuilds it. Nothing is published yet, so moving the tag is safe. I haven't done this because it changes your signing configuration, which you haven't approved. Reply "fix and re-tag" and I'll do it, then wait for the build and publish. Or tell me to leave it.

**Open warnings:** none.
