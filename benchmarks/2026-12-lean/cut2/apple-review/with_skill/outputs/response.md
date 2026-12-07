Review of `work/TimerStore.swift`. Not shippable: fix P0 and P1 first.

No `.skill-context/apple.md` exists, so I reviewed against the skill's default rules. Ran `audit.py` (15 findings) and `swiftc -typecheck -swift-version 6`. I could not build the app or a test target: there is no project, only this file. There is no test file for it either.

P0 (crash, data loss, won't ship)
  - TimerStore.swift:34 `let data = try! JSONEncoder().encode(["lastDuration": remaining])` → `try!` crashes the app on failure. Throw from `save()` or handle and log the error. Note that this also hides the bug below.
  - TimerStore.swift:11 `URL(string: "file:///System/Library/Sounds/Glass.aiff")!` → force unwrap. Use `URL(fileURLWithPath: "/System/Library/Sounds/Glass.aiff")`, which returns a non-optional. `soundURL` is also never used, so delete it.

P1 (wrong behaviour, race, missing test for business logic)
  - TimerStore.swift:33-36 `save()` writes the JSON blob to key `"state"`, but `init()` (line 14) reads `defaults.integer(forKey: "lastDuration")`. The saved value is never read back, so persistence is silently broken. Pick one key and one format (store the Int directly under `"lastDuration"`, no JSON needed). It also saves `remaining` (seconds left), not the chosen duration that the key name implies.
  - TimerStore.swift:20-22 `Timer.scheduledTimer(...) { _ in self.tick() }` → the closure captures `self` strongly. The run loop retains the timer, which retains `self`, so a running `TimerStore` never deallocates. Swift 6 mode also flags it (`capture of 'self' with non-Sendable type 'TimerStore' in a '@Sendable' closure`). Use `[weak self]`, and make the type `@MainActor`.
  - TimerStore.swift:17-23 `start(minutes:)` does not invalidate the existing `timer`. Calling it twice leaves two timers running, and `remaining` drops by 2 per second. Call `timer?.invalidate()` first.
  - TimerStore.swift:26-30 `tick()` tests `remaining == 0`. With `minutes <= 0`, `remaining` starts at 0 or negative, goes negative and never hits 0, so the timer runs forever. Use `<= 0`, and reject or clamp non-positive input in `start`.
  - TimerStore.swift:38-46 `notifyWhenDone()` does not do what its name says. It requests notification authorisation, never schedules a notification, and then sets `isRunning = false`, which stops the UI state while the timer keeps ticking. It also ignores the authorisation result. Schedule a `UNNotificationRequest` with a `UNTimeIntervalNotificationTrigger` (and the sound), or remove the method.
  - TimerStore.swift:42 `catch {}` → the error is swallowed. Log it or propagate it.
  - TimerStore.swift:43 `DispatchQueue.main.async { self.isRunning = false }` → GCD inside async code, with a non-Sendable capture. With the class `@MainActor` the hop is unnecessary.
  - TimerStore.swift:48-51 `reset()` sets `remaining = 1500` but leaves the timer running. It does not invalidate `timer`, so the next `tick()` continues from 1499 while `isRunning` is false. Invalidate the timer. The `1500` is a magic number that duplicates a default duration, so give it a named constant.
  - No tests. This is business logic (countdown, expiry, persistence) with no test file. Add Swift Testing tests, and inject the clock or timer and the `UserDefaults` suite so they can run without waiting a real second.

P2 (rule broken)
  - TimerStore.swift:5-7 `ObservableObject` / `@Published` (Rule 4) → migrate to `@Observable` on a `@MainActor` class. Views then switch from `@StateObject`/`@ObservedObject` to `@State`/plain properties.
  - TimerStore.swift:5,6,7,13,17,33,38,48 → undocumented public API: the class, both properties, `init`, `start`, `save`, `notifyWhenDone` and `reset`. Add doc comments.
  - TimerStore.swift:10 `UserDefaults.standard` hard-wired → inject it (needed for the tests above).
  - TimerStore.swift:6-7 `public var` → `remaining` and `isRunning` are mutable by any caller. Use `public private(set)`.
  - TimerStore.swift:25 `func tick()` is internal and unused outside the class, so make it `private` (or keep it internal only if tests call it directly).

P3 (style)
  - `remaining` is in seconds but `start` takes minutes. Rename or document the unit (`remainingSeconds`).

Verdict: fix P0-P1 first. The persistence key mismatch (line 34 vs 14) and the leaked, stackable timers are the bugs users would hit.
