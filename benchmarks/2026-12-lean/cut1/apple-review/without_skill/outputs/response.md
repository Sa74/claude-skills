I reviewed `work/TimerStore.swift`. Problems, most serious first.

## Bugs

1. **Retain cycle (line 20-22).** The timer closure captures `self` strongly. The run loop retains the timer and the timer retains `self`, so `TimerStore` never deallocates while the timer is scheduled. Use `[weak self]`.

2. **Timer is never stopped on `reset()` or on a second `start()` (lines 17-23, 48-51).**
   - Calling `start` twice creates a second timer and overwrites `timer` without invalidating the first. Both keep firing, so the countdown runs at double speed and the first timer can no longer be cancelled.
   - `reset()` sets `isRunning = false` but leaves the timer running, so `tick()` keeps decrementing `remaining` after a reset.
   - There is no `pause` or `stop`, and no `deinit` that invalidates the timer.
   - Fix: invalidate the existing timer at the start of `start()` and in `reset()`.

3. **`tick()` can run past zero (lines 25-31).** The check is `remaining == 0`, so if `remaining` is already 0 or negative when the timer fires, it goes negative and never stops. This happens with `start(minutes: 0)`, with a negative `minutes`, and after the `reset()` bug above. Use `<= 0`, and clamp `remaining` at 0.

4. **`save()` writes the wrong key and the wrong data (lines 33-36).**
   - `init` reads `"lastDuration"` as an integer, but `save()` writes encoded `Data` under `"state"`. Nothing is ever read back, so persistence does not work.
   - It stores `remaining`, not the duration, under a dictionary key named `lastDuration`.
   - Pick one key and one format. A plain `defaults.set(remaining, forKey: "lastDuration")` is enough here, with no JSON round trip.

5. **`try!` crashes on failure (line 34).** Encoding a `[String: Int]` will not fail in practice, but `try!` is still an avoidable crash. This goes away if you use the plain integer write above.

6. **`notifyWhenDone()` does not notify anyone (lines 38-46).**
   - It requests authorization, discards the result, and never schedules a `UNNotificationRequest`.
   - `catch {}` swallows the error, and the granted `Bool` is ignored.
   - It then sets `isRunning = false` after hopping to the main queue, whatever the real timer state is. This can stop the UI from showing a running timer that is still counting down.
   - `soundURL` is never used.
   - Authorization should be requested once at startup or first use. The notification should be scheduled with a trigger set to `remaining` seconds, and cancelled on `reset` or restart.

## Concurrency and correctness

7. **No actor isolation (whole class).** `TimerStore` is an `ObservableObject` with `@Published` properties that drive UI, but it is not `@MainActor`. `tick()` and the properties can be touched from any thread. `notifyWhenDone()` is `async` and runs off the main actor. It then uses `DispatchQueue.main.async` to touch state, which is the old pattern. Under Swift 6 strict concurrency this will not compile cleanly (capturing non-`Sendable` `self` in a `@Sendable` closure). Mark the class `@MainActor` and drop the `DispatchQueue` hop. Note that `Timer.scheduledTimer` closures are not `@MainActor`-isolated, so the closure needs to hop to the main actor too. Alternatively, replace the `Timer` with a `Task` loop using `Task.sleep`.

8. **Timer drift and background behaviour.** Decrementing a counter once per timer tick drifts when the app is busy, throttled, or the Mac sleeps. A timer should store an end `Date` and compute `remaining` from `Date.now`. This also fixes correct behaviour after wake from sleep.

9. **`reset()` hard-codes 1500 (line 49).** The magic number (25 minutes) is unrelated to the persisted `lastDuration` and to whatever was passed to `start`. Make it a named constant or reset to the last chosen duration.

## Design and API

10. **`public` API on a type with internal dependencies.**
    - `defaults` is hard-wired to `UserDefaults.standard` and the notification centre is fetched inside the method, so none of it can be tested. Inject both through the initialiser (a `UserDefaults` instance and a notification-scheduling protocol).
    - The class is `public` but `tick()` is internal, so tests need `@testable`.
    - Add doc comments to the public methods.

11. **Force-unwrapped URL (line 11).** `URL(string: "file:///...")!` is a force unwrap and is the wrong constructor for a file path. Use `URL(fileURLWithPath:)`. It is also unused (see 6). Remove it or use it.

12. **`remaining` and `isRunning` are `public var`.** Callers can set them directly and break the invariant between the two, and between them and the timer. Make them `public private(set)`.

13. **No tests exist for any of the above.** The timer logic in particular (start, double start, reset, expiry at zero) needs tests, which requires an injectable clock.

## Suggested priority

Fix 1, 2, 3 and 4 first, since they are real runtime bugs. Then 6 and 7, which are correctness and Swift 6 compile issues. The rest is hardening.
