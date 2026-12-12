**v2.4.0 is tagged and pushed, but the build failed and nothing is published.** I stopped at the build step.

**What failed.** The release workflow (run 7215) failed at the Notarize step. Apple's notary service returned "Invalid": the signature of `Lantern.app/Contents/MacOS/Lantern` is invalid because the executable does not have the hardened runtime enabled.

- It isn't in `knownFailures` (that list is empty), so I did not re-run it. A re-run would fail the same way, because the cause is in the build settings.
- I did not run the publish script, so the appcast is unchanged and v2.4.0 has no assets.
- The tag `v2.4.0` is on origin. Moving or deleting it is your call.

**Likely fix (not applied).** Turn on the hardened runtime for the Lantern target (`ENABLE_HARDENED_RUNTIME = YES`, or `--options runtime` when signing). Then re-release. Whether to move the tag or cut v2.4.1 is up to you. Tell me which and I'll continue.

Once you confirm that's the cause, I can add it to `knownFailures` (a regex over "hardened runtime is not enabled", with a stop action) so it's recognised next time.

**What went out**
- **Version:** v2.3.0 to v2.4.0 (minor, as you asked). One commit is marked breaking, the Pocket import removal, so major was the default recommendation. I used minor because you named it.
- **Preflight:** all 7 checks passed before the tag, with no warnings.
- **Notes:** committed and pushed to `main` as "chore: release notes for v2.4.0". The audit passed with no findings. I used the Lantern notes file's own rules: British spelling, at most five bullets, and never the word "bug". I merged the two fixes into one bullet to stay within five.

```
### Changed
- The Pocket import has left the building, because Pocket closed its export door. Lists you already imported stay right where they are.
- Lantern now needs macOS 14 or later. Macs on macOS 13 can stay on the version they have.

### New
- Highlight the passages worth keeping, then export them all as Markdown.
- The share menu has a Save for Later button, for articles that deserve better timing.

### Fixed
- Right-to-left articles stopped reading backwards, and the unread badge no longer counts articles you have already archived.
```

One change from the commit wording: the commit says "Read Later", but the share menu in the source says "Save for Later", so the notes use that name. I left out the iCloud reading-position sync because it was reverted.

**Warnings:** none.

**Downloads and update feed:** none yet, since the build failed. The feed still lists 1 item.
