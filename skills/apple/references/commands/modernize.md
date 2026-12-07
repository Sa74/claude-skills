# modernize

Replace deprecated and outdated APIs in the target with their current
versions.

## Steps

1. **Find candidates:** the deprecated-to-modern map in Non-Negotiable Rule
   4, plus `ObservableObject`/`@Published`, completion-handler APIs with an
   async version, `DispatchQueue` inside async code, XCTest in new tests, and
   anything the compiler marks deprecated (build and read the warnings).
2. **Check availability** against the minimum OS in the context file. A
   replacement newer than the deployment target gets an `#available` guard
   or is left, with the reason.
3. **Change one pattern at a time** and build after each.
4. **Run the tests** after the last change.

## Output

```
| File:line | Was | Now | Why |
|---|---|---|---|
Left as is: <item> — <reason (deployment target, no replacement)>
Build: <result>. Tests: <result>.
```
