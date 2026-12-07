import Foundation
import Observation

/// View model for the menu bar timer.
@MainActor
@Observable
public final class TimerViewModel {
    /// Default duration (minutes) when none is stored.
    public static let defaultMinutes: Double = 25

    /// Duration in minutes that Start will use. Persisted whenever a countdown starts.
    public var minutes: Double
    /// Seconds remaining, refreshed on each tick.
    public private(set) var remaining: TimeInterval
    /// Current lifecycle state.
    public private(set) var state: CountdownTimer.State
    /// Last notification error, if delivery failed.
    public private(set) var notificationError: (any Error)?

    @ObservationIgnored private var timer: CountdownTimer
    @ObservationIgnored private let store: any DurationStore
    @ObservationIgnored private let notifier: any TimerNotifier
    @ObservationIgnored private let time: any TimeSource
    @ObservationIgnored private let scheduler: any TickScheduler

    /// Creates a view model, restoring the last used duration from `store`.
    public init(
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimerNotifier = LocalNotificationNotifier(),
        time: any TimeSource = SystemTimeSource(),
        scheduler: any TickScheduler = TaskTickScheduler()
    ) {
        self.store = store
        self.notifier = notifier
        self.time = time
        self.scheduler = scheduler
        let stored = store.loadMinutes()
        let initial = (stored.map { $0.isFinite && $0 > 0 ? $0 : nil } ?? nil) ?? Self.defaultMinutes
        self.minutes = initial
        self.timer = CountdownTimer(duration: initial * 60)
        self.remaining = initial * 60
        self.state = .idle
    }

    /// Whether Start can be invoked: idle or finished, with a positive finite duration.
    public var canStart: Bool {
        guard minutes.isFinite, minutes > 0 else { return false }
        switch state {
        case .idle, .finished: return true
        case .running, .paused: return false
        }
    }

    /// Starts a countdown from `minutes` and remembers the value.
    public func start() {
        guard canStart else { return }
        store.save(minutes: minutes)
        timer.start(duration: minutes * 60, at: time.now)
        scheduler.start { [weak self] in self?.tick() }
        sync()
    }

    /// Pauses a running countdown.
    public func pause() {
        timer.pause(at: time.now)
        scheduler.stop()
        sync()
    }

    /// Resumes a paused countdown.
    public func resume() {
        guard case .paused = state else { return }
        timer.resume(at: time.now)
        scheduler.start { [weak self] in self?.tick() }
        sync()
    }

    /// Stops any countdown and returns to idle with the current `minutes`.
    public func reset() {
        scheduler.stop()
        timer = CountdownTimer(duration: minutes.isFinite && minutes > 0 ? minutes * 60 : 0)
        notificationError = nil
        sync()
    }

    /// Advances the countdown; called by the scheduler. Posts the notification once at zero.
    public func tick() {
        let finished = timer.update(at: time.now)
        sync()
        guard finished else { return }
        scheduler.stop()
        let notifier = notifier
        Task { @MainActor [weak self] in
            do {
                try await notifier.notifyTimeUp()
            } catch {
                self?.notificationError = error
            }
        }
    }

    private func sync() {
        state = timer.state
        remaining = timer.remaining(at: time.now)
    }
}
