# build

Write a feature, production quality on the first pass.

## Steps

1. **Read the context file** and, for an indie macOS app,
   `references/indie-macos.md`.
2. **Find the gaps.** Ask the 3–5 questions that change the design, in one
   batch, before writing code (Rule 1). If it is clear, state the approach in
   two lines and go.
3. **Look up only what you are unsure of.** The deep references are long:
   `grep -n` the API or topic in `references/`, then read that section alone
   (offset and limit), never a whole file. Most features need none.
4. **Write the code** to the standard: private by default, typed errors, no
   force unwraps or `try!`, no TODOs, `@Observable`, async/await, doc
   comments on every public API.
5. **Write the tests** with `test` (references/commands/test.md): at least
   one per new type.
6. **Build it.** Run the build and the tests (`swift build`, `swift test`,
   or `xcodebuild … build test`). Fix what fails. Never report "should
   compile".
7. **Run `audit`** on the changed files.

## Output

Files changed, what each does in one line, the build and test result
(command and pass count), and any decision that needs recording.
