The model and view-model layer is built and all 19 tests pass (run three times in a row on Swift 6.4, macOS). The package is `outputs/MenuTimer`, with library target `MenuTimer` and test target `MenuTimerTests`, Swift 6 language mode, macOS 15+.

- **`TimerViewModel`** is an `@MainActor @Observable` class. It exposes `state` (idle, running, paused, finished), `remaining`, `durationMinutes` and `notificationError`. It has `start(minutes:)`, `start()`, `pause()`, `resume()`, `reset()` and `setDuration(minutes:)`.
- **Remaining time** is computed from a deadline on a monotonic clock, not by decrementing a counter, so late ticks and system sleep don't skew it. A single task wakes once per second, or at the deadline if that is sooner.
- **Last duration** is saved when you start or set a duration, and loaded on init through a `DurationStore`. `UserDefaultsDurationStore` is the production store and defaults to 25 minutes if nothing is saved.
- **"Time's up"** is posted once at zero through a `TimerNotifier`. `SystemTimerNotifier` uses `UNUserNotificationCenter` and requests permission when the countdown finishes. If posting fails, the error is stored in `notificationError` rather than dropped.
- **Tests** (Swift Testing) use a manually advanced clock, an in-memory store and a spy notifier, so they never wait in real time. They cover the countdown, pause, resume and reset, restart, the notification (once, and not while paused), failure reporting, and persistence across instances.

Choices I made that the brief didn't specify:
- Valid durations are 1 to 1440 minutes, whole minutes only. `start(minutes:)` returns `false` outside that range, and a corrupt stored value is clamped.
- Starting while running or paused restarts the countdown with the new duration.
- `setDuration` is ignored while a countdown is running or paused.
- Whole minutes with a 25 minute default is my reading of "number of minutes"; say if you want fractional minutes or a different default.

Not covered: `SystemTimerNotifier` is not unit-tested. `UNUserNotificationCenter.current()` crashes outside a bundled app, so it needs a manual check once the app target exists. That app will also need to be a bundled app for notifications to work at all.
