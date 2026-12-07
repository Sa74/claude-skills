import Foundation
import Testing
@testable import MenuTimer

private final class MemoryStore: DurationStore, @unchecked Sendable {
    private let lock = NSLock()
    private var minutes: Int?
    init(_ minutes: Int? = nil) { self.minutes = minutes }
    func loadMinutes() -> Int? { lock.withLock { minutes } }
    func saveMinutes(_ value: Int) { lock.withLock { minutes = value } }
}

private actor SpyNotifier: TimerNotifier {
    private(set) var posts = 0
    private(set) var authorizationRequests = 0
    var failPost = false
    func setFailPost(_ value: Bool) { failPost = value }
    func requestAuthorization() async throws -> Bool { authorizationRequests += 1; return true }
    func postTimeUp() async throws {
        if failPost { throw NotifyFailure() }
        posts += 1
    }
}

private struct NotifyFailure: Error {}

/// Manual clock: `sleep` advances time instantly, so tests are deterministic and fast.
@MainActor
private final class FakeClock {
    private let origin = ContinuousClock.now
    private(set) var elapsed: Duration = .zero
    /// When set, `sleep` suspends forever once elapsed reaches this limit (holds the timer mid-run).
    var stopAt: Duration?
    var now: ContinuousClock.Instant { origin + elapsed }
    func advance(_ d: Duration) { elapsed += d }
    func sleep(_ d: Duration) async throws {
        if let stopAt, elapsed >= stopAt {
            try await Task.sleep(for: .seconds(3600))
        }
        elapsed += d
        await Task.yield()
        try Task.checkCancellation()
    }
}

@MainActor
private func makeTimer(
    store: MemoryStore = MemoryStore(),
    notifier: SpyNotifier = SpyNotifier(),
    clock: FakeClock = FakeClock()
) -> CountdownTimer {
    CountdownTimer(
        store: store,
        notifier: notifier,
        now: { clock.now },
        sleep: { try await clock.sleep($0) },
        tickInterval: .seconds(1)
    )
}

@MainActor
@Suite("CountdownTimer")
struct CountdownTimerTests {
    @Test("starts idle with the default duration when nothing is saved")
    func defaultDuration() {
        let timer = makeTimer()
        #expect(timer.state == .idle)
        #expect(timer.lastDurationMinutes == CountdownTimer.defaultMinutes)
        #expect(timer.remainingSeconds == CountdownTimer.defaultMinutes * 60)
    }

    @Test("restores the last duration from the store")
    func restoresDuration() {
        let timer = makeTimer(store: MemoryStore(7))
        #expect(timer.lastDurationMinutes == 7)
        #expect(timer.remainingSeconds == 420)
    }

    @Test("start persists the duration for the next launch")
    func persists() throws {
        let store = MemoryStore()
        let timer = makeTimer(store: store)
        try timer.start(minutes: 12)
        #expect(store.loadMinutes() == 12)
        #expect(makeTimer(store: store).lastDurationMinutes == 12)
    }

    @Test("rejects durations out of range and leaves state untouched", arguments: [0, -5, 1441])
    func invalid(minutes: Int) {
        let store = MemoryStore(9)
        let timer = makeTimer(store: store)
        #expect(throws: CountdownTimerError.invalidDuration(minutes: minutes)) {
            try timer.start(minutes: minutes)
        }
        #expect(timer.state == .idle)
        #expect(store.loadMinutes() == 9)
    }

    @Test("runs to zero, finishes, and posts exactly one notification")
    func finishes() async throws {
        let notifier = SpyNotifier()
        let timer = makeTimer(notifier: notifier)
        try timer.start(minutes: 2)
        #expect(timer.state == .running)
        await timer.tickTask?.value
        #expect(timer.state == .finished)
        #expect(timer.remaining == .zero)
        #expect(await notifier.posts == 1)
    }

    @Test("pause freezes remaining time; resume continues from it")
    func pauseResume() async throws {
        let clock = FakeClock()
        let notifier = SpyNotifier()
        let timer = makeTimer(notifier: notifier, clock: clock)
        try timer.start(minutes: 1)
        clock.stopAt = .seconds(10)
        while clock.elapsed < .seconds(10) { await Task.yield() }
        timer.pause()
        #expect(timer.state == .paused)
        #expect(timer.remainingSeconds == 50)

        clock.advance(.seconds(600)) // time passing while paused must not count
        #expect(timer.remainingSeconds == 50)

        clock.stopAt = nil
        timer.resume()
        #expect(timer.state == .running)
        await timer.tickTask?.value
        #expect(timer.state == .finished)
        #expect(await notifier.posts == 1)
    }

    @Test("pause and resume are no-ops in the wrong state")
    func wrongState() {
        let timer = makeTimer()
        timer.pause()
        timer.resume()
        #expect(timer.state == .idle)
    }

    @Test("reset returns to idle showing the last duration and never notifies")
    func reset() async throws {
        let clock = FakeClock()
        let notifier = SpyNotifier()
        let timer = makeTimer(notifier: notifier, clock: clock)
        try timer.start(minutes: 3)
        clock.stopAt = .seconds(5)
        while clock.elapsed < .seconds(5) { await Task.yield() }
        timer.reset()
        #expect(timer.state == .idle)
        #expect(timer.remainingSeconds == 180)
        clock.stopAt = nil
        clock.advance(.seconds(1000))
        await Task.yield()
        #expect(timer.state == .idle)
        #expect(await notifier.posts == 0)
    }

    @Test("restarting while running replaces the countdown and posts once")
    func restart() async throws {
        let clock = FakeClock()
        let notifier = SpyNotifier()
        let timer = makeTimer(notifier: notifier, clock: clock)
        try timer.start(minutes: 5)
        clock.stopAt = .seconds(3)
        while clock.elapsed < .seconds(3) { await Task.yield() }
        clock.stopAt = nil
        try timer.start(minutes: 1)
        #expect(timer.remainingSeconds == 60)
        await timer.tickTask?.value
        #expect(timer.state == .finished)
        #expect(await notifier.posts == 1)
    }

    @Test("a delayed tick (system sleep) still finishes on time")
    func delayedTick() async throws {
        let clock = FakeClock()
        let timer = makeTimer(clock: clock)
        try timer.start(minutes: 1)
        clock.advance(.seconds(3600))
        await timer.tickTask?.value
        #expect(timer.state == .finished)
    }

    @Test("a notification failure is surfaced and the timer still finishes")
    func notificationFailure() async throws {
        let notifier = SpyNotifier()
        await notifier.setFailPost(true)
        let timer = makeTimer(notifier: notifier)
        try timer.start(minutes: 1)
        await timer.tickTask?.value
        #expect(timer.state == .finished)
        #expect(timer.notificationError is NotifyFailure)
    }

    @Test("remainingSeconds rounds up so the display shows 1 until zero")
    func roundsUp() {
        let timer = makeTimer()
        #expect(timer.remainingSeconds == 1500)
    }
}

@Suite("UserDefaultsDurationStore")
struct UserDefaultsDurationStoreTests {
    private func makeDefaults() throws -> (UserDefaults, String) {
        let name = "MenuTimerTests.\(UUID().uuidString)"
        let defaults = try #require(UserDefaults(suiteName: name))
        return (defaults, name)
    }

    @Test("round-trips a saved value")
    func roundTrip() throws {
        let (defaults, name) = try makeDefaults()
        defer { defaults.removePersistentDomain(forName: name) }
        let store = UserDefaultsDurationStore(defaults: defaults)
        #expect(store.loadMinutes() == nil)
        store.saveMinutes(45)
        #expect(store.loadMinutes() == 45)
    }

    @Test("ignores out-of-range stored values", arguments: [0, -1, 99_999])
    func invalidStored(value: Int) throws {
        let (defaults, name) = try makeDefaults()
        defer { defaults.removePersistentDomain(forName: name) }
        let store = UserDefaultsDurationStore(defaults: defaults)
        store.saveMinutes(value)
        #expect(store.loadMinutes() == nil)
    }
}
