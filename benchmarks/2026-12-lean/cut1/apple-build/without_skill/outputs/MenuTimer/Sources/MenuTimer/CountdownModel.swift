import Foundation
import Observation

/// Countdown state.
public enum CountdownState: Equatable, Sendable {
    case idle
    case running
    case paused
    case finished
}

/// View-model for the menu bar countdown timer.
///
/// Remaining time is derived from a deadline, not by decrementing, so it stays
/// accurate if ticks are delayed (e.g. system sleep).
@MainActor
@Observable
public final class CountdownModel {
    public static let defaultMinutes = 25
    public static let maxMinutes = 24 * 60

    /// Duration in minutes used by the next `start()`. Persisted when started.
    public private(set) var durationMinutes: Int
    public private(set) var state: CountdownState = .idle
    /// Seconds left, rounded up so the display shows 0 only when finished.
    public private(set) var remainingSeconds: Int

    @ObservationIgnored private let store: any DurationStore
    @ObservationIgnored private let notifier: any TimerNotifier
    @ObservationIgnored private let clock: any TimerClock
    @ObservationIgnored private let scheduler: any TickScheduler
    @ObservationIgnored private var deadline: Date?
    @ObservationIgnored private var pausedRemaining: TimeInterval = 0
    @ObservationIgnored private var ticker: (any TickCancellable)?

    public init(
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimerNotifier = LocalTimerNotifier(),
        clock: any TimerClock = SystemClock(),
        scheduler: any TickScheduler = TaskTickScheduler()
    ) {
        self.store = store
        self.notifier = notifier
        self.clock = clock
        self.scheduler = scheduler
        let saved = store.loadMinutes().flatMap { Self.isValid($0) ? $0 : nil } ?? Self.defaultMinutes
        self.durationMinutes = saved
        self.remainingSeconds = saved * 60
    }

    /// Sets the duration while idle or finished. Ignored if invalid or a countdown is active.
    /// - Returns: `true` if applied.
    @discardableResult
    public func setDuration(minutes: Int) -> Bool {
        guard Self.isValid(minutes), state == .idle || state == .finished else { return false }
        durationMinutes = minutes
        remainingSeconds = minutes * 60
        state = .idle
        return true
    }

    /// Starts a fresh countdown from `minutes` (or the current duration) and remembers it.
    /// Ignored if the value is invalid or a countdown is running/paused.
    /// - Returns: `true` if started.
    @discardableResult
    public func start(minutes: Int? = nil) -> Bool {
        guard state == .idle || state == .finished else { return false }
        let m = minutes ?? durationMinutes
        guard Self.isValid(m) else { return false }
        durationMinutes = m
        store.saveMinutes(m)
        begin(remaining: TimeInterval(m * 60))
        return true
    }

    public func pause() {
        guard state == .running, let deadline else { return }
        pausedRemaining = max(0, deadline.timeIntervalSince(clock.now))
        stopTicker()
        self.deadline = nil
        remainingSeconds = Int(pausedRemaining.rounded(.up))
        state = .paused
    }

    public func resume() {
        guard state == .paused else { return }
        begin(remaining: pausedRemaining)
    }

    /// Cancels any countdown and restores the full duration.
    public func reset() {
        stopTicker()
        deadline = nil
        pausedRemaining = 0
        remainingSeconds = durationMinutes * 60
        state = .idle
    }

    /// Recomputes remaining time; called by the scheduler, and safe to call manually (e.g. on wake).
    public func tick() {
        guard state == .running, let deadline else { return }
        let left = deadline.timeIntervalSince(clock.now)
        if left <= 0 {
            finish()
        } else {
            remainingSeconds = Int(left.rounded(.up))
        }
    }

    private func begin(remaining: TimeInterval) {
        deadline = clock.now.addingTimeInterval(remaining)
        remainingSeconds = Int(remaining.rounded(.up))
        state = .running
        stopTicker()
        ticker = scheduler.schedule(interval: 0.5) { [weak self] in self?.tick() }
    }

    private func finish() {
        stopTicker()
        deadline = nil
        pausedRemaining = 0
        remainingSeconds = 0
        state = .finished
        let notifier = notifier
        Task { await notifier.postTimeUp() }
    }

    private func stopTicker() {
        ticker?.cancel()
        ticker = nil
    }

    private static func isValid(_ minutes: Int) -> Bool {
        (1...maxMinutes).contains(minutes)
    }
}
