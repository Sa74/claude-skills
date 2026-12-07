/// Where a countdown is in its lifecycle.
public enum TimerPhase: Sendable, Equatable {
    /// No countdown is active. The timer shows the selected duration.
    case idle
    /// The countdown is ticking down.
    case running
    /// The countdown is suspended and keeps its remaining time.
    case paused
    /// The countdown reached zero.
    case finished
}
