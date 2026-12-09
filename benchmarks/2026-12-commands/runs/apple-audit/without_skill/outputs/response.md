Found 12 problems in the 2 Swift files under `work/Sources/Sync` (43 lines): 5 crash risks, 1 deprecated API, 2 concurrency problems and 4 other code-quality issues. I read every line by hand. I didn't compile anything because there's no Package.swift or Xcode project to build against.

## Crash risks

| # | File:Line | Problem | Fix |
|---|-----------|---------|-----|
| 1 | `Loader.swift:8` | `bundle.url(forResource: "Settings", withExtension: "plist")!` crashes if the resource is missing: wrong target membership, a renamed file, or the wrong bundle passed in. | Use `guard let`, then throw or return a typed error. |
| 2 | `Loader.swift:9` | `try! Data(contentsOf: url)` crashes on any read error. | Make `settings()` `throws` and use `try`. |
| 3 | `Loader.swift:10-11` | `try?` throws away the parse error, and `plist as! [String: Any]` then crashes in two cases: when parsing failed (nil), or when the plist root isn't a dictionary (an array, say). | `guard let dict = try PropertyListSerialization.propertyList(...) as? [String: Any] else { throw ... }`. A `Decodable` struct with `PropertyListDecoder` is better still. |
| 4 | `SyncEngine.swift:19` | `NSKeyedUnarchiver.unarchiveObject(with:)` raises an Objective-C exception on a malformed archive. Swift can't catch that, so it crashes even inside `do/catch`. | See #6. |
| 5 | `SyncEngine.swift:24` | `fatalError("not implemented")` in `conflictPolicy()` crashes the app on any call. Nothing in these two files calls it, but it's internal, so any code in the module can. | Implement it, or remove it until it's needed. A placeholder that crashes shouldn't ship. |

## Deprecated / insecure API

| # | File:Line | Problem | Fix |
|---|-----------|---------|-----|
| 6 | `SyncEngine.swift:19` | `NSKeyedUnarchiver.unarchiveObject(with:)` has been deprecated since macOS 10.14 / iOS 12. It doesn't use secure coding, so it will decode whatever class the archive names, which opens it to object-substitution attacks. | `try NSKeyedUnarchiver.unarchivedObject(ofClass: NSData.self, from: data)`. It throws and enforces secure coding. For plain Swift values, `Codable` with `PropertyListEncoder` or `JSONEncoder` avoids keyed archiving altogether. |

## Concurrency (these become errors under Swift 6 strict concurrency)

| # | File:Line | Problem | Fix |
|---|-----------|---------|-----|
| 7 | `SyncEngine.swift:3-4` | `SyncEngine` is an `ObservableObject` with a `@Published` property, but it isn't main-actor isolated and isn't `Sendable`. SwiftUI expects `@Published` changes on the main thread, and nothing here guarantees that. | Mark the class `@MainActor`. On a macOS 14+ / iOS 17+ target, `@Observable` is the modern replacement for `ObservableObject`/`@Published`. |
| 8 | `SyncEngine.swift:8-10` | `DispatchQueue.main.async { self.lastRun = Date() }` inside an `async` function mixes GCD with structured concurrency. It also captures non-Sendable `self` in a `@Sendable` closure, which is a Swift 6 error. The update is fire-and-forget, so callers of `await run()` can't rely on `lastRun` being set when it returns. | With `@MainActor` on the class, write `lastRun = Date()` directly. Otherwise use `await MainActor.run { ... }`. |

## Other code-quality problems

| # | File:Line | Problem | Fix |
|---|-----------|---------|-----|
| 9 | `SyncEngine.swift:11-13` | The empty `catch {}` swallows every save error: no log, no retry, nothing reaches the caller. | Make `run()` `throws`, or at least log through `Logger` (os) and publish an error state. |
| 10 | `SyncEngine.swift:8-13` | `lastRun` is updated before the save is tried, so a failed save still records a successful run. | Set `lastRun` only after `save` succeeds. |
| 11 | `SyncEngine.swift:18-21` | `save(_:)` saves nothing. It ignores `items`, unarchives an empty `Data()` and throws the result away (`_ = data`). The function doesn't do what its name says, and the `throws` never fires, which also hides #9 in testing. | Write the real persistence, or delete the stub. |
| 12 | `SyncEngine.swift:3-4`, `:6` | The class and `run()` are `public` but `lastRun` is internal, so code outside the module can't read the state it's meant to observe. Neither the public type nor the public method has a doc comment. | Use `public private(set) var lastRun`, and add `///` docs to the public API. |

Minor (no action required):
- `Loader.swift:15`: `!values.isEmpty &&` is redundant, because a present `token` already means the dictionary isn't empty. An empty string `""` also counts as configured. If that's wrong, check `!(token ?? "").isEmpty`.
- `Loader.swift:7`: returning `[String: Any]` gives up type safety, and the value isn't `Sendable`, so it can't cross actor boundaries. A `Decodable` settings struct fixes both, along with #3.

## What to fix first
1. #1–#3 in `Loader.settings()`. Any problem with the bundled plist crashes the app.
2. #4/#6. Replace the deprecated unarchiver. It's a crash and a security problem in one call.
3. #7/#8. Make `SyncEngine` `@MainActor`. Without that it won't build under Swift 6 language mode, and today it can publish off the main thread.
4. #9–#11. `run()` reports success whatever happens, and `save` is a stub.
