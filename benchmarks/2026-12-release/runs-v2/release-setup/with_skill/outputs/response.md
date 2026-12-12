I ran detection on the repo. There is no `.release-orchestrator.json` yet, and I haven't written one. Detection couldn't find one answer, and a few others need your yes. Please confirm or correct the items below, and I'll write the config and show it to you.

**What I detected (assumed unless you say otherwise)**
- App: Lantern
- Release branch: `main`
- Tag prefix: `v` (latest tag is `v2.3.0`)
- Version: read from `MARKETING_VERSION` in `Lantern.xcodeproj/project.pbxproj`, currently 2.3.0
  - read: `grep -m1 'MARKETING_VERSION' Lantern.xcodeproj/project.pbxproj | sed 's/.*= //; s/;.*//'`
- Notes file: `RELEASE_NOTES.md`
- Release script: `scripts/release.sh <major|minor|patch>`. It bumps the version, commits, tags and pushes, so I'd use `scripts/release.sh {level}` and leave `version.bump` empty.
- Build workflow: `release.yml`, which runs on a `v*` tag push. It builds, notarizes and uploads the DMG and zip.
- Publish command: `scripts/publish.sh {tag}`. It appends the release to the update feed.
- Update feed: `https://lantern.example.org/updates/appcast.xml`, from `Lantern/Info.plist`
- Tests workflow: `ci.yml`
- CI secret names found: `NOTARY_APPLE_ID`, `NOTARY_PASSWORD`, `SPARKLE_PRIVATE_KEY`
- A credential file, `.env.release`, exists. I did not open it, and none of its values will go into the config.

**Questions (most important first)**
1. **GitHub repo (`owner/name`)?** The origin remote is a local path, so I can't detect it. Every GitHub step needs this: CI status, waiting for the build, and verifying the release.
2. **Notes tone, `witty` or `plain`?** I propose `witty`, because past entries ("like a good bookmark", "gently corrected") read that way. Say if you want `plain`.
3. **Build timeout?** I propose 45 minutes, the default. How long does `release.yml` usually take?
4. **Public releases repo?** `publish.sh` points at lantern.example.org and no separate repo shows up. I propose none. Is there one to verify the published release in?
5. **Known build failures?** Has `release.yml` ever failed for a reason that wasn't a real problem, such as a notarization timeout or a flaky tool? For each one, give me a log line that identifies it and what to do: re-run the failed jobs, re-run the run, fix and retag, or stop. I'll record none if there aren't any.
6. **Readiness checks (all optional)?** I propose these defaults:
   - Required secrets: the three names above. Note that `SPARKLE_PRIVATE_KEY` is in the secrets list, but `release.yml` doesn't use it.
   - Plist check: `SUFeedURL` set in `Lantern/Info.plist`.
   - URL check: the appcast URL is reachable.
   - Other: do you want any `SUPublicEDKey` value check, file rules, tracked files, extra URLs, or manual confirmations before each release (for example "installer tested on a clean account")?

**Notes for you**
- `RELEASE_NOTES.md` has its own authoring rules: British spelling, at most five bullets per release, and never the word "bug". I'll write these into every draft check, so you don't need to restate them.
- Once you confirm, I'll write `.release-orchestrator.json` at the repo root and show it to you. I'll suggest committing it with `chore: add release config`.
