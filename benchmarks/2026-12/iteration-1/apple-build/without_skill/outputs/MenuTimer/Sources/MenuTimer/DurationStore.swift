import Foundation

/// Persists the last countdown duration the user chose.
public protocol DurationStore: Sendable {
    /// The last saved duration in minutes, or `nil` if none was saved.
    func loadMinutes() -> Int?
    /// Saves the duration in minutes.
    func save(minutes: Int)
}

/// `UserDefaults`-backed store.
public struct UserDefaultsDurationStore: DurationStore, @unchecked Sendable {
    // UserDefaults is documented thread-safe.
    private let defaults: UserDefaults
    private let key: String

    /// - Parameters:
    ///   - defaults: Backing defaults; pass a suite for tests.
    ///   - key: Storage key.
    public init(defaults: UserDefaults = .standard, key: String = "MenuTimer.lastDurationMinutes") {
        self.defaults = defaults
        self.key = key
    }

    public func loadMinutes() -> Int? {
        guard defaults.object(forKey: key) != nil else { return nil }
        let value = defaults.integer(forKey: key)
        return value > 0 ? value : nil
    }

    public func save(minutes: Int) {
        defaults.set(minutes, forKey: key)
    }
}
