import Foundation

/// Monotonic time source, abstracted so tests can control time.
public protocol TimerClock: Sendable {
    /// Monotonic time since an arbitrary fixed origin.
    func now() -> Duration
    /// Suspends for `duration`; throws `CancellationError` if cancelled.
    func sleep(for duration: Duration) async throws
}

/// Production clock backed by `ContinuousClock` (keeps counting through system sleep).
public struct SystemTimerClock: TimerClock {
    private let clock = ContinuousClock()
    private let origin = ContinuousClock.now

    public init() {}

    public func now() -> Duration { origin.duration(to: clock.now) }

    public func sleep(for duration: Duration) async throws {
        try await clock.sleep(for: duration)
    }
}
