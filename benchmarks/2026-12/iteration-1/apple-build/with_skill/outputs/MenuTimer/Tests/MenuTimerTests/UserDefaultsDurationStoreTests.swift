import Foundation
import Testing
@testable import MenuTimer

@MainActor
@Suite("UserDefaultsDurationStore")
struct UserDefaultsDurationStoreTests {
    private func makeDefaults() throws -> (UserDefaults, String) {
        let name = "MenuTimerTests.\(UUID().uuidString)"
        let defaults = try #require(UserDefaults(suiteName: name))
        return (defaults, name)
    }

    @Test("Returns nil when nothing was saved")
    func emptyReturnsNil() throws {
        let (defaults, name) = try makeDefaults()
        defer { defaults.removePersistentDomain(forName: name) }
        #expect(UserDefaultsDurationStore(defaults: defaults).loadLastMinutes() == nil)
    }

    @Test("Round-trips through a fresh store instance")
    func roundTrip() throws {
        let (defaults, name) = try makeDefaults()
        defer { defaults.removePersistentDomain(forName: name) }
        UserDefaultsDurationStore(defaults: defaults).saveLastMinutes(42)
        #expect(UserDefaultsDurationStore(defaults: defaults).loadLastMinutes() == 42)
    }
}
