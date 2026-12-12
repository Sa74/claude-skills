Release v2.3.0: published 2026-10-20 (not a draft)
Assets: Lantern-2.3.0.dmg (0 bytes) ✗ empty | Lantern-2.3.0.zip (18,874,368 bytes) ✓
Notes: differ ✗ — the published release is missing "### Fixed" and the bullet "Long articles used to lose your place whenever the window resized. They hold on to it now, like a good bookmark."
Update feed: missing ✗ (2.3.0 is not listed, and the release is older than 15 minutes, so this is not cache lag)
Verdict: not shipped cleanly. Fix in order:
1. Re-upload Lantern-2.3.0.dmg. It is empty, so anyone downloading the DMG gets nothing.
2. Edit the release notes so they include the "Fixed" group from the notes file.
3. Publish the update feed entry for 2.3.0. Check this after the DMG is fixed, because the feed entry depends on the build assets.

Nothing was changed; verify is read-only.
