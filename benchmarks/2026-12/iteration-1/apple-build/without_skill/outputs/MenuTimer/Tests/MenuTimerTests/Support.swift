import Foundation
@testable import MenuTimer

/// Manually advanced clock. `advance` wakes due sleepers in deadline order.
final class ManualClock: TimerClock, @unchecked Sendable {
    private let lock = NSLock()
    private var time: Duration = .zero
    private var sleepers: [(id: Int, due: Duration, cont: CheckedContinuation<Void, Error>)] = []
    private var nextID = 0

    func now() -> Duration { lock.withLock { time } }

    var sleeperCount: Int { lock.withLock { sleepers.count } }

    func sleep(for duration: Duration) async throws {
        let id = lock.withLock { defer { nextID += 1 }; return nextID }
        try await withTaskCancellationHandler {
            try await withCheckedThrowingContinuation { (c: CheckedContinuation<Void, Error>) in
                lock.lock()
                if Task.isCancelled {
                    lock.unlock()
                    c.resume(throwing: CancellationError())
                } else {
                    sleepers.append((id, time + duration, c))
                    lock.unlock()
                }
            }
        } onCancel: {
            lock.lock()
            let hit = sleepers.firstIndex { $0.id == id }.map { sleepers.remove(at: $0) }
            lock.unlock()
            hit?.cont.resume(throwing: CancellationError())
        }
    }

    /// Advances time, one second at a time, letting the main actor run between steps.
    @MainActor
    func advance(by total: Duration) async {
        var left = total
        while left > .zero {
            let step = min(left, .seconds(1))
            left -= step
            lock.withLock { time += step }
            let due = lock.withLock { () -> [CheckedContinuation<Void, Error>] in
                let d = sleepers.filter { $0.due <= time }
                sleepers.removeAll { $0.due <= time }
                return d.map(\.cont)
            }
            due.forEach { $0.resume() }
            await settle()
        }
    }

    @MainActor
    func settle() async {
        for _ in 0..<50 { await Task.yield() }
    }
}

final class MemoryStore: DurationStore, @unchecked Sendable {
    private let lock = NSLock()
    private var value: Int?
    init(_ value: Int? = nil) { self.value = value }
    func loadMinutes() -> Int? { lock.withLock { value } }
    func save(minutes: Int) { lock.withLock { value = minutes } }
}

final class SpyNotifier: TimerNotifier, @unchecked Sendable {
    private let lock = NSLock()
    private var _count = 0
    var failure: Error?
    var count: Int { lock.withLock { _count } }
    func notifyTimeUp() async throws {
        lock.withLock { _count += 1 }
        if let failure { throw failure }
    }
}
