import Foundation

func reload(_ completion: @escaping () -> Void) {
    DispatchQueue.main.async { completion() }
}

@MainActor
func refresh() async {
    await Task.yield()
}

protocol Refreshing {
    func refresh() async
}

enum Queues {
    static let io = DispatchQueue(label: "io")
}

func multiLine(
    value: Int
) async -> Int {
    value
}
