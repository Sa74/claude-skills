Review of `work/TimerStore.swift`. Nothing was changed. No `.skill-context/apple.md` exists, so I applied the default rules and did not assume an indie macOS app.

Verdict: fix P0 and P1 first. Do not ship.

## Audit input

`audit.py` ran 11 rules on 1 file and reported 15 findings (errors and warnings). `swiftc -typecheck -swift-version 6` gave 1 compiler warning. I did not do a full app build.

- error `apple-try-as-bang` line 34
- error `apple-empty-catch` line 42
- error `apple-undocumented-public` lines 5, 6, 7, 13, 17, 33, 38, 48
- warning `apple-force-unwrap` line 11
- warning `apple-observable-object` lines 5, 6, 7
- warning `apple-gcd-in-async` line 43
- compiler warning at line 21: capture of `self` with non-Sendable type `TimerStore` in a `@Sendable` closure
- pass: `apple-placeholder`, `apple-todo`, `apple-deprecated-api`, `apple-xctest`, `apple-platform-branch-in-domain`

## Findings

**P0 (crash, data loss, security, won't ship)**

- `TimerStore.swift:34` — `let data = try! JSONEncoder().encode(["lastDuration": remaining])` is a `try!` (Rule 6). → Use `do/catch` and log or surface the error, or drop the JSON step (see the next item).
- `TimerStore.swift:34-35` — `save()` writes the wrong data under the wrong key. It encodes `remaining` into JSON `Data` and stores it under `"state"`. `init()` reads `"lastDuration"` with `integer(forKey:)`. Nothing ever writes `"lastDuration"`, so the saved value is never restored. The saved value is also the seconds left, not the chosen duration, so the key name is wrong either way. → Store the chosen duration with `defaults.set(minutes, forKey: Keys.lastDuration)` in `start`. Make the key a named constant and use it in both places.
- `TimerStore.swift:20-22` — Timer lifecycle bug. `start` never invalidates an existing `timer`, so a second `start` leaves the old timer running and `remaining` falls 2 seconds per second. The closure captures `self` strongly: the run loop retains the timer and the timer retains the closure, which retains the store. The store cannot deallocate while a timer is running. `reset()` never invalidates the timer either, so it sets `isRunning = false` while the old timer keeps ticking. → `timer?.invalidate()` at the top of `start` and in `reset`, capture `[weak self]` in the closure, and invalidate in `deinit`.

**P1 (wrong behaviour, race, missing test for business logic)**

- `TimerStore.swift:26-30` — `remaining -= 1` followed by `if remaining == 0`. `tick()` is called through the timer, and `start(minutes: 0)` or a negative value gives `remaining <= 0` without ever hitting `== 0`. The timer then runs forever into negative values. → Use `<= 0` and clamp. Validate `minutes` in `start`.
- `TimerStore.swift:5, 20-22, 43-45` — Concurrency. The class has no isolation and mutates `@Published` state from a `Timer` closure and from `DispatchQueue.main.async`. Swift 6 already warns on the captured `self` (line 21). → Mark the class `@MainActor` (the project rules say all services and view models are `@MainActor`). Replace the `Timer` with a `Task` loop using `Task.sleep(for:)`, or keep the `Timer` with the closure hopping onto the main actor.
- `TimerStore.swift:38-46` — `notifyWhenDone()` does not notify anyone. It requests authorization and then sets `isRunning = false`. It never schedules a `UNNotificationRequest` and never uses `soundURL`. The name promises something the body does not do, and it sets `isRunning = false` as a side effect while the timer may still be running. → Request authorization, then schedule a `UNTimeIntervalNotificationTrigger` for `remaining` seconds. Remove the `isRunning` write.
- `TimerStore.swift:41-42` — `do { try await ... } catch {}` swallows the authorization error (Rule: no bare `catch {}`), and the returned `Bool` (granted or denied) is discarded. → Handle the denied case and log or return the error.
- `TimerStore.swift:43` — `DispatchQueue.main.async` inside an `async` function (GCD mixed into structured concurrency). → With `@MainActor` on the class the hop is not needed. Otherwise use `await MainActor.run`.
- `TimerStore.swift:49` — `remaining = 1500` is a magic number and duplicates the notion of a default duration, while `init` reads a different stored value. After `reset()`, `remaining` and the saved duration disagree. → Named constant `defaultDuration`, and decide whether reset restores the last saved duration or the default.
- No tests. The class has real business logic (countdown, finish, reset, persistence) and no test file was given. → Swift Testing tests for: reaching zero stops the timer, double `start`, `start(minutes: 0)`, reset, and save/restore round trip. Inject the clock/timer and `UserDefaults` so the tests do not wait real seconds or touch `.standard`.

**P2 (rule broken: deprecated API, force unwrap, no doc comment)**

- `TimerStore.swift:5-7` — `ObservableObject` / `@Published` (Rule 4). → `@Observable` with `@MainActor`. This changes how views consume the store (`@State` / `@Bindable` instead of `@StateObject` / `@ObservedObject`), so every call site must be checked.
- `TimerStore.swift:11` — `URL(string: "file:///System/Library/Sounds/Glass.aiff")!` is a force unwrap (Rule 6). It is also unused. → Delete it, or if the sound is needed, use `URL(fileURLWithPath:)`, which is non-optional, or `UNNotificationSound` for the notification.
- `TimerStore.swift:10` — `private let defaults = UserDefaults.standard` is a hard-wired dependency. → Inject `UserDefaults` through `init(defaults:)` with `.standard` as the default (needed for the tests above).
- `TimerStore.swift:5, 6, 7, 13, 17, 33, 38, 48` — 8 public declarations without doc comments. → Add `///` comments. The public surface also leaks `remaining` and `isRunning` as writable (`public var`), so callers can set them directly. → `public private(set) var`.
- `TimerStore.swift:25` — `func tick()` is internal only so tests can call it. Acceptable, but keep it `private` if the clock is injected.
- `TimerStore.swift:2` — `import Combine` is only needed for `ObservableObject`/`@Published`. It goes away with the `@Observable` migration.

**P3 (style, naming)**

- `TimerStore.swift:14, 34-35` — String literals `"lastDuration"` and `"state"` should be a private `Keys` enum.
- `TimerStore.swift:17` — `start(minutes:)` multiplies by a bare `60`. → Name it `secondsPerMinute`, or take a `Duration`.
- `TimerStore.swift:33` — `save()` is never called by the store itself. State what triggers it, or call it from `start`/`tick`.

## Decision needed from you

1. Should `reset()` restore the last saved duration or a fixed default (currently 1500 s)? It changes what `init()` and `reset()` share.
2. Does `notifyWhenDone()` exist to schedule a local notification at finish time? I inferred that from the name. If it is something else, tell me before anything is rewritten.
3. Is `TimerStore` bound to SwiftUI views today? The `@Observable` migration changes how those views hold it.
