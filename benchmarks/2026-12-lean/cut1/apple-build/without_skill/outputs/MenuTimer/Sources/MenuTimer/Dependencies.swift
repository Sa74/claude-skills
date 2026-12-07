import Foundation
import UserNotifications

/// Persists the last countdown duration used.
public protocol DurationStore: Sendable {
    /// The last duration in minutes, or `nil` if none was saved.
    func loadMinutes() -> Int?
    func saveMinutes(_ minutes: Int)
}

/// `UserDefaults`-backed store.
public struct UserDefaultsDurationStore: DurationStore, @unchecked Sendable {
    private let defaults: UserDefaults
    private let key: String

    public init(defaults: UserDefaults = .standard, key: String = "MenuTimer.lastDurationMinutes") {
        self.defaults = defaults
        self.key = key
    }

    public func loadMinutes() -> Int? {
        defaults.object(forKey: key) as? Int
    }

    public func saveMinutes(_ minutes: Int) {
        defaults.set(minutes, forKey: key)
    }
}

/// Posts the "Time's up" notification.
public protocol TimerNotifier: Sendable {
    func postTimeUp() async
}

/// Local notification via `UNUserNotificationCenter`.
/// Requires a bundled app; authorization is requested lazily on first post.
public struct LocalTimerNotifier: TimerNotifier {
    public init() {}

    public func postTimeUp() async {
        let center = UNUserNotificationCenter.current()
        do {
            guard try await center.requestAuthorization(options: [.alert, .sound]) else { return }
            let content = UNMutableNotificationContent()
            content.title = "Time's up"
            content.sound = .default
            let request = UNNotificationRequest(identifier: UUID().uuidString, content: content, trigger: nil)
            try await center.add(request)
        } catch {
            // Notification failure must not break the timer; nothing else to do here.
            return
        }
    }
}

/// Source of wall-clock time.
public protocol TimerClock: Sendable {
    var now: Date { get }
}

public struct SystemClock: TimerClock {
    public init() {}
    public var now: Date { Date() }
}

/// Handle to cancel a scheduled repeating tick.
public protocol TickCancellable: Sendable {
    func cancel()
}

/// Drives periodic ticks on the main actor.
public protocol TickScheduler: Sendable {
    @MainActor
    func schedule(interval: TimeInterval, _ handler: @escaping @MainActor () -> Void) -> any TickCancellable
}

/// Task-based scheduler.
public struct TaskTickScheduler: TickScheduler {
    public init() {}

    private final class Handle: TickCancellable {
        let task: Task<Void, Never>
        init(task: Task<Void, Never>) { self.task = task }
        func cancel() { task.cancel() }
    }

    @MainActor
    public func schedule(interval: TimeInterval, _ handler: @escaping @MainActor () -> Void) -> any TickCancellable {
        let task = Task { @MainActor in
            while !Task.isCancelled {
                try? await Task.sleep(for: .seconds(interval))
                if Task.isCancelled { break }
                handler()
            }
        }
        return Handle(task: task)
    }
}
