/// A monotonic clock the timer reads and sleeps on.
///
/// Injected so tests can move time by hand instead of waiting.
@MainActor
public protocol TimeSource {
    /// Time elapsed on a monotonic clock since an arbitrary fixed origin.
    func now() -> Duration
    /// Suspends for `duration`.
    /// - Throws: `CancellationError` if the calling task is cancelled.
    func sleep(for duration: Duration) async throws
}

/// The production ``TimeSource``, backed by `ContinuousClock`.
///
/// `ContinuousClock` keeps counting while the Mac sleeps, so a countdown that
/// ends during sleep is finished on wake instead of resuming where it left off.
public struct ContinuousTimeSource: TimeSource {
    private let clock = ContinuousClock()
    private let origin: ContinuousClock.Instant

    /// Creates a time source whose origin is the moment of creation.
    public init() {
        origin = clock.now
    }

    /// Time since this source was created.
    public func now() -> Duration {
        origin.duration(to: clock.now)
    }

    /// Sleeps on the continuous clock.
    public func sleep(for duration: Duration) async throws {
        try await clock.sleep(for: duration)
    }
}
