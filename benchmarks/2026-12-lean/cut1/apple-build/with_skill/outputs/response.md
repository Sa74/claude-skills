The `MenuTimer` model layer is built in `outputs/MenuTimer`: a Swift 6 package for macOS 15 with a `MenuTimer` library target and a `MenuTimerTests` test target. `swift build` is clean with no warnings, and `swift test` passes all 14 tests in 2 suites. I ran the skill's `audit.py` and it reports 0 findings after I added four missing doc comments.

I didn't ask questions because the brief was clear enough to proceed. The default duration, duration range, and tick rate below are my picks, not from the brief, so say if you want different ones.

**What it does**
- **`CountdownTimer`** is the `@MainActor @Observable` view model. It has `start(minutes:)`, `pause()`, `resume()` and `reset()`, plus observable `state` (idle, running, paused, finished), `remaining` and `remainingSeconds`.
- **Drift-free time:** it computes remaining time from a deadline on a monotonic clock, so it stays correct across system sleep and delayed ticks. Pausing stores the time left, so time spent paused doesn't count.
- **Persistence:** `start(minutes:)` saves the duration through `DurationStore`, backed by `UserDefaults` in production. It is restored at launch; first launch defaults to 25 minutes (my choice). Out-of-range stored values are ignored.
- **Notification:** when the countdown reaches zero, `TimerNotifier` posts "Time's up". The production notifier is `SystemTimerNotifier` (`UNUserNotificationCenter`). Authorization is requested on the first `start`. A posting failure is surfaced in `notificationError` and the timer still finishes.
- **Validation:** `start` accepts 1 to 1440 minutes and throws `CountdownTimerError.invalidDuration` otherwise, leaving state and the saved value untouched.

**Tests** cover the default and restored duration, persistence, invalid input, running to zero with exactly one notification, pause and resume, reset, restarting a running countdown, a delayed tick, and notification failure. The tests use a fake clock whose `sleep` advances time instantly, so there are no real waits and the whole run takes under 0.1 s.

**Not covered:** `SystemTimerNotifier` is not unit-tested. `UNUserNotificationCenter.current()` traps in a process without an app bundle, so it needs a manual check from the real app once the UI exists.

**Decisions to record**
- Duration is whole minutes, 1 to 1440.
- The tick interval is 250 ms.
- `ContinuousClock` is the time source (it keeps counting during system sleep), injected so the tests can fake it.
- Notification permission is requested on the first start rather than at launch.

Files are in `outputs/MenuTimer`: `Package.swift`, `Sources/MenuTimer/CountdownTimer.swift`, `Sources/MenuTimer/Ports.swift`, and `Tests/MenuTimerTests/CountdownTimerTests.swift`.
