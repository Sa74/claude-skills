import Foundation
import UserNotifications

/// Posts the "Time's up" notification.
public protocol TimerNotifier: Sendable {
    /// Posts the completion notification. Failures are reported to the caller.
    func notifyTimeUp() async throws
}

/// Errors from the system notifier.
public enum NotifierError: Error, Equatable {
    /// The user has not granted notification permission.
    case notAuthorized
}

/// Local notification via `UNUserNotificationCenter`.
///
/// Requires the host app to be a bundled app; `UNUserNotificationCenter.current()`
/// traps when called from a bare command-line process, so this type is never
/// exercised by the unit tests.
public struct SystemTimerNotifier: TimerNotifier {
    public init() {}

    public func notifyTimeUp() async throws {
        let center = UNUserNotificationCenter.current()
        let granted = try await center.requestAuthorization(options: [.alert, .sound])
        guard granted else { throw NotifierError.notAuthorized }

        let content = UNMutableNotificationContent()
        content.title = "Time's up"
        content.sound = .default
        let request = UNNotificationRequest(
            identifier: UUID().uuidString, content: content, trigger: nil)
        try await center.add(request)
    }
}
