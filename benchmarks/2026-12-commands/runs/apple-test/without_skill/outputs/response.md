Converted `work/Pricing/Tests/PricingTests/PricingTests.swift` to Swift Testing and added coverage. `swift test` is green: 9 tests (19 cases with arguments), with 3 known issues. Those known issues are two real bugs in `Pricing.swift`, and I need you to decide which way to fix them (questions at the bottom).

## What changed

- `import XCTest` became `import Testing`. The `XCTestCase` class became a `@Suite struct`, and the implicitly unwrapped `var pricer: Pricer!` plus `setUp()` became a `let` property. Swift Testing creates a fresh instance for every test, so the isolation is the same.
- The 3 existing tests are kept with the same meaning, using `#expect` in place of `XCTAssertEqual`.
- No source files were changed. The test file is the only file I edited.

## New coverage

- **Tier boundaries** (parameterised): 1, 9, 10, 11, 99, 101, 10,000. The old tests never checked either side of a boundary.
- **Totals in every tier**: 1, 9, 99, 101 items at 250¢.
- **Free item** (`unitCents: 0`) totals 0 in every tier.
- **Invalid quantity**: 0, -1 and `Int.min` each throw `PricingError.invalidQuantity`. This error path had no test before.
- **Two contract tests, wrapped in `withKnownIssue`:** each one checks what the doc comment promises, and the code currently does something else.

## Bugs found (the 3 known issues)

1. **An order of exactly 100 gets 10% off, not 20%.** The doc comment says "20% for 100 or more", but the code checks `quantity > 100`. So 100 items at 250¢ come to 22,500¢ when the doc promises 20,000¢. The old test only checked 150, so it never hit this.
2. **Rounding goes the wrong way.** The doc says the total is "rounded down to the cent". The code works out the discount with integer division, which rounds the *discount* down and so rounds the *total* up. Example: 15 items at 1¢ is 13.5¢ after 10% off. The doc says that should be 13¢; the code returns 14¢. The customer pays up to 1¢ more than documented.

`withKnownIssue` keeps the suite green and records each bug. Once a bug is fixed, its block records "known issue was not recorded" and fails. That reminds you to remove the wrapper, so the test can't silently go stale.

## Not covered, on purpose

- **Overflow:** `unitCents * quantity` traps at runtime on very large inputs. Nothing defines what should happen there: throw, clamp, or treat it as a precondition. So I didn't write a test that would make one of those choices for you.
- **Negative `unitCents`** is accepted without a check and produces negative totals. Same reason: the intended behaviour isn't defined.

## Questions before anything gets fixed

1. 100 items: is the doc right (20% at 100 or more, so change to `>= 100`), or the code (20% only above 100, so fix the doc)? Changing the code changes what customers are charged at exactly 100 items.
2. Rounding: should the total round down to the cent, as documented (customer-favourable), or is the current behaviour intended (shop-favourable) and the doc wrong?
3. Overflow and negative prices: should `total` throw new `PricingError` cases for these (for example `invalidPrice` or `overflow`), or are they caller preconditions? Once you choose, I'll add tests for them.

When you answer 1 and 2, I'll fix the code or the docs and remove the matching `withKnownIssue` wrappers.
