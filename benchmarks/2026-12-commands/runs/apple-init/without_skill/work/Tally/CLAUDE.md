# Tally

Project notes for agent sessions. Facts below were read from the code on 2026-12-08.
Anything under "Open questions" is still undecided. Do not act on a guess there: ask the owner.

## What it is

A macOS menu bar counter. It shows a number in a `MenuBarExtra` menu, and an "Add one" button increments it.

## Layout

| Path | Contents |
|------|----------|
| `Package.swift` | SwiftPM, tools 6.0 (Swift 6 language mode), `platforms: [.macOS(.v14)]`, one executable target `Tally`, one test target `TallyTests`. No dependencies. |
| `Sources/Tally/TallyApp.swift` | `@main` SwiftUI `App` with a `MenuBarExtra("Tally", systemImage: "number")`, menu style. Owns the store as `@State`. |
| `Sources/Tally/CounterStore.swift` | `@Observable final class CounterStore`: `count` (private(set)) and `increment()`. Held in memory only. |
| `Tests/TallyTests/CounterStoreTests.swift` | One XCTest case for `increment()`. Uses `@testable import Tally`. |
| `Tally.entitlements` | `com.apple.security.app-sandbox = false`. Nothing references this file (see below). |

## Build and test

```sh
swift build
swift test
swift run Tally
```

Verified 2026-12-08 with Apple Swift 6.4.2 on macOS 27.2: build clean, 1 XCTest test passes, 0 Swift Testing tests.
Running `swift run` writes `.build/` into the repo. There is no `.gitignore` yet, so do not commit it.

## Things the code does not do yet (facts, not plans)

- **No app bundle.** SwiftPM builds a bare executable. There is no Info.plist, bundle ID, icon, version, or Xcode project.
- **No `LSUIElement`.** Run as a bare executable, the app also shows a Dock icon and an app menu alongside the menu bar item.
- **Entitlements not applied.** SwiftPM does not sign with `Tally.entitlements`. The file only takes effect once a build or codesign step uses it. Sandbox off means the app cannot go on the Mac App Store as it is.
- **Count not persisted.** It resets to 0 every time the app launches. No reset or decrement.
- **No Quit item.** A menu-only app with no Dock icon would have no way to quit except Activity Monitor or `kill`.
- **Concurrency.** `CounterStore` is not `@MainActor`. It compiles because it is only touched from the main-actor `App` and a synchronous test.
- **Git.** On `master`, no commits yet.

## Open questions (owner to answer, then move the answer up into this file)

1. Distribution: Developer ID + notarized DMG, Mac App Store, or personal use only? This decides the sandbox entitlement, signing setup, and whether we need an Xcode project or a packaging script.
2. Packaging: keep pure SwiftPM and add a script that builds the `.app` (Info.plist with `LSUIElement`, codesign with the entitlements), or move to an Xcode project?
3. Persistence: should the count survive relaunch? If so, is UserDefaults enough, or will there be several counters or a history?
4. Scope: one counter, or several named ones? Do you want reset, decrement, a keyboard shortcut, the count shown in the menu bar title, or launch at login?
5. Tests: your global rule is Swift Testing only, but the existing test is XCTest. Should it be migrated? Is macOS 14 the real minimum, or can it be raised to 15 like your other apps?
