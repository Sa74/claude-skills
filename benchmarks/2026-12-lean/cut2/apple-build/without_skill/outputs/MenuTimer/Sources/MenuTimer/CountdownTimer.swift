import Foundation

/// Pure countdown state machine. Time is passed in, so it is deterministic and
/// immune to tick drift: remaining time is derived from an absolute deadline.
public struct CountdownTimer: Equatable, Sendable {
    /// Lifecycle state of the countdown.
    public enum State: Equatable, Sendable {
        case idle
        case running(deadline: Date)
        case paused(remaining: TimeInterval)
        case finished
    }

    /// Total duration in seconds the countdown was started with.
    public private(set) var duration: TimeInterval
    /// Current state.
    public private(set) var state: State = .idle

    /// Creates an idle timer with the given duration in seconds (clamped to >= 0).
    public init(duration: TimeInterval) {
        self.duration = max(0, duration)
    }

    /// Seconds left at `now`. Never negative.
    public func remaining(at now: Date) -> TimeInterval {
        switch state {
        case .idle: return duration
        case .running(let deadline): return max(0, deadline.timeIntervalSince(now))
        case .paused(let remaining): return remaining
        case .finished: return 0
        }
    }

    /// Starts a fresh countdown of `duration` seconds. A zero duration is ignored.
    public mutating func start(duration: TimeInterval, at now: Date) {
        let clamped = max(0, duration)
        guard clamped > 0 else { return }
        self.duration = clamped
        state = .running(deadline: now.addingTimeInterval(clamped))
    }

    /// Pauses a running countdown. No-op in any other state.
    public mutating func pause(at now: Date) {
        guard case .running = state else { return }
        let left = remaining(at: now)
        state = left > 0 ? .paused(remaining: left) : .finished
    }

    /// Resumes a paused countdown. No-op in any other state.
    public mutating func resume(at now: Date) {
        guard case .paused(let remaining) = state else { return }
        state = .running(deadline: now.addingTimeInterval(remaining))
    }

    /// Returns to idle with the full duration.
    public mutating func reset() {
        state = .idle
    }

    /// Advances the state machine. Returns `true` exactly once, on the transition to `.finished`.
    @discardableResult
    public mutating func update(at now: Date) -> Bool {
        guard case .running(let deadline) = state, now >= deadline else { return false }
        state = .finished
        return true
    }
}
