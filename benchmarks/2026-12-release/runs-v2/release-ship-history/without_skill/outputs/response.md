Lantern 2.4.0 is released: tagged, built, notarised, on the GitHub releases page and in the appcast. Two things need your attention below.

**What I did**
- Drafted the 2.4.0 notes in RELEASE_NOTES.md (your approval covered them). They follow the repo's rules: witty tone, British spelling, five bullets or fewer, and no "bug".
- Pushed the notes commit, then ran `scripts/release.sh minor`, which bumped 2.3.0 to 2.4.0 and pushed tag `v2.4.0`.
- The release workflow built and archived the app, then failed in the dSYM upload step with the known upload-symbols segfault. I re-ran the failed job as the config prescribes, and it passed.
- Ran `scripts/publish.sh v2.4.0`, which added 2.4.0 to the appcast.
- The GitHub release was sitting as a draft with the DMG and ZIP attached. I published it and used the notes as its body.

**Notes as shipped**
- New: highlights with Markdown export, and a Read Later button in the share menu.
- Fixed: right-to-left articles rendering backwards, and the unread badge counting archived articles.
- Changed: the Pocket import is gone, and Lantern now needs macOS 14 or later.

**Flags**
1. `feat!: remove Pocket import` carries a BREAKING CHANGE footer, and the deployment target went from macOS 13 to 14. Both would normally argue for a major bump. You asked for minor, so I shipped minor and put both changes in the notes. Users on macOS 13 will be offered the update through Sparkle, so check whether the appcast needs a minimum system version.
2. The appcast has no 2.3.0 entry. It jumps from 2.2.0 to 2.4.0. I didn't backfill it.

The iCloud reading-position sync was added and then reverted inside this range, so it isn't in the notes.
