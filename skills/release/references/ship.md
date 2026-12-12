# ship: steps 6 to 10

Read after steps 1 to 5 in SKILL.md. Paths to scripts are in this skill's
`scripts/` directory.

## 6. Write and push the notes

Put the approved block at the top of the entries in `notes.file`, under
`## <tag>`, below any comment header. Then:

```bash
git add <notes.file> && git commit -m "<notes.commitMessage with {tag}>" && git push origin <releaseBranch>
```

## 7. Release

`release.command` set: run it with `{level}`, `{version}`, `{tag}` filled in
(on macOS prefix long runs with `caffeinate -dimsu`). Empty: run
`version.bump`, then `git commit -am "chore: bump version to <version>"`,
`git tag <tag>`, `git push --atomic origin <releaseBranch> <tag>`; with no
`build.workflow`, also `gh release create <tag> --notes-file <block>`.

## 8. Wait for the build, and handle a failure

Run `wait_release.py <tag>` once. It blocks until assets exist or the run
fails; do not poll yourself.

- `ready` → step 9.
- `failed` with `known` set → do what its `action` says, without asking:
  - `rerun-failed`: `gh run rerun <run> --failed --repo <repo>`, then
    `wait_release.py <tag>` again. At most once per release; a second failure
    is a real failure.
  - `rerun`: `gh run rerun <run> --repo <repo>`, then wait again, once.
  - `fix-and-retag`: stop. Report the cause and the fix from `note`. Moving
    the tag is the user's call, and only while nothing is published.
  - `stop`: stop and report.
- `failed` with `known: null` → stop. Report the cause from `logTail` in one
  line. Never re-run a failure you can't name; never publish a failed build.
  After the user confirms what it was, offer to add it to `knownFailures`
  (name, a regex over the log, action, note) so next time it is handled.
- `timeout` → report the run's state; the tag is pushed, only publishing is
  pending.

## 9. Publish and verify

Run `publish.command` with `{tag}` if set. Then `verify_release.py <tag>`,
which retries the feed once when the release is fresh (cache lag).

## 10. Brief

- **Shipped:** `<tag>` (was `<previous>`)
- **What's new:** the published notes
- **Downloads:** asset URLs from `wait_release.py`
- **Update feed:** from `verify_release.py`
- **Handled:** any known failure that was re-run, by name
- **Warnings:** open ⚠ items

Mention `/release dashboard` for uptake.

## When something fails

- Preflight ✗ → never continue.
- The user declines the gate → leave the tree as found
  (`git checkout -- <notes.file>` if written).
- The release command fails before pushing → nothing shipped; report its error.
- The build fails after the tag is pushed → the tag has no assets; don't
  publish. Step 8 says what to do.
