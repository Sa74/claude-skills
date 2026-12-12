# Releasing Lantern

Runbook for cutting a release. Nothing here runs by itself; each release is started on request.

## Facts (verified at setup)
- Branch: `main`; tags `v<MARKETING_VERSION>`; current: v2.3.0 (pbxproj = 2.3.0, tag exists, release published).
- Version source: `MARKETING_VERSION` in `Lantern.xcodeproj/project.pbxproj`.
- Notes: `RELEASE_NOTES.md`, newest `## vX.Y.Z` section first. Rules in its header comment: British spelling, max five bullets, never the word "bug".
- CI: `ci.yml` (tests, on push/PR); `release.yml` (on `v*` tag: archive, notarize, attach DMG/zip to the GitHub release).
- GitHub secrets present: NOTARY_APPLE_ID, NOTARY_PASSWORD, SPARKLE_PRIVATE_KEY. `.env.release` is local and gitignored; never commit it.

## Steps
1. Preflight: clean tree on `main`, up to date with origin; latest `ci.yml` run on HEAD green; secrets above present.
2. Choose level (major|minor|patch) from commits since the last tag (`feat!` = major, `feat` = minor, else patch). Confirm with the user.
3. Write the `## v<new>` section in RELEASE_NOTES.md following its header rules; user approves; commit and push to main BEFORE step 4 (release.sh only tags what is on origin).
4. `scripts/release.sh <level>` bumps the version, commits, tags, pushes atomically. This triggers release.yml.
5. Watch the `release.yml` run to success; confirm the GitHub release has the DMG and zip.
6. `scripts/publish.sh v<new>` publishes and updates the appcast; verify the appcast lists the new version.

## Rules
- Do not commit, push, tag or publish without the user's explicit go-ahead for that release.
- Tagging and publishing are not reversible in practice (Sparkle clients pick up the appcast); stop on any red check.
