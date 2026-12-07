# modernize

Replace deprecated and outdated APIs in the target with their current
versions.

## Steps

1. **Find candidates:** the deprecated-to-modern map in SKILL.md Rule
   4, plus `ObservableObject`/`@Published`, completion-handler APIs with an
   async version, `DispatchQueue` inside async code, Combine pipelines on
   `$property` (they stop working under `@Observable`: rewrite a debounce as
   a cancellable `Task` with `Task.sleep`, never a subject fed from
   `didSet`), XCTest in new tests, and
   anything the compiler marks deprecated (build and read the warnings).
2. **Check availability** against the minimum OS in the context file. A
   replacement newer than the deployment target gets an `#available` guard
   or is left, with the reason.
3. **Raising the minimum OS is the user's call.** If the migration needs it,
   change nothing yet. Reply once with the question and the complete plan
   (each file, what changes, which users are dropped), so a "yes" can be
   carried out without exploring again. Keep the plan in your reply; on the
   yes, apply it directly.
4. **Change everything, then build once.** Build again only after a fix.
5. **Run the tests** once at the end. If the test target was already
   broken, say so and show it fails the same way before your change.

## Output

```
| File:line | Was | Now | Why |
|---|---|---|---|
Left as is: <item> — <reason (deployment target, no replacement)>
Build: <result>. Tests: <result>.
```
