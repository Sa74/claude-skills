I built the `MenuTimer` Swift package in `outputs/MenuTimer`: the model/view-model layer and its unit tests, no UI. `swift test` passes (18 tests).

**What it does**
- `CountdownModel` is a `@MainActor @Observable` view-model. It exposes `state` (idle, running, paused, finished), `remainingSeconds` and `durationMinutes`, plus `start(minutes:)`, `pause()`, `resume()`, `reset()`, `setDuration(minutes:)` and `tick()`.
- Remaining time is computed from a deadline rather than by counting down. Delayed ticks (for example after system sleep) stay accurate, and time spent paused is not counted.
- Starting a countdown saves the duration to `UserDefaults`. The next launch loads it. The default is 25 minutes if nothing is saved or the saved value is invalid.
- At zero the model goes to `finished`, stops its ticker and posts a "Time's up" local notification once, through `UNUserNotificationCenter`. It asks for notification permission the first time it posts.
- The store, notifier, clock and tick scheduler are injected through protocols, so the tests run on fakes with no real waiting.

**Decisions I made where the brief was silent**
- Durations are whole minutes from 1 to 1440. Anything else is rejected, and `start` returns `false`.
- `start` is ignored while a countdown is running or paused. You can start again after it finishes.
- The duration is saved when a countdown starts, not when you call `setDuration`.
- `reset()` returns to idle at the full duration.

**Limits**
- The real notifier works only inside a bundled app that holds notification entitlement. It is not exercised by the tests, because `UNUserNotificationCenter` needs an app bundle.
- Notification failures, including a denied permission, are swallowed so they cannot break the timer.
- I did not add a call to `tick()` on wake from sleep. The deadline math is correct, but the display refreshes on the next 0.5 s tick.
