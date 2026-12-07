Review of `work/TimerStore.swift`. Verdict: fix P0 and P1 first. No `.skill-context/apple.md` exists, so I reviewed against the default rules. I ran the audit script (15 findings) and a `swiftc -typecheck -swift-version 6` pass on the single file, which gave one concurrency warning (P1 below). There is no app or test target here, so I did not run `build-for-testing`, and there are no tests to review.

```
P0 (crash, data loss, security, won't ship)
  - TimerStore.swift:34 — `let data = try! JSONEncoder().encode(["lastDuration": remaining])`
    → `try!` is a crash operator. Replace it with `do/catch` or make `save()` `throws`.
  - TimerStore.swift:34-35 — `save()` writes a JSON `Data` blob under key "state", but `init()` reads
    `defaults.integer(forKey: "lastDuration")` (line 14). The key and the type differ, so the
    saved value is never read back and persistence silently does nothing.
    → Use one key and one format. For a single Int, `defaults.set(remaining, forKey: "lastDuration")`
    is enough and needs no encoder, which also removes the `try!`.
  - TimerStore.swift:42 — `} catch {}` swallows the notification-authorization error. It is also
    wrong because `notifyWhenDone()` never schedules or posts a notification at all (see P1).
    → Handle or log the error, and implement the notification.

P1 (wrong behaviour, race, missing test for business logic)
  - TimerStore.swift:20-22 — `Timer.scheduledTimer ... { _ in self.tick() }`: the closure is `@Sendable`
    and captures non-Sendable `self` (the compiler warns under Swift 6). It also retains `self` strongly,
    and the timer holds the closure, so the store leaks while the timer runs.
    → Make the class `@MainActor`, capture `[weak self]`, and call `tick()` from a `@MainActor` hop.
  - TimerStore.swift:17-23 — `start(minutes:)` overwrites `timer` without invalidating the previous one.
    Calling it twice leaves two timers running and `remaining` drops 2 per second.
    → Call `timer?.invalidate()` first. `start(minutes:)` should also guard `minutes > 0`.
  - TimerStore.swift:26-30 — `if remaining == 0` is an equality check. If `remaining` is 0 or negative
    when `tick()` runs (for example `start(minutes: 0)`, or `init` restoring 0 and `start` not called),
    it decrements past 0, never matches, and the timer runs forever with negative values.
    → Use `remaining <= 0`, and clamp at 0.
  - TimerStore.swift:41-43 — `notifyWhenDone()` requests authorization and then only sets
    `isRunning = false`. It does not schedule a `UNNotificationRequest` and does not use `soundURL`.
    The name promises behaviour the code doesn't have. It also doesn't stop the timer, so `isRunning`
    flips while the timer keeps ticking.
    → Schedule a `UNNotificationRequest` with a `UNTimeIntervalNotificationTrigger` (or post one when
    `tick()` reaches 0), and invalidate the timer.
  - TimerStore.swift:43 — `DispatchQueue.main.async` inside an `async` function, mutating state on a
    non-isolated class. This is the GCD-in-async pattern, and it's a data race under strict concurrency.
    → With `@MainActor` on the class the hop is unnecessary; otherwise use `await MainActor.run`.
  - TimerStore.swift:47-50 — `reset()` hardcodes `remaining = 1500` and leaves `timer` running.
    It also ignores the persisted "lastDuration" that `init()` uses, and it doesn't invalidate the timer.
    → Invalidate the timer and reset to a named constant or the stored duration.
  - No tests exist for the countdown logic (`start`, `tick`, `reset`, persistence round-trip). This is
    business logic, so it needs Swift Testing coverage. `tick()` is `internal`, which makes it reachable
    with `@testable import`; inject a clock or timer so tests don't wait in real time.

P2 (rule broken: deprecated API, force unwrap, no doc comment)
  - TimerStore.swift:5-7 — `ObservableObject` / `@Published` → `@Observable` (Rule 4, no deprecated APIs).
    Mark the class `@MainActor @Observable` and drop `import Combine`.
  - TimerStore.swift:11 — `URL(string: "file:///System/Library/Sounds/Glass.aiff")!` is a force unwrap
    (Rule 6), and `soundURL` is never used (dead code). Delete it, or if you need the sound, use
    `URL(filePath:)` (no optional) or `UNNotificationSound`.
  - TimerStore.swift:5, 6, 7, 13, 17, 33, 38, 48 — public API with no doc comments (audit:
    `apple-undocumented-public`). Add `///` comments to the type, both properties, `init`, `start`,
    `save`, `notifyWhenDone` and `reset`.
  - TimerStore.swift:6-7 — `public var remaining` / `isRunning` are publicly writable, so callers can
    desync them from the timer. → `public private(set) var`.
  - TimerStore.swift:9-10 — `private let defaults = UserDefaults.standard` makes persistence
    untestable. → Inject `UserDefaults` through `init(defaults:)` (default `.standard`).
  - TimerStore.swift:13-15 — `"lastDuration"` is a magic string used in two places (and used
    inconsistently, see P0). → One private constant.

P3 (style, naming)
  - TimerStore.swift:16 — `remaining` and `minutes` use bare `Int`; the units (seconds vs minutes) are
    only visible in the `* 60`. → Name it `remainingSeconds` or use `Duration`.
  - TimerStore.swift:26 — `func tick()` is `internal` with no comment about why. Mark it `private`
    unless tests need it.
Verdict: fix P0–P1 first
```

Audit script summary: it failed 6 rules (`apple-force-unwrap`, `apple-try-as-bang`, `apple-observable-object`, `apple-gcd-in-async`, `apple-undocumented-public`, `apple-empty-catch`). Every hit above is confirmed by reading the code. The script cannot see the key mismatch, the timer leak and stacking, the `== 0` bug or the no-op notification; those came from reading.

I changed nothing in the file. Say the word and I'll apply the fixes.
