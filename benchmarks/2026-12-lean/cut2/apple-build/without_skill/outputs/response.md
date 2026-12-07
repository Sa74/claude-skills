The `MenuTimer` package is in `outputs/MenuTimer` (library `MenuTimer`, test target `MenuTimerTests`, macOS 15, Swift 6 language mode). `swift test` passes: 21 tests in 2 suites, no warnings I saw.

It has two layers:
- **`CountdownTimer`** is a pure state machine (idle, running, paused, finished). It takes the time as an argument and derives the remaining time from an absolute deadline, so ticks can't drift.
- **`TimerViewModel`** is `@MainActor @Observable`. It exposes `minutes`, `remaining`, `state`, `canStart`, `notificationError`, and `start()`, `pause()`, `resume()`, `reset()` and `tick()`.

Behaviour:
- **Last duration:** `start()` saves the minutes to `UserDefaults`, and the next launch restores them. The default is 25 minutes. A stored value that is negative, zero or NaN is ignored.
- **Notification:** at zero, the timer posts one "Time's up" local notification through `UNUserNotificationCenter`. It asks for permission the first time. If delivery fails or permission is denied, the error appears in `notificationError`.
- **Testability:** the store, notifier, clock and tick scheduler are all injected through protocols. The tests use fakes for all four, so they need no real time or notifications.

Things you might not expect:
- A zero or negative duration can't start.
- Calling `start()` while a countdown is running or paused does nothing; use `reset()` first.
- I have not tried the real notification path. It needs a signed app bundle, and a bare package can't verify it.
- The app target will need to be a proper bundle for notifications to be delivered.
