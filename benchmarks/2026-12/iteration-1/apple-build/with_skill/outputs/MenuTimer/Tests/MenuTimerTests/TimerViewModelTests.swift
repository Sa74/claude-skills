import Foundation
import Testing
@testable import MenuTimer

@MainActor
@Suite("TimerViewModel")
struct TimerViewModelTests {
    let time = ManualTimeSource()
    let store = InMemoryDurationStore()
    let notifier = RecordingNotifier()

    private func makeModel(store override: InMemoryDurationStore? = nil) -> TimerViewModel {
        TimerViewModel(timeSource: time, store: override ?? store, notifier: notifier)
    }

    // MARK: Initial state

    @Test("Starts idle with the default duration when nothing was saved")
    func initialDefault() {
        let model = makeModel()
        #expect(model.phase == .idle)
        #expect(model.selectedMinutes == TimerViewModel.defaultMinutes)
        #expect(model.remaining == .seconds(TimerViewModel.defaultMinutes * 60))
    }

    @Test("Restores the saved duration")
    func restoresSaved() {
        let model = makeModel(store: InMemoryDurationStore(minutes: 7))
        #expect(model.selectedMinutes == 7)
        #expect(model.remaining == .seconds(420))
    }

    @Test("Ignores a saved duration outside the allowed range", arguments: [0, -5, 1000])
    func ignoresOutOfRangeSaved(saved: Int) {
        let model = makeModel(store: InMemoryDurationStore(minutes: saved))
        #expect(model.selectedMinutes == TimerViewModel.defaultMinutes)
    }

    // MARK: Start

    @Test("Start runs, persists the duration and requests notification permission")
    func startRuns() async throws {
        let model = makeModel()
        try model.start(minutes: 5)
        await settle()
        #expect(model.phase == .running)
        #expect(model.remaining == .seconds(300))
        #expect(store.minutes == 5)
        #expect(notifier.authorizationRequests == 1)
    }

    @Test("Start rejects durations outside the allowed range", arguments: [0, -1, 1000])
    func startRejectsInvalid(minutes: Int) {
        let model = makeModel()
        #expect(throws: TimerError.invalidDuration(minutes: minutes)) {
            try model.start(minutes: minutes)
        }
        #expect(model.phase == .idle)
        #expect(store.saveCount == 0)
    }

    @Test("Start accepts the range boundaries", arguments: [1, 999])
    func startAcceptsBoundaries(minutes: Int) throws {
        let model = makeModel()
        try model.start(minutes: minutes)
        #expect(model.phase == .running)
        model.reset()
    }

    @Test("Start while running or paused throws and changes nothing")
    func startWhileActive() async throws {
        let model = makeModel()
        try model.start(minutes: 5)
        #expect(throws: TimerError.countdownInProgress) { try model.start(minutes: 9) }
        model.pause()
        #expect(throws: TimerError.countdownInProgress) { try model.start(minutes: 9) }
        #expect(store.minutes == 5)
        #expect(model.selectedMinutes == 5)
    }

    @Test("A failed authorization request is surfaced, not swallowed")
    func authorizationFailureSurfaced() async throws {
        notifier.authorizationError = TimerNotifierError.notAuthorized
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        #expect(model.notificationError as? TimerNotifierError == .notAuthorized)
        #expect(model.phase == .running)
    }

    // MARK: Ticking

    @Test("Remaining time follows the clock")
    func ticks() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(10))
        #expect(model.remaining == .seconds(50))
        #expect(model.formattedRemaining == "00:50")
    }

    @Test("A single large clock jump does not drift")
    func largeJump() async throws {
        let model = makeModel()
        try model.start(minutes: 2)
        await settle()
        await time.advance(by: .seconds(90) + .milliseconds(500))
        #expect(model.remaining == .milliseconds(29_500))
        #expect(model.phase == .running)
    }

    // MARK: Finish

    @Test("Reaching zero finishes and posts exactly one notification")
    func finishes() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(59))
        #expect(notifier.postCount == 0)
        await time.advance(by: .seconds(1))
        #expect(model.phase == .finished)
        #expect(model.remaining == .zero)
        #expect(notifier.postCount == 1)
        await time.advance(by: .seconds(120))
        #expect(notifier.postCount == 1)
    }

    @Test("A failed notification is surfaced but the timer still finishes")
    func postFailureSurfaced() async throws {
        notifier.postError = TimerNotifierError.notAuthorized
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(60))
        #expect(model.phase == .finished)
        #expect(model.notificationError as? TimerNotifierError == .notAuthorized)
    }

    @Test("A new countdown can start after one finished")
    func restartAfterFinish() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(60))
        try model.start(minutes: 2)
        await settle()
        #expect(model.phase == .running)
        #expect(model.remaining == .seconds(120))
        #expect(model.notificationError == nil)
    }

    // MARK: Pause / resume

    @Test("Pause freezes the remaining time")
    func pauseFreezes() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(20))
        model.pause()
        #expect(model.phase == .paused)
        #expect(model.remaining == .seconds(40))
        await time.advance(by: .seconds(300))
        #expect(model.remaining == .seconds(40))
        #expect(model.phase == .paused)
        #expect(notifier.postCount == 0)
    }

    @Test("Pause keeps the exact remaining time between ticks")
    func pauseBetweenTicks() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .milliseconds(100))
        model.pause()
        #expect(model.remaining == .milliseconds(59_900))
    }

    @Test("Resume continues from the paused time and finishes on schedule")
    func resumeContinues() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(20))
        model.pause()
        await time.advance(by: .seconds(100))
        model.resume()
        await settle()
        #expect(model.phase == .running)
        await time.advance(by: .seconds(39))
        #expect(model.phase == .running)
        #expect(model.remaining == .seconds(1))
        await time.advance(by: .seconds(1))
        #expect(model.phase == .finished)
        #expect(notifier.postCount == 1)
    }

    @Test("Pause and resume are no-ops outside their phases")
    func invalidTransitionsAreNoOps() {
        let model = makeModel()
        model.pause()
        #expect(model.phase == .idle)
        model.resume()
        #expect(model.phase == .idle)
    }

    @Test("Rapid pause/resume cycles post one notification, not several")
    func pauseResumeCycles() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        for _ in 0..<5 {
            model.pause()
            model.resume()
        }
        await settle()
        await time.advance(by: .seconds(60))
        #expect(model.phase == .finished)
        #expect(notifier.postCount == 1)
    }

    // MARK: Reset

    @Test("Reset while running returns to idle with the selected duration and never notifies")
    func resetWhileRunning() async throws {
        let model = makeModel()
        try model.start(minutes: 3)
        await settle()
        await time.advance(by: .seconds(30))
        model.reset()
        #expect(model.phase == .idle)
        #expect(model.remaining == .seconds(180))
        await time.advance(by: .seconds(600))
        #expect(model.phase == .idle)
        #expect(notifier.postCount == 0)
    }

    @Test("Reset from paused and from finished returns to idle")
    func resetFromOtherPhases() async throws {
        let model = makeModel()
        try model.start(minutes: 1)
        await settle()
        model.pause()
        model.reset()
        #expect(model.phase == .idle)
        try model.start(minutes: 1)
        await settle()
        await time.advance(by: .seconds(60))
        #expect(model.phase == .finished)
        model.reset()
        #expect(model.phase == .idle)
        #expect(model.remaining == .seconds(60))
    }

    // MARK: Persistence across launches

    @Test("The last duration survives a new instance")
    func persistenceAcrossLaunches() throws {
        let first = makeModel()
        try first.start(minutes: 12)
        let second = makeModel()
        #expect(second.selectedMinutes == 12)
        #expect(second.remaining == .seconds(720))
    }

    // MARK: Formatting

    @Test(
        "formattedRemaining rounds up to whole seconds",
        arguments: [
            (Duration.seconds(0), "00:00"),
            (Duration.milliseconds(1), "00:01"),
            (Duration.milliseconds(59_100), "01:00"),
            (Duration.seconds(61), "01:01"),
            (Duration.seconds(600), "10:00"),
            (Duration.seconds(999 * 60), "999:00")
        ]
    )
    func formatting(remaining: Duration, expected: String) async throws {
        // Drive the model to the target remaining value: start, then advance.
        let model = makeModel()
        try model.start(minutes: 999)
        await settle()
        await time.advance(by: .seconds(999 * 60) - remaining)
        #expect(model.formattedRemaining == expected)
    }
}
