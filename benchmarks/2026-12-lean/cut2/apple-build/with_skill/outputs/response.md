Built the `MenuTimer` model layer in `outputs/MenuTimer` (Swift 6, macOS 15, library `MenuTimer`, test target `MenuTimerTests`). `swift build` succeeds, `swift test` passes 14 of 14, and the skill's audit script reports no findings. I also broke the notification call once to check the tests fail, then restored it.

No `.skill-context/apple.md` existed and the brief was clear, so I didn't ask anything.

**Files**
- `Package.swift`: the package, macOS 15 only, no external dependencies.
- `Sources/MenuTimer/CountdownTimer.swift`: `@MainActor @Observable CountdownTimer`.
  - Its state is `idle`, `running`, `paused` or `finished`, and it exposes `remaining` and `duration`.
  - The actions are `start(minutes:)`, `pause()`, `resume()` and `reset()`.
- `Sources/MenuTimer/Dependencies.swift`: three protocols with production implementations.
  - `DurationStore` is backed by `UserDefaults`.
  - `TimeUpNotifier` posts the "Time's up" notification through `UNUserNotificationCenter`.
  - `TimeSource` wraps the system clock.
- `Tests/MenuTimerTests/CountdownTimerTests.swift`: 14 Swift Testing cases using fakes and a manual clock, so the tests run instantly.

**Decisions**
- **Time is tracked from a deadline.** `remaining` is computed from the end time, not by counting ticks, so it stays correct if ticks run late.
- **Last duration is saved on `start`.** It is restored on launch, and the default is 25 minutes when nothing is saved.
- **Invalid input is ignored.** `start(minutes:)` does nothing for zero, negative, NaN or infinite values, and `pause()` and `resume()` do nothing in the wrong state.
- **The notification is posted when the timer reaches zero.** Permission is requested on the first `start`. Denial shows up as `notificationsDenied` and a failed post as `notificationError`.

**Limitations**
- **No scheduled notification.** The notification is posted by the running app when the timer reaches zero, not scheduled ahead with `UNTimeIntervalNotificationTrigger`. If the Mac sleeps through the deadline, it fires on wake. A scheduled one would fire on time but needs cancelling on pause and reset. Say if you want that.
- **Not tested.** `SystemTimeUpNotifier` and `SystemTimeSource` are thin Apple-API wrappers and have no unit tests. The notification permission prompt needs the real app bundle and a manual check.
