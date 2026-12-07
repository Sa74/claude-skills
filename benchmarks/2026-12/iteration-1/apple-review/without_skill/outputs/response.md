# Review of `work/TimerStore.swift`

Problems, most serious first. Line numbers refer to the file as given.

## Bugs

1. **Start can leak timers and double-tick (L17-23).** `start(minutes:)` never invalidates an existing `timer`. Calling it while running leaves the old timer firing, so the countdown runs at 2x or more. The old timer is also leaked, because the run loop retains it.

2. **Retain cycle (L20-21).** The timer closure captures `self` strongly, and the run loop retains the timer. A `TimerStore` that is running is never deallocated. There is no `deinit` that invalidates the timer. Use `[weak self]`.

3. **Countdown never stops reliably (L25-31).** The check is `remaining == 0`. If `remaining` starts at 0 or below (`start(minutes: 0)`, a negative value, or the `init` value of 0 followed by a stray `tick()`), it goes negative and the timer runs forever. Use `<= 0` and clamp the input. Also, `timer` is not set to `nil` after `invalidate()`.

4. **Timer drifts and does not survive sleep or background (L20).** Decrementing a counter once per fire accumulates drift. The timer is also added in the default run-loop mode, so it pauses during scroll or menu tracking (it needs `.common`). Store an end `Date` and compute `remaining` from it on each tick.

5. **`save()` writes the wrong data (L33-36).** It encodes `["lastDuration": remaining]` to JSON `Data` and stores it under the key `"state"`. `init` reads `defaults.integer(forKey: "lastDuration")`. The key names do not match, and `integer(forKey:)` cannot read a `Data` blob. Save/restore therefore never round-trips, and `lastDuration` is always 0. The value saved is also the remaining seconds, not the duration. `init` also treats the value as seconds, while `start` takes minutes, so the units are inconsistent.

6. **`try!` crashes the app on failure (L34).** Encoding a `[String: Int]` practically never fails, but force-try is still banned in production code. The encoding is also pointless: `defaults.set(remaining, forKey:)` does the job.

7. **`notifyWhenDone()` does not notify (L38-46).** It only requests authorization, and the denied or failed result is silently swallowed by `catch {}`. It never schedules a `UNNotificationRequest` and never plays `soundURL`. Its name says it waits and notifies, but it does neither. It then sets `isRunning = false` immediately, which stops the UI state while the timer is still running. That leaves `isRunning == false` with the timer still ticking, and `tick()` keeps changing `remaining`.

8. **Hardcoded reset value (L48-51).** `reset()` sets `remaining = 1500` and ignores `lastDuration` and any previously chosen duration. It also does not invalidate the timer, so the timer keeps running with `isRunning == false`. This is a real bug: after `reset()`, the countdown continues and hits `tick()` with the state out of sync.

## Concurrency and architecture (Swift 6 / modern style)

9. **No actor isolation (L5).** `TimerStore` is an `ObservableObject` with `@Published` state that is mutated from a timer callback, a `DispatchQueue.main.async` block and an async function. Nothing is `@MainActor`. Under Swift 6 strict concurrency this produces data-race errors (the `self` capture in the `@Sendable` closure at L43 is one). Mark the class `@MainActor`. Then the `DispatchQueue.main.async` at L43 is unnecessary and should go.

10. **Prefer `@Observable` for new code (macOS 14+ / iOS 17+).** `ObservableObject` plus Combine is the older pattern. This is a recommendation, not a defect.

11. **Public type, internal `tick()` (L5, L25).** The class is `public` but `tick()` is internal, and the stored properties `remaining` and `isRunning` are `public var`, so any client can corrupt state. Use `public private(set)`. Mark `tick()` `private`. The class is not `Sendable` and not `final`-restricted in any way that helps its public API. There are no doc comments on the public API.

12. **`UserDefaults.standard` hardcoded (L10).** Inject the `UserDefaults` instance (and the clock) so the type can be tested. As written, `tick()` and the persistence cannot be unit tested without real time or shared global state.

## Minor

13. **`URL(string:)!` for a file path (L11).** Use `URL(fileURLWithPath: "/System/Library/Sounds/Glass.aiff")`. The force unwrap is avoidable. The property is also unused anywhere in the file (dead code), and it is a system sound path that is macOS-only, so it will not exist on iOS.

14. **Magic strings and numbers.** `"lastDuration"`, `"state"` and `1500` should be constants.

15. **Unused `import Combine`?** It is needed for `ObservableObject`/`@Published`, so it is fine today, but it goes away if you move to `@Observable`.

## Suggested direction

- `@MainActor` and `@Observable`, or at least `@MainActor final class ... : ObservableObject`.
- Keep an end `Date`; schedule the timer with `.common` mode and `[weak self]`; invalidate and nil the timer in `start`, `reset`, completion and `deinit`.
- One persistence key, one type: store the chosen duration as an `Int` in seconds.
- Make `notifyWhenDone()` schedule a real `UNNotificationRequest` (with sound) for the end date, and handle the authorization error and the denied case explicitly.

I did not compile or run this. The findings come from reading the code.
