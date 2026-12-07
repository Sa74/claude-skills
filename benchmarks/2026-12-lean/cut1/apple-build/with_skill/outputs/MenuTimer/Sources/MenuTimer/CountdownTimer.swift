import Foundation
import Observation

/// Lifecycle of a countdown.
public enum TimerState: Sendable, Equatable {
    /// No countdown is active. `remaining` shows the last duration.
    case idle
    /// Counting down.
    case running
    /// Suspended with time left.
    case paused
    /// Reached zero.
    case finished
}

/// Errors thrown by `CountdownTimer`.
public enum CountdownTimerError: Error, Sendable, Equatable {
    /// The requested duration is outside `CountdownTimer.allowedMinutes`.
    case invalidDuration(minutes: Int)
}

/// View model for a menu bar countdown timer.
///
/// Remaining time is derived from a deadline on a monotonic clock, so it stays correct
/// when ticks are delayed (for example across system sleep) and never drifts.
@MainActor
@Observable
public final class CountdownTimer {
    /// Durations accepted by `start(minutes:)`: 1 minute to 24 hours.
    public nonisolated static let allowedMinutes = 1...1440
    /// Duration used on first launch, before anything was saved.
    public nonisolated static let defaultMinutes = 25

    /// Current lifecycle state.
    public private(set) var state: TimerState = .idle
    /// Time left. While idle it equals the last duration used.
    public private(set) var remaining: Duration
    /// The last duration started, in minutes. Restored from the store at launch.
    public private(set) var lastDurationMinutes: Int
    /// The most recent notification failure, or `nil`. Cleared when a new countdown starts.
    public private(set) var notificationError: (any Error)?

    /// Remaining whole seconds, rounded up, for display (00:01 until it hits zero).
    public var remainingSeconds: Int {
        let components = remaining.components
        let whole = Int(components.seconds)
        return components.attoseconds > 0 ? whole + 1 : whole
    }

    private let store: any DurationStore
    private let notifier: any TimerNotifier
    private let now: @MainActor () -> ContinuousClock.Instant
    private let sleep: @MainActor (Duration) async throws -> Void
    private let tickInterval: Duration

    private var deadline: ContinuousClock.Instant?
    /// The task driving ticks. Internal so tests can await completion.
    private(set) var tickTask: Task<Void, Never>?

    /// Creates a timer.
    /// - Parameters:
    ///   - store: Where the last duration is persisted.
    ///   - notifier: Posts the "Time's up" notification.
    ///   - now: Monotonic time source. Override in tests.
    ///   - sleep: Suspends between ticks. Override in tests.
    ///   - tickInterval: Delay between display updates.
    public init(
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimerNotifier = SystemTimerNotifier(),
        now: @escaping @MainActor () -> ContinuousClock.Instant = { ContinuousClock.now },
        sleep: @escaping @MainActor (Duration) async throws -> Void = { try await ContinuousClock().sleep(for: $0) },
        tickInterval: Duration = .milliseconds(250)
    ) {
        self.store = store
        self.notifier = notifier
        self.now = now
        self.sleep = sleep
        self.tickInterval = tickInterval
        let minutes = store.loadMinutes() ?? Self.defaultMinutes
        self.lastDurationMinutes = minutes
        self.remaining = .seconds(minutes * 60)
    }

    /// Starts a countdown, replacing any running or paused one, and remembers the duration.
    /// - Parameter minutes: Length in minutes; must be in `allowedMinutes`.
    /// - Throws: `CountdownTimerError.invalidDuration` if out of range. State is unchanged.
    public func start(minutes: Int) throws {
        guard Self.allowedMinutes.contains(minutes) else {
            throw CountdownTimerError.invalidDuration(minutes: minutes)
        }
        tickTask?.cancel()
        lastDurationMinutes = minutes
        store.saveMinutes(minutes)
        notificationError = nil
        remaining = .seconds(minutes * 60)
        run()
        requestNotificationAuthorization()
    }

    /// Pauses a running countdown. No effect in other states.
    public func pause() {
        guard state == .running else { return }
        tickTask?.cancel()
        tickTask = nil
        updateRemaining()
        deadline = nil
        state = .paused
    }

    /// Resumes a paused countdown. No effect in other states.
    public func resume() {
        guard state == .paused else { return }
        run()
    }

    /// Stops the countdown and returns to idle showing the last duration.
    public func reset() {
        tickTask?.cancel()
        tickTask = nil
        deadline = nil
        state = .idle
        remaining = .seconds(lastDurationMinutes * 60)
    }

    // MARK: - Private

    private func run() {
        deadline = now() + remaining
        state = .running
        tickTask = Task { [weak self] in
            await self?.tickLoop()
        }
    }

    private func tickLoop() async {
        while !Task.isCancelled {
            updateRemaining()
            if remaining <= .zero {
                await finish()
                return
            }
            do {
                try await sleep(tickInterval)
            } catch {
                return // Cancelled by pause, reset or restart.
            }
        }
    }

    private func updateRemaining() {
        guard let deadline else { return }
        remaining = max(.zero, deadline - now())
    }

    private func finish() async {
        deadline = nil
        remaining = .zero
        state = .finished
        do {
            try await notifier.postTimeUp()
        } catch {
            notificationError = error
        }
    }

    private func requestNotificationAuthorization() {
        let notifier = notifier
        Task { [weak self] in
            do {
                _ = try await notifier.requestAuthorization()
            } catch {
                self?.notificationError = error
            }
        }
    }
}
