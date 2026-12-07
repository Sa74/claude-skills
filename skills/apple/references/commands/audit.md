# audit

Mechanical checks you can prove with a command. Run them on the path given
(default: the files changed in `git diff`, else all `*.swift`). Report every
hit with file and line; never report a pass you did not run.

## Checks

| # | Rule | Find |
|---|---|---|
| 1 | No force unwrap (Rule 6) | `[A-Za-z0-9_)\]]!` used as unwrap, excluding `!=` and boolean `!x`; read each hit before counting it |
| 2 | No `try!` / `as!` (Rule 6) | `try!`, `as!` |
| 3 | No `fatalError` placeholders (Rule 5) | `fatalError("not implemented` and `TODO`, `FIXME` |
| 4 | Modern observation (Rule 4) | `ObservableObject`, `@Published`, `@StateObject`, `@ObservedObject` in new code |
| 5 | Deprecated APIs (Rule 4) | each left side of the Rule 4 map: `UIWebView`, `UIAlertView`, `ALAssetsLibrary`, `SMJobBless`, `altool`, `unarchiveObject(`… |
| 6 | No GCD in async code | `DispatchQueue` inside a function marked `async` or a `Task {}` |
| 7 | Swift Testing for new tests | `import XCTest` in test files without `XCUIApplication` |
| 8 | Public API documented | `public`/`open` declarations without a `///` line above |
| 9 | No empty catch | `catch {}` or `catch { }` |
| 10 | No platform branches in domain code | `#if os(` under Domain/ or Core/ modules |
| 11 | Compiler warnings | build once and list deprecation and concurrency warnings |

## Output

```
Audit: 11 checks on <n> files
FAIL 1 force unwrap: Sources/App/Health.swift:42 `quantityType(forIdentifier: .heartRate)!`
pass 2 try!/as!
...
```
