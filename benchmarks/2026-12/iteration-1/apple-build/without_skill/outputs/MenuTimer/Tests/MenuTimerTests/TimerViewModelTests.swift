import Foundation
import Testing
@testable import MenuTimer

@MainActor
struct TimerViewModelTests {
    let clock = ManualClock()
    let store = MemoryStore()
    let notifier = SpyNotifier()

    func make(store: MemoryStore? = nil) -> TimerViewModel {
        TimerViewModel(clock: clock, store: store ?? self.store, notifier: notifier)
    }

    @Test func defaultsTo25MinutesWhenNothingSaved() {
        let vm = make()
        #expect(vm.durationMinutes == 25)
        #expect(vm.remaining == .seconds(1500))
        #expect(vm.state == .idle)
    }

    @Test func loadsLastDuration() {
        let vm = make(store: MemoryStore(10))
        #expect(vm.durationMinutes == 10)
        #expect(vm.remaining == .seconds(600))
    }

    @Test func clampsCorruptStoredValue() {
        #expect(make(store: MemoryStore(999_999)).durationMinutes == TimerViewModel.maxMinutes)
    }

    @Test func startPersistsDurationAcrossInstances() {
        let vm = make()
        #expect(vm.start(minutes: 7))
        let relaunched = make()
        #expect(relaunched.durationMinutes == 7)
    }

    @Test func rejectsOutOfRangeMinutes() {
        let vm = make()
        #expect(!vm.start(minutes: 0))
        #expect(!vm.start(minutes: -3))
        #expect(!vm.start(minutes: TimerViewModel.maxMinutes + 1))
        #expect(vm.state == .idle)
        #expect(store.loadMinutes() == nil)
    }

    @Test func countsDown() async {
        let vm = make()
        vm.start(minutes: 1)
        #expect(vm.state == .running)
        await clock.advance(by: .seconds(20))
        #expect(vm.remaining == .seconds(40))
        vm.reset()
    }

    @Test func pauseFreezesRemaining() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(10))
        vm.pause()
        #expect(vm.state == .paused)
        #expect(vm.remaining == .seconds(50))
        await clock.advance(by: .seconds(30))
        #expect(vm.remaining == .seconds(50))
        #expect(clock.sleeperCount == 0)
    }

    @Test func resumeContinuesFromPausedRemaining() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(10))
        vm.pause()
        await clock.advance(by: .seconds(100))
        vm.resume()
        #expect(vm.state == .running)
        await clock.advance(by: .seconds(20))
        #expect(vm.remaining == .seconds(30))
        vm.reset()
    }

    @Test func pauseAndResumeAreNoOpsInWrongState() {
        let vm = make()
        vm.pause()
        vm.resume()
        #expect(vm.state == .idle)
        vm.start(minutes: 1)
        vm.resume()
        #expect(vm.state == .running)
        vm.reset()
    }

    @Test func resetReturnsToFullDuration() async {
        let vm = make()
        vm.start(minutes: 2)
        await clock.advance(by: .seconds(30))
        vm.reset()
        #expect(vm.state == .idle)
        #expect(vm.remaining == .seconds(120))
        #expect(clock.sleeperCount == 0)
    }

    @Test func resetWhilePausedWorks() async {
        let vm = make()
        vm.start(minutes: 2)
        await clock.advance(by: .seconds(30))
        vm.pause()
        vm.reset()
        #expect(vm.state == .idle)
        #expect(vm.remaining == .seconds(120))
    }

    @Test func finishesAtZeroAndNotifiesOnce() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(59))
        #expect(vm.state == .running)
        #expect(notifier.count == 0)
        await clock.advance(by: .seconds(1))
        #expect(vm.state == .finished)
        #expect(vm.remaining == .zero)
        #expect(notifier.count == 1)
        await clock.advance(by: .seconds(60))
        #expect(notifier.count == 1)
    }

    @Test func pausedTimerNeverNotifies() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(30))
        vm.pause()
        await clock.advance(by: .seconds(600))
        #expect(notifier.count == 0)
    }

    @Test func restartAfterFinishRunsAgain() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(60))
        #expect(vm.state == .finished)
        vm.start()
        #expect(vm.state == .running)
        #expect(vm.remaining == .seconds(60))
        await clock.advance(by: .seconds(60))
        #expect(notifier.count == 2)
    }

    @Test func startWhileRunningRestarts() async {
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(30))
        vm.start(minutes: 5)
        #expect(vm.remaining == .seconds(300))
        await clock.settle()
        #expect(clock.sleeperCount == 1)
        vm.reset()
    }

    @Test func notificationFailureIsSurfaced() async {
        notifier.failure = NotifierError.notAuthorized
        let vm = make()
        vm.start(minutes: 1)
        await clock.advance(by: .seconds(60))
        #expect(vm.state == .finished)
        #expect(vm.notificationError != nil)
    }

    @Test func setDurationOnlyWhenInactive() {
        let vm = make()
        #expect(vm.setDuration(minutes: 15))
        #expect(vm.remaining == .seconds(900))
        #expect(store.loadMinutes() == 15)
        vm.start()
        #expect(!vm.setDuration(minutes: 20))
        #expect(vm.durationMinutes == 15)
        vm.reset()
    }
}

struct UserDefaultsDurationStoreTests {
    private func makeDefaults() -> UserDefaults {
        let name = "MenuTimerTests-\(UUID().uuidString)"
        let d = UserDefaults(suiteName: name)!
        d.removePersistentDomain(forName: name)
        return d
    }

    @Test func roundTrips() {
        let store = UserDefaultsDurationStore(defaults: makeDefaults())
        #expect(store.loadMinutes() == nil)
        store.save(minutes: 12)
        #expect(store.loadMinutes() == 12)
    }

    @Test func ignoresNonPositiveStoredValue() {
        let store = UserDefaultsDurationStore(defaults: makeDefaults())
        store.save(minutes: 0)
        #expect(store.loadMinutes() == nil)
    }
}
