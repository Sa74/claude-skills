The XCTest file is now Swift Testing, and the new tests turned up two places where `Pricer` doesn't do what its doc comments say. Both are recorded with `withKnownIssue`, so the suite passes while the bugs stay visible. I didn't touch `Pricing.swift`, because changing what customers are charged is your call (see the questions at the end).

## Files

`work/Pricing/Tests/PricingTests/PricingTests.swift` was rewritten in place, and there's a copy at `outputs/PricingTests.swift`. It has 1 `@Suite`, 8 `@Test` functions and 24 cases:

| Test | Cases | Covers |
|---|---|---|
| Discount tier for a quantity | 8 (parameterized) | 1, 9 → 0%; 10, 11, 99 → 10%; 101, 150, 10 000 → 20%. Was: only 10 and 150 |
| Exactly 100 items gets the 20% tier | 1, known issue | The 100 boundary (see bug 1) |
| Total after discount, in cents | 7 (parameterized) | 1, 3, 9, 10, 99, 101, 150. Was: only 3 and 10 |
| A quantity of 10 costs no more than 9 | 1 | The total doesn't go up when the first discount starts |
| A free item totals zero at every tier | 3 | `unitCents: 0` |
| Total is rounded down to the cent | 1, known issue | Rounding (see bug 2) |
| Zero or negative quantity throws `invalidQuantity` | 3 (0, -1, `Int.min`) | The error path. Was: never tested |
| Gross overflow traps instead of throwing | 1 (exit test) | Records the current crash (see bug 3) |

Migration details:
- The implicitly unwrapped `var pricer: Pricer!` and `setUp()` are replaced by a `let` property on a struct suite. Each test gets a fresh instance, and the force unwrap is gone.
- `XCTAssertEqual` became `#expect(==)`.
- The error path uses `#expect(throws: PricingError.invalidQuantity)`.

## Run

`swift test` in `work/Pricing` (Swift 6.4.2):

```
Test run with 8 tests in 1 suite passed after 0.067 seconds with 2 known issues.
Executed 0 tests  (XCTest: none left)
```

To check the tests can fail, I changed `quantity >= 10` to `quantity > 10`. Three tests failed: the tier table, the totals table and the "10 costs no more than 9" check. I then restored the source and the suite passed again.

## Bugs found

1. **Exactly 100 items gets the wrong discount.** The doc says 20% for "100 or more", but the code checks `quantity > 100`, so 100 items get 10%. A buyer of 100 pays 22 500 instead of 20 000 cents.
2. **The total rounds up, not down.** `gross * percent / 100` truncates the *discount*, which pushes the total up. For example, 15 items at 1¢ cost 13.5¢ after the discount: the doc says 13 and the code returns 14.
3. **Large orders crash the app.** `unitCents * quantity` overflows for large inputs and kills the process. The 250¢ case in the test traps at `quantity: Int.max / 100`. That breaks the no-crash-on-real-input rule. The fix is `multipliedReportingOverflow` plus a new `PricingError` case, which adds a case to a public enum. The exit test records today's crash and will fail once the fix lands, which is the signal to change it to `#expect(throws:)`.

When bugs 1 and 2 are fixed, their `withKnownIssue` wrappers will report "known issue did not occur" and fail. That's your prompt to remove them.

## Still untested
- **Negative `unitCents`.** The initializer accepts it, but nothing says whether it should, so there's no expected answer to test.
- **Totals near `Int.max` that don't overflow.** Testing these is only meaningful once bug 3 has a decided behaviour.

## Questions before I change `Pricing.swift`
1. Is the doc right about the boundary (100 items get 20%)? My proposal: yes, change `> 100` to `>= 100`.
2. Should the total round down (doc) or the discount round down (code)? My proposal: follow the doc and compute `gross * (100 - percent) / 100`. This lowers some totals by 1¢.
3. Should overflow throw a new `PricingError.amountTooLarge`? My proposal: yes. Adding a case to a public enum breaks any exhaustive `switch` in callers.

If you answer yes to all three, I'll make the three source changes, swap the known-issue and exit-test cases for plain expectations, and rerun the suite.
