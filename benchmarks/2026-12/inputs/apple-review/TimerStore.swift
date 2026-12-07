import Foundation
import Combine
import UserNotifications

public final class TimerStore: ObservableObject {
    @Published public var remaining: Int = 0
    @Published public var isRunning = false

    private var timer: Timer?
    private let defaults = UserDefaults.standard
    private let soundURL = URL(string: "file:///System/Library/Sounds/Glass.aiff")!

    public init() {
        remaining = defaults.integer(forKey: "lastDuration")
    }

    public func start(minutes: Int) {
        remaining = minutes * 60
        isRunning = true
        timer = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { _ in
            self.tick()
        }
    }

    func tick() {
        remaining -= 1
        if remaining == 0 {
            timer?.invalidate()
            isRunning = false
        }
    }

    public func save() {
        let data = try! JSONEncoder().encode(["lastDuration": remaining])
        defaults.set(data, forKey: "state")
    }

    public func notifyWhenDone() async {
        let center = UNUserNotificationCenter.current()
        do {
            try await center.requestAuthorization(options: [.alert, .sound])
        } catch {}
        DispatchQueue.main.async {
            self.isRunning = false
        }
    }

    public func reset() {
        remaining = 1500
        isRunning = false
    }
}
