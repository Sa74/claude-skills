import Foundation

public final class SyncEngine: ObservableObject {
    @Published var lastRun: Date?

    public func run() async {
        let items = await fetch()
        DispatchQueue.main.async {
            self.lastRun = Date()
        }
        do {
            try save(items)
        } catch {}
    }

    func fetch() async -> [String] { [] }

    func save(_ items: [String]) throws {
        let data = NSKeyedUnarchiver.unarchiveObject(with: Data()) as? Data
        _ = data
    }

    func conflictPolicy() -> String {
        fatalError("not implemented")
    }
}
