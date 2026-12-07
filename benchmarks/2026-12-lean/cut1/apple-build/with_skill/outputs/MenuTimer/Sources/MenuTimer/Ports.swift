import Foundation
import UserNotifications

/// Persists the last countdown duration across launches.
public protocol DurationStore: Sendable {
    /// The last saved duration in minutes, or `nil` if none was saved or the saved value is invalid.
    func loadMinutes() -> Int?
    /// Saves the duration in minutes.
    func saveMinutes(_ minutes: Int)
}

/// A `DurationStore` backed by `UserDefaults`.
public struct UserDefaultsDurationStore: DurationStore {
    // UserDefaults is documented as thread-safe.
    private nonisolated(unsafe) let defaults: UserDefaults
    private let key: String

    /// Creates a store.
    /// - Parameters:
    ///   - defaults: The defaults database to use.
    ///   - key: The key under which the duration is saved.
    public init(defaults: UserDefaults = .standard, key: String = "MenuTimer.lastDurationMinutes") {
        self.defaults = defaults
        self.key = key
    }

    /// Returns the saved minutes, or `nil` if absent or outside `CountdownTimer.allowedMinutes`.
    public func loadMinutes() -> Int? {
        guard defaults.object(forKey: key) is NSNumber else { return nil }
        let value = defaults.integer(forKey: key)
        return CountdownTimer.allowedMinutes.contains(value) ? value : nil
    }

    /// Saves the duration in minutes.
    public func saveMinutes(_ minutes: Int) {
        defaults.set(minutes, forKey: key)
    }
}

/// Delivers the "Time's up" notification.
public protocol TimerNotifier: Sendable {
    /// Asks the user for permission to post notifications.
    /// - Returns: `true` if notifications are allowed.
    func requestAuthorization() async throws -> Bool
    /// Posts the notification immediately.
    func postTimeUp() async throws
}

/// A `TimerNotifier` that posts local notifications through `UNUserNotificationCenter`.
///
/// The notification center is resolved lazily because `UNUserNotificationCenter.current()`
/// traps in a process that has no app bundle (for example a command-line test host).
public struct SystemTimerNotifier: TimerNotifier {
    /// Creates a notifier.
    public init() {}

    /// Requests alert and sound authorization; returns `true` if granted.
    public func requestAuthorization() async throws -> Bool {
        try await UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound])
    }

    /// Posts an immediate "Time's up" notification.
    public func postTimeUp() async throws {
        let content = UNMutableNotificationContent()
        content.title = "Time's up"
        content.sound = .default
        let request = UNNotificationRequest(
            identifier: "MenuTimer.timeUp.\(UUID().uuidString)",
            content: content,
            trigger: nil
        )
        try await UNUserNotificationCenter.current().add(request)
    }
}
