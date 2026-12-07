import Foundation
import UserNotifications

/// Persists the last-used duration.
public protocol DurationStore: Sendable {
    /// Last stored duration in minutes, or `nil` if none.
    func loadMinutes() -> Double?
    /// Stores the duration in minutes.
    func save(minutes: Double)
}

/// `UserDefaults`-backed store.
public struct UserDefaultsDurationStore: DurationStore, @unchecked Sendable {
    // UserDefaults is documented thread-safe.
    private let defaults: UserDefaults
    private let key: String

    /// Creates a store over `defaults` using `key`.
    public init(defaults: UserDefaults = .standard, key: String = "MenuTimer.lastDurationMinutes") {
        self.defaults = defaults
        self.key = key
    }

    public func loadMinutes() -> Double? {
        defaults.object(forKey: key) as? Double
    }

    public func save(minutes: Double) {
        defaults.set(minutes, forKey: key)
    }
}

/// Posts the "Time's up" notification.
public protocol TimerNotifier: Sendable {
    /// Posts the completion notification. Throws if delivery fails or permission is denied.
    func notifyTimeUp() async throws
}

/// Errors from notification delivery.
public enum NotificationError: Error, Equatable, Sendable {
    case permissionDenied
}

/// Production notifier using `UNUserNotificationCenter`.
public struct LocalNotificationNotifier: TimerNotifier {
    public init() {}

    public func notifyTimeUp() async throws {
        let center = UNUserNotificationCenter.current()
        let settings = await center.notificationSettings()
        if settings.authorizationStatus == .notDetermined {
            guard try await center.requestAuthorization(options: [.alert, .sound]) else {
                throw NotificationError.permissionDenied
            }
        } else if settings.authorizationStatus == .denied {
            throw NotificationError.permissionDenied
        }
        let content = UNMutableNotificationContent()
        content.title = "Time's up"
        content.sound = .default
        let request = UNNotificationRequest(identifier: UUID().uuidString, content: content, trigger: nil)
        try await center.add(request)
    }
}

/// Source of the current time.
public protocol TimeSource: Sendable {
    var now: Date { get }
}

/// Wall-clock time source.
public struct SystemTimeSource: TimeSource {
    public init() {}
    public var now: Date { Date() }
}

/// Drives periodic ticks while a countdown runs.
@MainActor
public protocol TickScheduler: AnyObject {
    /// Starts calling `handler` periodically on the main actor. Replaces any previous handler.
    func start(_ handler: @escaping @MainActor () -> Void)
    /// Stops ticking.
    func stop()
}

/// Production scheduler: a main-actor task sleeping between ticks.
@MainActor
public final class TaskTickScheduler: TickScheduler {
    private var task: Task<Void, Never>?
    private let interval: Duration

    /// Creates a scheduler ticking every `interval` (default 0.25 s).
    public init(interval: Duration = .milliseconds(250)) {
        self.interval = interval
    }

    public func start(_ handler: @escaping @MainActor () -> Void) {
        stop()
        let interval = interval
        task = Task { @MainActor in
            while !Task.isCancelled {
                try? await Task.sleep(for: interval)
                if Task.isCancelled { break }
                handler()
            }
        }
    }

    public func stop() {
        task?.cancel()
        task = nil
    }

    isolated deinit { task?.cancel() }
}
