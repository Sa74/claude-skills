import Observation

/// Drives a menu bar countdown: start, pause, resume, reset.
///
/// The remaining time is always derived from a deadline on the injected
/// ``TimeSource``, never by counting ticks, so late or skipped wake-ups cannot
/// make the countdown drift.
@MainActor
@Observable
public final class TimerViewModel {
    /// Countdown lengths accepted by ``start(minutes:)``, in whole minutes.
    public static let allowedMinutes = 1...999
    /// Duration used when nothing has been saved yet.
    public static let defaultMinutes = 25

    private static let tickInterval: Duration = .milliseconds(250)

    /// The current lifecycle phase.
    public private(set) var phase: TimerPhase = .idle
    /// Time left. Equals the selected duration while idle and zero once finished.
    public private(set) var remaining: Duration
    /// The duration the countdown was last started with, or restored from the store.
    public private(set) var selectedMinutes: Int
    /// The last failure from requesting permission or posting the notification, if any.
    public private(set) var notificationError: (any Error)?

    private let timeSource: any TimeSource
    private let store: any DurationStore
    private let notifier: any TimerNotifier
    private var deadline: Duration = .zero
    private var tickTask: Task<Void, Never>?

    /// Creates a view model.
    ///
    /// A saved duration outside ``allowedMinutes`` is ignored in favour of ``defaultMinutes``.
    /// - Parameters:
    ///   - timeSource: Clock the countdown runs on.
    ///   - store: Where the last duration is persisted.
    ///   - notifier: Posts the notification when the countdown ends.
    public init(
        timeSource: any TimeSource = ContinuousTimeSource(),
        store: any DurationStore = UserDefaultsDurationStore(),
        notifier: any TimerNotifier = UserNotificationTimerNotifier()
    ) {
        self.timeSource = timeSource
        self.store = store
        self.notifier = notifier
        let saved = store.loadLastMinutes().flatMap { Self.allowedMinutes.contains($0) ? $0 : nil }
        let minutes = saved ?? Self.defaultMinutes
        selectedMinutes = minutes
        remaining = .seconds(minutes * 60)
    }

    isolated deinit {
        tickTask?.cancel()
    }

    /// The remaining time as `MM:SS`, rounded up to the next whole second.
    ///
    /// Minutes are not capped at 59, so 999 minutes reads `999:00`.
    public var formattedRemaining: String {
        let components = remaining.components
        let wholeSeconds = max(0, components.seconds + (components.attoseconds > 0 ? 1 : 0))
        let minutes = wholeSeconds / 60
        let seconds = wholeSeconds % 60
        return "\(minutes < 10 ? "0" : "")\(minutes):\(seconds < 10 ? "0" : "")\(seconds)"
    }

    /// Starts a countdown and saves `minutes` as the last duration used.
    ///
    /// Allowed from ``TimerPhase/idle`` and ``TimerPhase/finished``.
    /// - Parameter minutes: Length in whole minutes, within ``allowedMinutes``.
    /// - Throws: ``TimerError/invalidDuration(minutes:)`` if out of range, or
    ///   ``TimerError/countdownInProgress`` if running or paused.
    public func start(minutes: Int) throws(TimerError) {
        guard Self.allowedMinutes.contains(minutes) else {
            throw .invalidDuration(minutes: minutes)
        }
        guard phase == .idle || phase == .finished else {
            throw .countdownInProgress
        }
        selectedMinutes = minutes
        store.saveLastMinutes(minutes)
        remaining = .seconds(minutes * 60)
        requestNotificationAuthorization()
        run()
    }

    /// Pauses a running countdown and freezes the remaining time. Does nothing in any other phase.
    public func pause() {
        guard phase == .running else { return }
        tickTask?.cancel()
        tickTask = nil
        remaining = max(.zero, deadline - timeSource.now())
        phase = .paused
    }

    /// Resumes a paused countdown from the remaining time. Does nothing in any other phase.
    public func resume() {
        guard phase == .paused else { return }
        run()
    }

    /// Stops any countdown and returns to ``TimerPhase/idle`` showing ``selectedMinutes``.
    public func reset() {
        tickTask?.cancel()
        tickTask = nil
        phase = .idle
        remaining = .seconds(selectedMinutes * 60)
    }

    // MARK: - Private

    /// Sets the deadline from `remaining` and starts the tick loop.
    private func run() {
        deadline = timeSource.now() + remaining
        phase = .running
        tickTask?.cancel()
        tickTask = Task { [weak self] in
            await self?.tickUntilFinished()
        }
    }

    private func tickUntilFinished() async {
        while !Task.isCancelled {
            let left = deadline - timeSource.now()
            if left <= .zero {
                await finish()
                return
            }
            remaining = left
            do {
                try await timeSource.sleep(for: min(Self.tickInterval, left))
            } catch {
                // Cancellation is the only error sleep throws; pause/reset own the state change.
                return
            }
        }
    }

    private func finish() async {
        remaining = .zero
        phase = .finished
        tickTask = nil
        do {
            try await notifier.postTimeUp()
        } catch {
            notificationError = error
        }
    }

    private func requestNotificationAuthorization() {
        notificationError = nil
        Task { [notifier] in
            do {
                try await notifier.requestAuthorization()
            } catch {
                self.notificationError = error
            }
        }
    }
}
