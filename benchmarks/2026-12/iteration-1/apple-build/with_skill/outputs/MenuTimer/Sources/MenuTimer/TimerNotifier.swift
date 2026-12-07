import UserNotifications

/// Tells the user that a countdown ended.
@MainActor
public protocol TimerNotifier {
    /// Asks the user for notification permission if it has not been decided yet.
    func requestAuthorization() async throws
    /// Posts the "Time's up" notification now.
    /// - Throws: ``TimerNotifierError/notAuthorized`` if the user has not allowed notifications.
    func postTimeUp() async throws
}

/// The production ``TimerNotifier``, backed by `UNUserNotificationCenter`.
///
/// `UNUserNotificationCenter.current()` traps outside an app bundle, so the
/// center is only resolved when a method is called, never at init.
public struct UserNotificationTimerNotifier: TimerNotifier {
    /// Title of the notification.
    public static let title = "Time's up"

    /// Creates a notifier. Does not touch `UNUserNotificationCenter` yet.
    public init() {}

    /// Requests alert and sound permission. A prior decision is returned without a new prompt.
    public func requestAuthorization() async throws {
        _ = try await UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound])
    }

    /// Delivers the notification immediately if the user allowed notifications.
    public func postTimeUp() async throws {
        let center = UNUserNotificationCenter.current()
        let settings = await center.notificationSettings()
        switch settings.authorizationStatus {
        case .authorized, .provisional:
            break
        case .notDetermined, .denied:
            throw TimerNotifierError.notAuthorized
        @unknown default:
            throw TimerNotifierError.notAuthorized
        }

        let content = UNMutableNotificationContent()
        content.title = Self.title
        content.sound = .default
        // A nil trigger delivers immediately.
        let request = UNNotificationRequest(identifier: UUID().uuidString, content: content, trigger: nil)
        try await center.add(request)
    }
}
