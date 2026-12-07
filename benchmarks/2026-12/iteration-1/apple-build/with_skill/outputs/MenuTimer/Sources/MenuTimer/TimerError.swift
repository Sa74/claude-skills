/// Errors thrown by ``TimerViewModel`` when a request cannot be honoured.
public enum TimerError: Error, Sendable, Equatable {
    /// The requested duration is outside ``TimerViewModel/allowedMinutes``.
    case invalidDuration(minutes: Int)
    /// A countdown is already running or paused; reset it before starting a new one.
    case countdownInProgress
}

/// Errors thrown by a ``TimerNotifier``.
public enum TimerNotifierError: Error, Sendable, Equatable {
    /// The user has not allowed notifications for the app.
    case notAuthorized
}
