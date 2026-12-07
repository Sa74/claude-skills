import Foundation
import UserNotifications

/// Persists the last countdown duration across launches.
public protocol DurationStore: Sendable {
    /// The last duration the user started, in seconds, or `nil` if none was saved.
    func loadLastDuration() -> TimeInterval?
    /// Saves the duration, in seconds, to restore on the next launch.
    func saveLastDuration(_ seconds: TimeInterval)
}

/// A ``DurationStore`` backed by `UserDefaults`.
public struct UserDefaultsDurationStore: DurationStore {
    private nonisolated(unsafe) let defaults: UserDefaults
    private let key: String

    /// Creates a store.
    /// - Parameters:
    ///   - defaults: The defaults database to use.
    ///   - key: The key the duration is stored under.
    public init(defaults: UserDefaults = .standard, key: String = "MenuTimer.lastDurationSeconds") {
        self.defaults = defaults
        self.key = key
    }

    /// Returns the saved duration in seconds, or `nil` if unset or not positive.
    public func loadLastDuration() -> TimeInterval? {
        let value = defaults.double(forKey: key)
        return value > 0 ? value : nil
    }

    /// Saves the duration in seconds.
    public func saveLastDuration(_ seconds: TimeInterval) {
        defaults.set(seconds, forKey: key)
    }
}

/// Posts the "Time's up" notification.
public protocol TimeUpNotifier: Sendable {
    /// Asks the user for permission to post notifications. Returns whether it was granted.
    func requestAuthorization() async throws -> Bool
    /// Posts the "Time's up" notification immediately.
    func postTimeUp() async throws
}

/// A ``TimeUpNotifier`` that posts through `UNUserNotificationCenter`.
public struct SystemTimeUpNotifier: TimeUpNotifier {
    /// Creates a notifier for the current process's notification center.
    public init() {}

    /// Requests alert and sound authorization from the system.
    public func requestAuthorization() async throws -> Bool {
        try await UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound])
    }

    /// Posts the notification immediately with no trigger.
    public func postTimeUp() async throws {
        let content = UNMutableNotificationContent()
        content.title = "Time's up"
        content.sound = .default
        let request = UNNotificationRequest(identifier: UUID().uuidString, content: content, trigger: nil)
        try await UNUserNotificationCenter.current().add(request)
    }
}

/// The clock the timer reads and waits on. Injected so tests control time.
public protocol TimeSource: Sendable {
    /// The current time.
    func now() -> Date
    /// Suspends for the given interval; throws `CancellationError` when cancelled.
    func sleep(for interval: Duration) async throws
}

/// A ``TimeSource`` backed by the system clock.
public struct SystemTimeSource: TimeSource {
    /// Creates a system time source.
    public init() {}

    /// The current system time.
    public func now() -> Date { Date() }

    /// Sleeps using `Task.sleep`.
    public func sleep(for interval: Duration) async throws {
        try await Task.sleep(for: interval)
    }
}
