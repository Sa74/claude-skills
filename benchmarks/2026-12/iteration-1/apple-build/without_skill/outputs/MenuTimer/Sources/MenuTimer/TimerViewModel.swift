import Foundation
import Observation

/// Lifecycle of the countdown.
public enum TimerState: Equatable, Sendable {
    case idle
    case running
    case paused
    case finished
}

/// Countdown model for the menu bar timer.
///
/// Remaining time is derived from a deadline on the injected clock, so it stays
/// correct across sleep/wake and tick jitter. A single task wakes once per second
/// (or at the deadline, whichever is first) to refresh `remaining`.
@MainActor
@Observable
public final class TimerViewModel {
    /// Longest accepted duration, in minutes.
    public static let maxMinutes = 24 * 60

    /// Current lifecycle state.
    public private(set) var state: TimerState = .idle
    /// Time left. Equals the full duration while idle; zero once finished.
    public private(set) var remaining: Duration
    /// Duration of the current/next countdown, in minutes.
    public private(set) var durationMinutes: Int
    /// Set when the "Time's up" notification could not be posted.
    public private(set) var notificationError: String?

    @ObservationIgnored private let clock: any TimerClock
    @ObservationIgnored private let store: any DurationStore
    @ObservationIgnored private let notifier: any TimerNotifier
    @ObservationIgnored private var deadline: Duration?
    @ObservationIgnored private var ticker: Task<Void, Never>?

    /// Default duration when nothing has been saved.
    public static let defaultMinutes = 25

    /// - Parameters:
    ///   - clock: Time source; inject a manual clock in tests.
    ///   - store: Persistence for the last-used duration.
    ///   - notifier: Posts the completion notification.
    public init(
        clock: any TimerClock = SystemTimerClock(),
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimerNotifier = SystemTimerNotifier()
    ) {
        self.clock = clock
        self.store = store
        self.notifier = notifier
        let minutes = store.loadMinutes().map { min(max($0, 1), Self.maxMinutes) } ?? Self.defaultMinutes
        self.durationMinutes = minutes
        self.remaining = .seconds(minutes * 60)
    }

    /// Sets the duration without starting. Ignored unless idle or finished.
    /// - Returns: `false` if the value is out of range (1...`maxMinutes`) or the timer is active.
    @discardableResult
    public func setDuration(minutes: Int) -> Bool {
        guard (1...Self.maxMinutes).contains(minutes), state == .idle || state == .finished else { return false }
        durationMinutes = minutes
        remaining = .seconds(minutes * 60)
        state = .idle
        store.save(minutes: minutes)
        return true
    }

    /// Starts a new countdown from `minutes` and remembers it as the last duration.
    /// Restarts if already running or paused.
    /// - Returns: `false` if `minutes` is out of range (1...`maxMinutes`).
    @discardableResult
    public func start(minutes: Int) -> Bool {
        guard (1...Self.maxMinutes).contains(minutes) else { return false }
        cancelTicker()
        durationMinutes = minutes
        store.save(minutes: minutes)
        begin(for: .seconds(minutes * 60))
        return true
    }

    /// Starts using the current (last-used) duration.
    public func start() {
        _ = start(minutes: durationMinutes)
    }

    /// Pauses a running countdown. No-op otherwise.
    public func pause() {
        guard state == .running, let deadline else { return }
        cancelTicker()
        remaining = max(.zero, deadline - clock.now())
        self.deadline = nil
        state = .paused
    }

    /// Resumes a paused countdown. No-op otherwise.
    public func resume() {
        guard state == .paused else { return }
        begin(for: remaining)
    }

    /// Stops and returns to idle with the full last-used duration.
    public func reset() {
        cancelTicker()
        deadline = nil
        remaining = .seconds(durationMinutes * 60)
        state = .idle
    }

    // MARK: - Internals

    private func begin(for span: Duration) {
        let end = clock.now() + span
        deadline = end
        remaining = span
        state = .running
        notificationError = nil
        ticker = Task { [weak self] in
            await self?.runTicker(until: end)
        }
    }

    private func runTicker(until end: Duration) async {
        while !Task.isCancelled {
            let left = end - clock.now()
            if left <= .zero { break }
            remaining = left
            do {
                try await clock.sleep(for: min(left, .seconds(1)))
            } catch {
                return // cancelled by pause/reset/restart
            }
        }
        guard !Task.isCancelled else { return }
        finish()
    }

    private func finish() {
        ticker = nil
        deadline = nil
        remaining = .zero
        state = .finished
        let notifier = self.notifier
        Task { [weak self] in
            do {
                try await notifier.notifyTimeUp()
            } catch {
                self?.notificationError = String(describing: error)
            }
        }
    }

    private func cancelTicker() {
        ticker?.cancel()
        ticker = nil
    }
}
