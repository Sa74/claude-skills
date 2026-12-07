import Foundation

/// Persists the last countdown length so it survives relaunch.
@MainActor
public protocol DurationStore {
    /// The last duration in whole minutes, or `nil` if none was saved.
    func loadLastMinutes() -> Int?
    /// Saves `minutes` as the last duration used.
    func saveLastMinutes(_ minutes: Int)
}

/// A ``DurationStore`` backed by `UserDefaults`.
public struct UserDefaultsDurationStore: DurationStore {
    /// The `UserDefaults` key the duration is stored under.
    public static let key = "MenuTimer.lastMinutes"

    private let defaults: UserDefaults

    /// Creates a store.
    /// - Parameter defaults: The defaults database to use. Pass a private suite in tests.
    public init(defaults: UserDefaults = .standard) {
        self.defaults = defaults
    }

    /// Returns the saved minutes, or `nil` if the key was never written.
    public func loadLastMinutes() -> Int? {
        // `integer(forKey:)` returns 0 for a missing key, so check presence first.
        guard defaults.object(forKey: Self.key) != nil else { return nil }
        return defaults.integer(forKey: Self.key)
    }

    /// Writes `minutes` to the defaults database.
    public func saveLastMinutes(_ minutes: Int) {
        defaults.set(minutes, forKey: Self.key)
    }
}
