# test

Tests for a type or feature, in Swift Testing. For a pattern you are unsure
of, `grep -n` it in `references/09-testing-strategy.md` (or
`references/indie-macos/testing.md` for an indie macOS app) and read that
section only.

## Steps

1. **Decide what matters** (Principle 6): business logic, integration
   points, edge cases that lose data or crash. Not view bodies, not Apple's
   frameworks.
2. **Write the tests** with `import Testing`: `@Suite`, `@Test` with a
   readable name, `#expect`, `#require` for preconditions, parameterized
   `arguments:` for input tables, traits (`.tags`, `.timeLimit`) where useful.
   Dependencies come in through protocols.
3. **Migrating XCTest:** convert one file at a time; `XCTAssertEqual(a, b)`
   becomes `#expect(a == b)`, `setUp` becomes `init`, `tearDown` becomes
   `deinit`. Keep XCUITest for UI automation.
4. **Run them.** Report the command and the result. A test that has never
   failed proves nothing: break the code once to see it fail, then restore it.

## Output

Test files written, cases per file, the run result, and what is still
untested and why.
