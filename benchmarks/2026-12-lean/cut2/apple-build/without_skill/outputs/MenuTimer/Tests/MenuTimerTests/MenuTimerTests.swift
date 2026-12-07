import Foundation
import Testing
@testable import MenuTimer

final class MemoryStore: DurationStore, @unchecked Sendable {
    private let lock = NSLock()
    private var value: Double?
    init(_ value: Double? = nil) { self.value = value }
    func loadMinutes() -> Double? { lock.withLock { value } }
    func save(minutes: Double) { lock.withLock { value = minutes } }
}

final class SpyNotifier: TimerNotifier, @unchecked Sendable {
    private let lock = NSLock()
    private var _count = 0
    var shouldThrow = false
    var count: Int { lock.withLock { _count } }
    func notifyTimeUp() async throws {
        lock.withLock { _count += 1 }
        if shouldThrow { throw NotificationError.permissionDenied }
    }
}

final class FakeTime: TimeSource, @unchecked Sendable {
    private let lock = NSLock()
    private var _now = Date(timeIntervalSince1970: 1_000_000)
    var now: Date { lock.withLock { _now } }
    func advance(_ s: TimeInterval) { lock.withLock { _now = _now.addingTimeInterval(s) } }
}

@MainActor
final class ManualScheduler: TickScheduler {
    var running = false
    var startCount = 0
    func start(_ handler: @escaping @MainActor () -> Void) { running = true; startCount += 1 }
    func stop() { running = false }
}

@MainActor
struct Harness {
    let store: MemoryStore
    let notifier = SpyNotifier()
    let time = FakeTime()
    let scheduler = ManualScheduler()
    let vm: TimerViewModel

    init(stored: Double? = nil) {
        store = MemoryStore(stored)
        vm = TimerViewModel(store: store, notifier: notifier, time: time, scheduler: scheduler)
    }

    func settle() async {
        for _ in 0..<5 { await Task.yield() }
    }
}

@Suite("CountdownTimer")
struct CountdownTimerTests {
    let t0 = Date(timeIntervalSince1970: 0)

    @Test func startsAndCountsDown() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 60, at: t0)
        #expect(t.remaining(at: t0.addingTimeInterval(15)) == 45)
    }

    @Test func zeroDurationIgnored() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 0, at: t0)
        #expect(t.state == .idle)
    }

    @Test func pauseFreezesAndResumeContinues() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 60, at: t0)
        t.pause(at: t0.addingTimeInterval(20))
        #expect(t.remaining(at: t0.addingTimeInterval(500)) == 40)
        t.resume(at: t0.addingTimeInterval(500))
        #expect(t.remaining(at: t0.addingTimeInterval(510)) == 30)
    }

    @Test func finishesExactlyOnce() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 10, at: t0)
        #expect(t.update(at: t0.addingTimeInterval(9)) == false)
        #expect(t.update(at: t0.addingTimeInterval(10)) == true)
        #expect(t.update(at: t0.addingTimeInterval(11)) == false)
        #expect(t.state == .finished)
        #expect(t.remaining(at: t0.addingTimeInterval(11)) == 0)
    }

    @Test func pauseAfterDeadlineFinishes() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 10, at: t0)
        t.pause(at: t0.addingTimeInterval(12))
        #expect(t.state == .finished)
    }

    @Test func invalidTransitionsAreNoOps() {
        var t = CountdownTimer(duration: 60)
        t.pause(at: t0)
        t.resume(at: t0)
        #expect(t.state == .idle)
    }

    @Test func resetReturnsToIdleWithFullDuration() {
        var t = CountdownTimer(duration: 0)
        t.start(duration: 60, at: t0)
        t.reset()
        #expect(t.state == .idle)
        #expect(t.remaining(at: t0.addingTimeInterval(30)) == 60)
    }
}

@MainActor
@Suite("TimerViewModel")
struct TimerViewModelTests {
    @Test func defaultsWhenNothingStored() {
        let h = Harness()
        #expect(h.vm.minutes == TimerViewModel.defaultMinutes)
        #expect(h.vm.state == .idle)
    }

    @Test func restoresLastDurationAcrossLaunches() {
        let h1 = Harness()
        h1.vm.minutes = 7
        h1.vm.start()
        let vm2 = TimerViewModel(store: h1.store, notifier: h1.notifier, time: h1.time, scheduler: h1.scheduler)
        #expect(vm2.minutes == 7)
        #expect(vm2.remaining == 420)
    }

    @Test func ignoresCorruptStoredValue() {
        #expect(Harness(stored: -3).vm.minutes == TimerViewModel.defaultMinutes)
        #expect(Harness(stored: .nan).vm.minutes == TimerViewModel.defaultMinutes)
    }

    @Test func invalidMinutesCannotStart() {
        let h = Harness()
        h.vm.minutes = 0
        h.vm.start()
        #expect(h.vm.state == .idle)
        #expect(h.store.loadMinutes() == nil)
    }

    @Test func tickUpdatesRemaining() {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(15)
        h.vm.tick()
        #expect(h.vm.remaining == 45)
        #expect(h.scheduler.running)
    }

    @Test func pauseStopsTickingAndResumeRestarts() {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(20)
        h.vm.pause()
        #expect(h.vm.state == .paused(remaining: 40))
        #expect(!h.scheduler.running)
        h.time.advance(100)
        h.vm.resume()
        #expect(h.scheduler.running)
        h.time.advance(10)
        h.vm.tick()
        #expect(h.vm.remaining == 30)
    }

    @Test func resumeWhenNotPausedDoesNothing() {
        let h = Harness()
        h.vm.resume()
        #expect(h.vm.state == .idle)
        #expect(h.scheduler.startCount == 0)
    }

    @Test func resetReturnsToIdle() {
        let h = Harness()
        h.vm.minutes = 2
        h.vm.start()
        h.time.advance(30)
        h.vm.tick()
        h.vm.reset()
        #expect(h.vm.state == .idle)
        #expect(h.vm.remaining == 120)
        #expect(!h.scheduler.running)
    }

    @Test func notifiesOnceAtZero() async {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(60)
        h.vm.tick()
        h.vm.tick()
        await h.settle()
        #expect(h.vm.state == .finished)
        #expect(h.vm.remaining == 0)
        #expect(h.notifier.count == 1)
        #expect(!h.scheduler.running)
    }

    @Test func noNotificationWhenResetBeforeZero() async {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(59)
        h.vm.tick()
        h.vm.reset()
        h.time.advance(10)
        h.vm.tick()
        await h.settle()
        #expect(h.notifier.count == 0)
    }

    @Test func noNotificationWhilePaused() async {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(30)
        h.vm.pause()
        h.time.advance(600)
        h.vm.tick()
        await h.settle()
        #expect(h.notifier.count == 0)
    }

    @Test func notificationFailureIsSurfaced() async {
        let h = Harness()
        h.notifier.shouldThrow = true
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(60)
        h.vm.tick()
        await h.settle()
        #expect(h.vm.notificationError as? NotificationError == .permissionDenied)
    }

    @Test func canRestartAfterFinish() {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(60)
        h.vm.tick()
        #expect(h.vm.canStart)
        h.vm.start()
        #expect(h.vm.state != .finished)
    }

    @Test func startWhileRunningIsIgnored() {
        let h = Harness()
        h.vm.minutes = 1
        h.vm.start()
        h.time.advance(30)
        h.vm.start()
        #expect(h.scheduler.startCount == 1)
        h.vm.tick()
        #expect(h.vm.remaining == 30)
    }
}
