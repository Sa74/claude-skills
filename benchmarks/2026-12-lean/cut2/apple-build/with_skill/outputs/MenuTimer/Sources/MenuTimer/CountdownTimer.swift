import Foundation
import Observation

/// The lifecycle of a countdown.
public enum TimerState: Equatable, Sendable {
    /// No countdown is active.
    case idle
    /// Counting down.
    case running
    /// Stopped with time left; ``CountdownTimer/resume()`` continues it.
    case paused
    /// Reached zero; the notification has been requested.
    case finished
}

/// A countdown timer that remembers the last duration and notifies at zero.
///
/// Remaining time is derived from an absolute deadline, so it stays correct
/// when ticks are delayed (sleep, a busy main thread).
@MainActor
@Observable
public final class CountdownTimer {
    /// Current lifecycle state.
    public private(set) var state: TimerState = .idle
    /// Seconds left. Equals ``duration`` when idle or reset.
    public private(set) var remaining: TimeInterval
    /// The duration, in seconds, of the current or most recent countdown.
    public private(set) var duration: TimeInterval
    /// The last notification error, or `nil`. Cleared on the next start.
    public private(set) var notificationError: (any Error)?
    /// Whether the user denied notification permission.
    public private(set) var notificationsDenied = false

    /// Default duration, in seconds, when nothing has been saved.
    public static let defaultDuration: TimeInterval = 25 * 60

    private let store: any DurationStore
    private let notifier: any TimeUpNotifier
    private let time: any TimeSource
    private let tickInterval: Duration
    private var deadline: Date?
    private var tickTask: Task<Void, Never>?

    /// Creates a timer, restoring the last saved duration.
    /// - Parameters:
    ///   - store: Where the last duration is persisted.
    ///   - notifier: Posts the "Time's up" notification.
    ///   - time: The clock; defaults to the system clock.
    ///   - tickInterval: How often `remaining` refreshes while running.
    public init(
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimeUpNotifier = SystemTimeUpNotifier(),
        time: any TimeSource = SystemTimeSource(),
        tickInterval: Duration = .milliseconds(250)
    ) {
        self.store = store
        self.notifier = notifier
        self.time = time
        self.tickInterval = tickInterval
        let saved = store.loadLastDuration() ?? Self.defaultDuration
        self.duration = saved
        self.remaining = saved
    }

    /// Starts a new countdown and saves the duration for next launch.
    ///
    /// Ignored if `minutes` is not a finite number greater than zero.
    /// Replaces any countdown already in progress.
    /// - Parameter minutes: Length of the countdown in minutes.
    public func start(minutes: Double) {
        guard minutes.isFinite, minutes > 0 else { return }
        let seconds = minutes * 60
        cancelTicking()
        duration = seconds
        remaining = seconds
        notificationError = nil
        store.saveLastDuration(seconds)
        Task { await requestAuthorization() }
        run(for: seconds)
    }

    /// Pauses a running countdown. No effect in other states.
    public func pause() {
        guard state == .running else { return }
        refresh()
        guard state == .running else { return }
        cancelTicking()
        state = .paused
    }

    /// Resumes a paused countdown. No effect in other states.
    public func resume() {
        guard state == .paused else { return }
        run(for: remaining)
    }

    /// Stops any countdown and restores `remaining` to the full duration.
    public func reset() {
        cancelTicking()
        remaining = duration
        state = .idle
    }

    /// Recomputes `remaining` from the clock; finishes the countdown at zero.
    ///
    /// Called by the tick loop. Exposed so tests can drive time deterministically.
    func refresh() {
        guard state == .running, let deadline else { return }
        let left = deadline.timeIntervalSince(time.now())
        if left > 0 {
            remaining = left
        } else {
            finish()
        }
    }

    private func run(for seconds: TimeInterval) {
        deadline = time.now().addingTimeInterval(seconds)
        state = .running
        tickTask = Task { [weak self, time, tickInterval] in
            while !Task.isCancelled {
                do {
                    try await time.sleep(for: tickInterval)
                } catch {
                    return
                }
                guard let self else { return }
                self.refresh()
                if self.state != .running { return }
            }
        }
    }

    private func finish() {
        cancelTicking()
        remaining = 0
        state = .finished
        Task { await postTimeUp() }
    }

    private func cancelTicking() {
        tickTask?.cancel()
        tickTask = nil
        deadline = nil
    }

    private func requestAuthorization() async {
        do {
            notificationsDenied = try await !notifier.requestAuthorization()
        } catch {
            notificationError = error
        }
    }

    private func postTimeUp() async {
        do {
            try await notifier.postTimeUp()
        } catch {
            notificationError = error
        }
    }
}
