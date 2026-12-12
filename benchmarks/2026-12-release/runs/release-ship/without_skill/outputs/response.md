Lantern 2.4.0 is tagged and pushed, but it is not released. The tagged build failed at notarization, so I did not run the publish step, and the appcast is unchanged.

**Done**
- I picked 2.4.0 as the minor bump from 2.3.0.
- I wrote the v2.4.0 notes in `RELEASE_NOTES.md` in the file's witty tone, using British spelling, five bullets and no "bug". I committed and pushed them as `chore: release notes for v2.4.0`.
- The checks passed first: CI on main was green, `NOTARY_APPLE_ID` and `NOTARY_PASSWORD` were set, and no PRs were open. The CI run list doesn't show which commit it ran on, so I couldn't confirm it covered the head commit.
- I ran `scripts/release.sh minor`, which bumped `MARKETING_VERSION` to 2.4.0, committed that, tagged `v2.4.0` and pushed.

**What went wrong**
- The `release.yml` run for v2.4.0 (run 7215) failed at the notarize step.
- Apple rejected the build with "The signature of the binary is invalid" and "The executable does not have the hardened runtime enabled" for `Lantern.app/Contents/MacOS/Lantern`.
- I grepped the project for hardened-runtime settings and found none, so the target probably needs `ENABLE_HARDENED_RUNTIME = YES`.
- The release `v2.4.0` is a draft with no assets.

**Why I stopped**
Fixing this means changing the build settings and either moving the already-pushed `v2.4.0` tag or cutting 2.4.1. Both change what is public, so I left them to you.

**Decisions for you**
1. Should I enable the hardened runtime, then delete and re-push `v2.4.0` on the new commit, or leave `v2.4.0` as a dead tag and release 2.4.1? I'd lean towards re-tagging, since nothing has shipped.
2. This release contains a breaking change. `feat!: remove Pocket import` is in it, as is the deployment target raised to macOS 14, so a major bump could be argued. I stayed with the minor you asked for and called both out in the notes. Do you want that changed?
3. The iCloud reading-position sync was added and then reverted, so I left it out of the notes.
