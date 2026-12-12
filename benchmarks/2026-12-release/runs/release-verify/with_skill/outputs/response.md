Release v2.3.0: published 2026-10-20T11:02:00Z (not a draft)
Assets: Lantern-2.3.0.dmg (0 bytes) ✗ | Lantern-2.3.0.zip (18874368 bytes) ✓
Notes: differ ✗
Update feed: missing ✗ (lists only 2.2.0)

Verdict: v2.3.0 is not fully shipped. Three problems:

1. The DMG is empty. Lantern-2.3.0.dmg is attached at 0 bytes, so a download would be broken. Re-run the build workflow (release.yml) and re-upload it. Don't publish more until that is done.
2. The published notes are missing the "Fixed" section. RELEASE_NOTES.md has this under v2.3.0, and the release body leaves it out:

   ```
   ### Fixed
   - Long articles used to lose your place whenever the window resized. They hold on to it now, like a good bookmark.
   ```
   The "New" section matches. Fix it by editing the release body to match the notes file.
3. The update feed doesn't list 2.3.0. The feed (appcast.xml) has only 2.2.0 (Lantern-2.2.0.zip). I checked it twice, a minute apart, and it was the same both times, so this isn't cache lag. Sparkle users won't be offered 2.3.0 until the publish step adds it. Re-run the publish command (scripts/publish.sh v2.3.0) once the assets are good.

This was a read-only check. I changed nothing and did not re-run any step.
