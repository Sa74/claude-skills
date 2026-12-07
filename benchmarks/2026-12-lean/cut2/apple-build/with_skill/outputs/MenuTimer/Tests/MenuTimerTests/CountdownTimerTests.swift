import Foundation
import Testing
@testable import MenuTimer

final class FakeStore: DurationStore, @unchecked Sendable {
    private let lock = NSLock()
    private var value: TimeInterval?
    init(_ value: TimeInterval? = nil) { self.value = value }
    func loadLastDuration() -> TimeInterval? { lock.withLock { value } }
    func saveLastDuration(_ seconds: TimeInterval) { lock.withLock { value = seconds } }
}

final class FakeNotifier: TimeUpNotifier, @unchecked Sendable {
    struct Failure: Error {}
    private let lock = NSLock()
    private var _posted = 0
    private var _authRequests = 0
    var granted = true
    var failPost = false
    var posted: Int { lock.withLock { _posted } }
    var authRequests: Int { lock.withLock { _authRequests } }
    func requestAuthorization() async throws -> Bool {
        lock.withLock { _authRequests += 1 }
        return granted
    }
    func postTimeUp() async throws {
        if failPost { throw Failure() }
        lock.withLock { _posted += 1 }
    }
}

/// Time that only moves when the test says so; sleeps never return.
final class ManualTime: TimeSource, @unchecked Sendable {
    private let lock = NSLock()
    private var current = Date(timeIntervalSince1970: 1_000_000)
    func now() -> Date { lock.withLock { current } }
    func advance(_ seconds: TimeInterval) { lock.withLock { current.addTimeInterval(seconds) } }
    func sleep(for interval: Duration) async throws {
        try await Task.sleep(for: .seconds(3600))
    }
}

@MainActor
private func makeTimer(
    saved: TimeInterval? = nil
) -> (CountdownTimer, FakeStore, FakeNotifier, ManualTime) {
    let store = FakeStore(saved)
    let notifier = FakeNotifier()
    let time = ManualTime()
    return (CountdownTimer(store: store, notifier: notifier, time: time), store, notifier, time)
}

@MainActor
@Suite("CountdownTimer")
struct CountdownTimerTests {
    @Test("Uses the default duration when nothing is saved")
    func defaultDuration() {
        let (timer, _, _, _) = makeTimer()
        #expect(timer.duration == CountdownTimer.defaultDuration)
        #expect(timer.state == .idle)
    }

    @Test("Restores the last saved duration on launch")
    func restoresDuration() {
        let (timer, _, _, _) = makeTimer(saved: 90)
        #expect(timer.duration == 90)
        #expect(timer.remaining == 90)
    }

    @Test("Start runs the countdown and saves the duration")
    func startSaves() {
        let (timer, store, _, _) = makeTimer()
        timer.start(minutes: 5)
        #expect(timer.state == .running)
        #expect(timer.remaining == 300)
        #expect(store.loadLastDuration() == 300)
    }

    @Test("Invalid minutes are ignored", arguments: [0.0, -3, .nan, .infinity])
    func invalidMinutes(minutes: Double) {
        let (timer, store, _, _) = makeTimer(saved: 60)
        timer.start(minutes: minutes)
        #expect(timer.state == .idle)
        #expect(store.loadLastDuration() == 60)
    }

    @Test("Remaining follows the clock")
    func remainingFollowsClock() {
        let (timer, _, _, time) = makeTimer()
        timer.start(minutes: 1)
        time.advance(20)
        timer.refresh()
        #expect(timer.remaining == 40)
    }

    @Test("Pause freezes remaining; resume continues from it")
    func pauseResume() {
        let (timer, _, _, time) = makeTimer()
        timer.start(minutes: 1)
        time.advance(10)
        timer.pause()
        #expect(timer.state == .paused)
        #expect(timer.remaining == 50)
        time.advance(100)
        timer.refresh()
        #expect(timer.remaining == 50)
        timer.resume()
        #expect(timer.state == .running)
        time.advance(20)
        timer.refresh()
        #expect(timer.remaining == 30)
    }

    @Test("Pause and resume are no-ops in the wrong state")
    func wrongStateNoOps() {
        let (timer, _, _, _) = makeTimer()
        timer.pause()
        timer.resume()
        #expect(timer.state == .idle)
    }

    @Test("Reset returns to idle with the full duration")
    func reset() {
        let (timer, _, _, time) = makeTimer()
        timer.start(minutes: 2)
        time.advance(30)
        timer.refresh()
        timer.reset()
        #expect(timer.state == .idle)
        #expect(timer.remaining == 120)
    }

    @Test("Reaching zero finishes and posts exactly one notification")
    func finishNotifies() async throws {
        let (timer, _, notifier, time) = makeTimer()
        timer.start(minutes: 1)
        time.advance(61)
        timer.refresh()
        timer.refresh()
        #expect(timer.state == .finished)
        #expect(timer.remaining == 0)
        try await waitUntil { notifier.posted == 1 }
        #expect(notifier.posted == 1)
    }

    @Test("Pausing past the deadline finishes instead of pausing")
    func pausePastDeadline() async throws {
        let (timer, _, notifier, time) = makeTimer()
        timer.start(minutes: 1)
        time.advance(90)
        timer.pause()
        #expect(timer.state == .finished)
        try await waitUntil { notifier.posted == 1 }
    }

    @Test("Starting again replaces a running countdown")
    func restart() {
        let (timer, store, _, time) = makeTimer()
        timer.start(minutes: 1)
        time.advance(30)
        timer.start(minutes: 3)
        #expect(timer.remaining == 180)
        #expect(store.loadLastDuration() == 180)
    }

    @Test("Start requests notification permission; denial is surfaced")
    func authorization() async throws {
        let (timer, _, notifier, _) = makeTimer()
        notifier.granted = false
        timer.start(minutes: 1)
        try await waitUntil { notifier.authRequests == 1 }
        try await waitUntil { timer.notificationsDenied }
        #expect(timer.notificationsDenied)
    }

    @Test("A failed notification is recorded, not swallowed")
    func notificationFailure() async throws {
        let (timer, _, notifier, time) = makeTimer()
        notifier.failPost = true
        timer.start(minutes: 1)
        time.advance(61)
        timer.refresh()
        try await waitUntil { timer.notificationError != nil }
        #expect(timer.notificationError is FakeNotifier.Failure)
    }

    @Test("UserDefaults store round-trips and ignores unset values")
    func userDefaultsStore() throws {
        let suite = "MenuTimerTests-\(UUID().uuidString)"
        let defaults = try #require(UserDefaults(suiteName: suite))
        defer { defaults.removePersistentDomain(forName: suite) }
        let store = UserDefaultsDurationStore(defaults: defaults)
        #expect(store.loadLastDuration() == nil)
        store.saveLastDuration(420)
        #expect(store.loadLastDuration() == 420)
    }
}

/// Polls on the main actor until `condition` holds, or fails after about 2 s.
@MainActor
private func waitUntil(_ condition: @MainActor () -> Bool) async throws {
    for _ in 0..<200 {
        if condition() { return }
        try await Task.sleep(for: .milliseconds(10))
    }
    Issue.record("Condition not met within 2 s")
}
