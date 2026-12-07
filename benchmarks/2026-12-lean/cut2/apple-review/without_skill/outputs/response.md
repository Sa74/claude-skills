# Review of TimerStore.swift

Ordered by severity. Line numbers refer to `work/TimerStore.swift`. I did not compile or run this; the findings come from reading the code.

## Bugs

1. **Retain cycle and leaked timer (lines 20-22).** The timer closure captures `self` strongly. The run loop retains the timer, the timer retains the closure, and the closure retains the store. `TimerStore` can never deallocate while the timer runs, and there is no `deinit` that invalidates it. Use `[weak self]`, and invalidate the timer in `deinit` or on teardown.

2. **`start` stacks timers (lines 17-23).** Calling `start` while a timer is running overwrites `timer` without invalidating the old one. The old timer keeps firing and calling `tick()`, so the countdown runs at 2x, 3x and so on, and the old timer can no longer be stopped. Call `timer?.invalidate()` first.

3. **Countdown never stops for zero or negative durations (lines 17-18, 25-31).** `tick` only stops on `remaining == 0`. `start(minutes: 0)` sets `remaining` to 0 and the first tick makes it -1, so the timer runs forever with negative values. `start(minutes: -1)` does the same. Use `remaining <= 0`, and validate the input in `start`.

4. **Nothing stops the timer on `reset()` (lines 48-51).** `reset` sets `isRunning = false` but leaves the timer firing. `tick` keeps decrementing `remaining` from 1500 even though the state says "not running". Invalidate the timer and set `timer = nil`. The hard-coded `1500` is also a magic number, and it ignores the stored `lastDuration`.

5. **`save()` writes the wrong data under the wrong key (lines 33-36).** It stores `remaining`, which is the current countdown value, under the dictionary key `"lastDuration"`. The whole dictionary is JSON-encoded into `Data` and saved under the key `"state"`. `init` reads `defaults.integer(forKey: "lastDuration")`, which `save` never writes. State saved by `save()` is never restored, and `init` always gets 0. Pick one key and one format. The plain integer is enough here. Decide whether you are saving the chosen duration or the remaining time, because they are different things.

6. **`try!` crashes on failure (line 34).** Encoding `[String: Int]` will practically never fail, but the force-try is still a crash path in a public API. It goes away once the JSON round-trip is dropped (see 5).

7. **`notifyWhenDone()` does not notify anyone (lines 38-46).** It only requests authorization. It never creates a `UNNotificationRequest` or schedules anything. The authorization result (a `Bool`) is discarded, and the `catch {}` swallows errors silently. Then it sets `isRunning = false` unconditionally, so calling it stops the running state without stopping the timer, which makes the state inconsistent. If notification is the goal, schedule a `UNTimeIntervalNotificationTrigger` for `remaining` seconds, handle denial, and log or propagate the error. Authorization is better requested once at a sensible time, not as a side effect here.

8. **`soundURL` is never used (line 11).** It is dead code. It is also built with `URL(string:)` and a force-unwrap for a file path. Use `URL(fileURLWithPath:)`, or remove it. Playing a sound on completion appears to be missing.

## Concurrency and threading

9. **No actor isolation (whole class).** This is an `ObservableObject` that publishes UI-driving state and mutates it from timer callbacks and from async code. Mark the class `@MainActor`. Under Swift 6 strict concurrency, the closure on line 20 and the `async` method will produce warnings or errors.

10. **`notifyWhenDone` mixes `DispatchQueue.main.async` into async/await (lines 43-45).** It uses a GCD hop to mutate state that `@MainActor` would handle directly. It also captures `self` strongly in an escaping closure. The `[weak self]` question goes away if the method is `@MainActor`.

11. **Non-`Sendable` capture risk.** `Timer`'s block is not tied to the main actor, and the closure calls `tick()`, which mutates published properties. Today it works because the timer is created on the main run loop, but nothing enforces that. If `start` is ever called from a background thread, the timer is scheduled on a run loop that never runs and nothing fires. `@MainActor` fixes this too.

## Design and accuracy

12. **Drift from `Timer` ticks.** Decrementing a counter once per timer fire accumulates error. Timers can fire late, and they are suspended when the app is backgrounded or the machine sleeps. Store an end `Date` and compute `remaining` from it. This also makes pause/resume and restoring after relaunch simple.

13. **Public surface is thin and inconsistent.** `tick()` is internal, which is fine for testing, but there is no `pause()` or `stop()`. The type is `public final` but has no documentation. `UserDefaults` is hard-wired to `.standard`, which makes the store untestable. Inject it, along with the notification center.

14. **Units are unclear.** `remaining` is in seconds, `start` takes minutes, `reset` uses 1500 (seconds, 25 minutes), and `lastDuration` is unspecified. Name the units in the identifiers, for example `remainingSeconds`.

15. **`import Combine` is only needed for `ObservableObject`/`@Published`.** That is fine today. If you move to `@Observable` (macOS 14+), Combine is no longer needed.

## Suggested fix order

1. Fix the lifecycle: invalidate before restarting, weak self, invalidate in `reset`, `<= 0` check (items 1-4).
2. Make `save()` and `init` use the same key and type (item 5).
3. Add `@MainActor` and remove the `DispatchQueue` hop (items 9-10).
4. Decide what `notifyWhenDone` is meant to do, then implement it or delete it (items 7-8).
5. Move to end-date-based timing (item 12).
