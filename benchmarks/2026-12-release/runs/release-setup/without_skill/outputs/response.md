I've set the repo up for releases. I wrote a runbook, `work/RELEASING.md`, and I haven't committed it. I didn't release anything, tag anything or push anything.

**What I checked**
- `main` is clean and matches origin. The latest tag is v2.3.0, which matches `MARKETING_VERSION` 2.3.0, and that release is published.
- `RELEASE_NOTES.md` already has a v2.3.0 section, so the next release needs a new section before I can start it.
- GitHub CLI is logged in. The three secrets exist: NOTARY_APPLE_ID, NOTARY_PASSWORD and SPARKLE_PRIVATE_KEY.
- `scripts/release.sh` bumps the version, commits, tags and pushes. The tag push starts `release.yml`, which builds, notarizes and attaches the DMG and zip. `scripts/publish.sh` then publishes and updates the appcast.

**How I'll run each release**
1. Preflight: the tree is clean and up to date, CI is green on HEAD, and the secrets are present.
2. Pick the bump level from the commits since the last tag, and confirm it with you.
3. Draft the notes section under the header rules in `RELEASE_NOTES.md`: British spelling, at most five bullets, and never the word "bug". You approve it, then I commit and push it before tagging.
4. Run `release.sh`, watch `release.yml` to completion, check the assets, then run `publish.sh` and check the appcast.

I'll stop at any red check. I won't commit, push, tag or publish without your go-ahead for that specific release.

**Things you should know**
- The last commit (`db48664`) deleted `.release-orchestrator.json`, the old release config. I read that as deliberate and didn't restore it. The runbook records the same settings in plain form. Tell me if you want the file back.
- `.env.release` holds notarization credentials. It is gitignored, and I won't use or commit it. CI uses the GitHub secrets.
- `release.sh` and `publish.sh` write logs to `../release.log` and `../publish.log`, one level above the repo. That's harmless, but it's unusual.

**Questions**
- Do you want `RELEASING.md` committed to `main`? Tell me and I'll commit and push it.
- Which Apple ID should notarization use? The secrets exist, but I can't see their values.
