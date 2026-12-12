I've inspected the repo and I'm holding off on writing `.release-orchestrator.json` until you answer the questions below. Reply "all defaults" to accept every proposed answer, or correct individual lines. Nothing has been written or changed.

## What I detected

- **Repo:** origin is a local path, not a GitHub URL, so I can't derive `owner/name`. I need that from you.
- **Branch:** `main` (origin/HEAD is `origin/main`).
- **Tags:** latest is `v2.3.0`, so the prefix is `v`.
- **Version:** `MARKETING_VERSION = 2.3.0` in `Lantern.xcodeproj/project.pbxproj`.
- **Notes file:** `RELEASE_NOTES.md`, with a block headed `## v2.3.0`. It starts with Lantern's own authoring rules: British spelling, at most five bullets per release, never the word "bug". Those rules override the general style guide, so I'll follow them.
- **Release script:** `scripts/release.sh <major|minor|patch>` bumps the version, commits, tags and pushes atomically.
- **Publish script:** `scripts/publish.sh <tag>`.
- **Workflows:** `ci.yml` (tests, runs on push and PR) and `release.yml` (builds on `v*` tags).
- **Update feed:** `SUFeedURL` is `https://lantern.example.org/updates/appcast.xml`, and `SUPublicEDKey` is set in `Lantern/Info.plist`.
- **CI secrets present (names only):** `NOTARY_APPLE_ID`, `NOTARY_PASSWORD`, `SPARKLE_PRIVATE_KEY`.

## Questions (one batch, proposed answer first)

**Project**
1. App name: **Lantern**?
2. GitHub `owner/name` for tags and CI? There is no default, because origin is a local path. Needed.
3. Release branch: **main**?
4. Tag prefix: **`v`**?

**Version and notes**
5. Version read command: `grep -m1 'MARKETING_VERSION' Lantern.xcodeproj/project.pbxproj | sed 's/.*= //; s/;.*//'`. OK?
6. Notes file **RELEASE_NOTES.md**. Tone, `witty` or `plain`? I propose **witty**, because the existing entries ("like a good bookmark") are witty. The file's own rules still win either way.
   - Notes commit message: **`chore: release notes for {tag}`**. Do you want a CI skip marker added? `ci.yml` runs on every push, so a notes-only commit will otherwise start a test run.

**Release**
7. Release command: **`scripts/release.sh {level}`**. It bumps, commits, tags and pushes, so `version.bump` isn't needed. OK?
8. Build workflow: **`release.yml`**. Timeout: **45 minutes**? Tell me if your notarized builds run longer.

**Publish**
9. Publish command: **`scripts/publish.sh {tag}`**?
10. Is there a separate public releases repo? If so, what is its `owner/name`? I propose none.
11. Appcast to verify: **`https://lantern.example.org/updates/appcast.xml`**?

**Readiness checks**
12. Workflow that must be green on `main`: **`ci.yml`**?
13. Required secret names: **`NOTARY_APPLE_ID`, `NOTARY_PASSWORD`, `SPARKLE_PRIVATE_KEY`**? Please don't paste any values.
14. Plist checks on `Lantern/Info.plist`: `SUFeedURL` must be set, and `SUPublicEDKey` must equal the key currently in the file. Do you want it pinned? I'd rather you confirm that key is the right one than have me trust whatever is there.
15. File rules, for example "no ad-hoc signing (`CODE_SIGN_IDENTITY = "-";`) in the project file"? I propose none unless you name one.
16. Files CI needs that must be committed? I propose none.
17. URLs that must be reachable? I propose the appcast URL only. Note that `lantern.example.org` looks like a placeholder domain.
18. Anything a human must confirm before each release? For example "update notarization tested on a clean machine". I propose none.

## Things I noticed that you should look at

- **`release.yml` calls `scripts/notarize.sh`, which isn't in the repo.** A tag build would fail at that step. Is the script gitignored, or was it never committed? If CI needs it, I'd add it to `trackedFiles` so preflight catches a missing file.
- **`SPARKLE_PRIVATE_KEY` exists as a secret, but no workflow step uses it.** Something else may sign the appcast. Tell me what, so the verify step checks the right thing.
- **`.env.release` is in the working tree and gitignored.** That's correct, and I did not read its values. Keep it out of the config.
- **Earlier config:** history has a `.release-orchestrator.json` that was removed in "chore: drop the old release config". I did not use it as a source for the answers. Tell me if you want it as the baseline.

## After you answer

I'll write `.release-orchestrator.json` at the repo root, show it to you, and wait for your yes. I'd then suggest committing it as `chore: add release config`, with no commit made without your say-so.
