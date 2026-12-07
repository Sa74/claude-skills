import Foundation
import Testing
@testable import MenuTimer

final class FakeStore: DurationStore, @unchecked Sendable {
    var value: Int?
    init(_ value: Int? = nil) { self.value = value }
    func loadMinutes() -> Int? { value }
    func saveMinutes(_ minutes: Int) { value = minutes }
}

final class FakeNotifier: TimerNotifier, @unchecked Sendable {
    private let lock = NSLock()
    private var _count = 0
    var count: Int { lock.withLock { _count } }
    func postTimeUp() async { lock.withLock { _count += 1 } }
}

final class FakeClock: TimerClock, @unchecked Sendable {
    var current = Date(timeIntervalSince1970: 1_000_000)
    var now: Date { current }
    func advance(_ s: TimeInterval) { current = current.addingTimeInterval(s) }
}

final class FakeScheduler: TickScheduler, @unchecked Sendable {
    final class Handle: TickCancellable, @unchecked Sendable {
        var cancelled = false
        func cancel() { cancelled = true }
    }
    var handles: [Handle] = []
    @MainActor var handler: (@MainActor () -> Void)?
    @MainActor
    func schedule(interval: TimeInterval, _ handler: @escaping @MainActor () -> Void) -> any TickCancellable {
        let h = Handle()
        handles.append(h)
        self.handler = handler
        return h
    }
    var activeCount: Int { handles.filter { !$0.cancelled }.count }
}

@MainActor
struct Rig {
    let store: FakeStore
    let notifier = FakeNotifier()
    let clock = FakeClock()
    let scheduler = FakeScheduler()
    let model: CountdownModel
    init(saved: Int? = nil) {
        store = FakeStore(saved)
        model = CountdownModel(store: store, notifier: notifier, clock: clock, scheduler: scheduler)
    }
}

@MainActor
@Suite struct CountdownModelTests {
    @Test func defaultsWhenNothingSaved() {
        let r = Rig()
        #expect(r.model.durationMinutes == 25)
        #expect(r.model.remainingSeconds == 1500)
        #expect(r.model.state == .idle)
    }

    @Test func restoresSavedDuration() {
        let r = Rig(saved: 10)
        #expect(r.model.durationMinutes == 10)
        #expect(r.model.remainingSeconds == 600)
    }

    @Test func ignoresCorruptSavedDuration() {
        #expect(Rig(saved: 0).model.durationMinutes == 25)
        #expect(Rig(saved: -5).model.durationMinutes == 25)
        #expect(Rig(saved: 999_999).model.durationMinutes == 25)
    }

    @Test func startPersistsDurationAndRuns() {
        let r = Rig()
        #expect(r.model.start(minutes: 5))
        #expect(r.store.value == 5)
        #expect(r.model.state == .running)
        #expect(r.model.remainingSeconds == 300)
    }

    @Test(arguments: [0, -1, 1441])
    func startRejectsInvalid(minutes: Int) {
        let r = Rig()
        #expect(!r.model.start(minutes: minutes))
        #expect(r.model.state == .idle)
        #expect(r.store.value == nil)
    }

    @Test func tickUpdatesRemaining() {
        let r = Rig()
        r.model.start(minutes: 1)
        r.clock.advance(10.2)
        r.model.tick()
        #expect(r.model.remainingSeconds == 50)
    }

    @Test func pauseFreezesAndResumeContinues() {
        let r = Rig()
        r.model.start(minutes: 1)
        r.clock.advance(20)
        r.model.pause()
        #expect(r.model.state == .paused)
        #expect(r.model.remainingSeconds == 40)
        #expect(r.scheduler.activeCount == 0)

        r.clock.advance(500) // time passing while paused must not count
        r.model.tick()
        #expect(r.model.remainingSeconds == 40)

        r.model.resume()
        #expect(r.model.state == .running)
        r.clock.advance(15)
        r.model.tick()
        #expect(r.model.remainingSeconds == 25)
    }

    @Test func pauseAndResumeIgnoredInWrongState() {
        let r = Rig()
        r.model.pause()
        r.model.resume()
        #expect(r.model.state == .idle)
    }

    @Test func resetRestoresFullDuration() {
        let r = Rig()
        r.model.start(minutes: 2)
        r.clock.advance(30)
        r.model.tick()
        r.model.reset()
        #expect(r.model.state == .idle)
        #expect(r.model.remainingSeconds == 120)
        #expect(r.scheduler.activeCount == 0)
    }

    @Test func resetFromPaused() {
        let r = Rig()
        r.model.start(minutes: 2)
        r.model.pause()
        r.model.reset()
        #expect(r.model.state == .idle)
        #expect(r.model.remainingSeconds == 120)
    }

    @Test func reachingZeroFinishesAndNotifiesOnce() async {
        let r = Rig()
        r.model.start(minutes: 1)
        r.clock.advance(60)
        r.model.tick()
        r.model.tick()
        #expect(r.model.state == .finished)
        #expect(r.model.remainingSeconds == 0)
        #expect(r.scheduler.activeCount == 0)
        for _ in 0..<50 where r.notifier.count == 0 { await Task.yield() }
        #expect(r.notifier.count == 1)
    }

    @Test func lateTickPastDeadlineStillFinishes() {
        let r = Rig()
        r.model.start(minutes: 1)
        r.clock.advance(3600) // e.g. system slept
        r.model.tick()
        #expect(r.model.state == .finished)
    }

    @Test func noNotificationOnPauseOrReset() async {
        let r = Rig()
        r.model.start(minutes: 1)
        r.model.pause()
        r.model.reset()
        await Task.yield()
        #expect(r.notifier.count == 0)
    }

    @Test func startIgnoredWhileActive() {
        let r = Rig()
        r.model.start(minutes: 3)
        #expect(!r.model.start(minutes: 9))
        #expect(r.model.durationMinutes == 3)
        #expect(r.scheduler.handles.count == 1)
    }

    @Test func canRestartAfterFinish() {
        let r = Rig()
        r.model.start(minutes: 1)
        r.clock.advance(61)
        r.model.tick()
        #expect(r.model.start())
        #expect(r.model.state == .running)
        #expect(r.model.remainingSeconds == 60)
    }

    @Test func setDurationOnlyWhenIdle() {
        let r = Rig()
        #expect(r.model.setDuration(minutes: 7))
        #expect(r.model.remainingSeconds == 420)
        r.model.start()
        #expect(!r.model.setDuration(minutes: 9))
        #expect(r.model.durationMinutes == 7)
    }

    @Test func lastDurationSurvivesRelaunch() {
        let r1 = Rig()
        r1.model.start(minutes: 12)
        let model2 = CountdownModel(store: r1.store, notifier: r1.notifier, clock: r1.clock, scheduler: r1.scheduler)
        #expect(model2.durationMinutes == 12)
    }

    @Test func userDefaultsStoreRoundTrip() throws {
        let suite = "MenuTimerTests.\(UUID().uuidString)"
        let defaults = try #require(UserDefaults(suiteName: suite))
        defer { defaults.removePersistentDomain(forName: suite) }
        let store = UserDefaultsDurationStore(defaults: defaults)
        #expect(store.loadMinutes() == nil)
        store.saveMinutes(42)
        #expect(store.loadMinutes() == 42)
    }
}
