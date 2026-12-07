# ship: steps 6 to 10 and failure handling

Read this only when running `ship` (or the full release), after steps 0 to 5 in SKILL.md.

## Step 6 — Write, commit and push the notes

Insert the approved block at the top of the entries in `notes.file`, above the
previous newest version, under a heading `## <tag>`. Keep any comment header
at the top of the file where it is.

Show the diff for visibility, then:

```bash
git add <notes.file>
git commit -m "<notes.commitMessage with {tag} filled in>"
git push origin <releaseBranch>
```

## Step 7 — Run the release

**If `release.command` is set**, run it with `{level}`, `{version}` and `{tag}`
filled in, and stream its output. On macOS, prefix long runs with
`caffeinate -dimsu` so the machine stays awake.

**If it is empty**, do the built-in release:

```bash
<version.bump with {version} filled in>
git commit -am "chore: bump version to <version>"
git tag <tag>
git push --atomic origin <releaseBranch> <tag>
```

If `build.workflow` is empty, nothing builds on the tag. Create the GitHub
release yourself from the approved notes:

```bash
gh release create <tag> --repo <repo> --title "<tag>" --notes-file <file with the approved block>
```

## Step 8 — Wait for the build

When `build.workflow` is set, the tag push starts it. Wait until the release
has assets, up to `build.timeoutMinutes`:

```bash
until [ "$(gh release view <tag> --repo <repo> --json assets --jq '.assets|length' 2>/dev/null)" -gt 0 ]; do sleep 60; done
gh run list --repo <repo> --workflow <build.workflow> -L 1 --json status,conclusion
```

- **Build failed** → stop and report. Never publish a failed build.
- **Release command exited before the build finished** → the tag is already
  pushed and only publishing is pending. Keep waiting, then continue with
  step 9.
- **A release-only build step failed** (a step that debug builds and tests
  never run): fix it on the release branch, then move the tag onto the fix so
  CI rebuilds the fixed commit. Re-running the same tag rebuilds the broken
  one.

  ```bash
  git push origin :refs/tags/<tag>                       # safe only while nothing is published
  git tag -f <tag> <fix-sha> && git push origin <tag>
  ```

## Step 9 — Publish and verify

If `publish.command` is set, run it with `{tag}` filled in.

Verify what the config describes:

```bash
# Public releases repo, if publish.releasesRepo is set
gh release view <tag> --repo <publish.releasesRepo> --json assets,publishedAt \
   --jq '{published: .publishedAt, assets: [.assets[].name]}'

# Update feed, if publish.appcastURL is set (the query string defeats caches)
curl -s "<publish.appcastURL>?cb=$RANDOM" -H "Cache-Control: no-cache" | grep -c "<version>"
```

A feed count of 0 right after publishing is usually CDN cache lag. Confirm the
assets exist on the release first, then retry the feed after a minute before
calling it a failure.

## Step 10 — Brief

Report, concisely:

- **Shipped:** `<tag>` (was `<previous>`).
- **What's new:** the published notes.
- **Downloads:** the asset URLs.
- **Update feed:** updated or not applicable.
- **Warnings:** any preflight ⚠️ items still open.

Mention `/release dashboard` for tracking uptake.

## Failure handling

- **Preflight blocker** → never proceed. Report what is red.
- **User declines the gate** → stop and leave the tree as found. If the notes
  were already written, `git checkout -- <notes.file>`.
- **Release command fails before pushing** → nothing shipped. Report its
  error.
- **Build fails after the tag is pushed** → the tag exists with no assets. Do
  not publish. Offer to re-run the workflow or re-point the tag (step 8).
