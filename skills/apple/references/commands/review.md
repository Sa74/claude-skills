# review

Review a diff, a file or a module against the rules. Report; change nothing
unless asked.

## Steps

1. **Get the change:** `git diff` (or the named file or range). Read the
   surrounding code, not just the lines changed.
2. **Run `audit`** on the changed files and take its findings as input.
   The script is a floor, not the review: a clean rule only means the
   pattern it greps for is absent. Read the code anyway.
3. **Build everything that ships with it**: the app and the test target
   (`build-for-testing`). A green app build can hide tests that don't
   compile.
4. **Read for what a scan can't see:** wrong architecture layer, a
   protocol with one conformer, duplicated logic (Rule 7), a retain cycle in
   a closure that outlives its caller, data races under Swift 6 strict
   concurrency, missing tests for business logic, a decision that conflicts
   with the context file, platform gaps (`#if os` in domain code, Reduce
   Motion, Dynamic Type, accessibility labels).
5. **Rank every finding.** Quote the line. No finding without evidence.

## Output

```
P0 (crash, data loss, security, won't ship)
  - file:line — <what> → <fix>
P1 (wrong behaviour, race, missing test for business logic)
P2 (rule broken: deprecated API, force unwrap, no doc comment)
P3 (style, naming)
Verdict: <ship | fix P0–P1 first>
```
