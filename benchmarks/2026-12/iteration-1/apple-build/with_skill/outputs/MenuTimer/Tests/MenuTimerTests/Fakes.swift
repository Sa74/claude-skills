import Foundation
@testable import MenuTimer

/// A time source whose clock only moves when a test calls `advance(by:)`.
@MainActor
final class ManualTimeSource: TimeSource {
    private var current: Duration = .zero
    private var waiters: [UUID: (deadline: Duration, continuation: CheckedContinuation<Void, any Error>)] = [:]

    func now() -> Duration { current }

    func sleep(for duration: Duration) async throws {
        let id = UUID()
        let deadline = current + duration
        try await withTaskCancellationHandler {
            try await withCheckedThrowingContinuation { continuation in
                waiters[id] = (deadline, continuation)
            }
        } onCancel: {
            Task { @MainActor in self.cancelWaiter(id) }
        }
    }

    /// Moves the clock forward, wakes due sleepers, and lets the timer loop run.
    func advance(by duration: Duration) async {
        current += duration
        let due = waiters.filter { $0.value.deadline <= current }
        for (id, waiter) in due {
            waiters[id] = nil
            waiter.continuation.resume()
        }
        await settle()
    }

    private func cancelWaiter(_ id: UUID) {
        guard let waiter = waiters.removeValue(forKey: id) else { return }
        waiter.continuation.resume(throwing: CancellationError())
    }
}

/// Lets queued main-actor work (timer loop, notifier calls) run to quiescence.
@MainActor
func settle() async {
    for _ in 0..<50 { await Task.yield() }
}

@MainActor
final class InMemoryDurationStore: DurationStore {
    var minutes: Int?
    private(set) var saveCount = 0

    init(minutes: Int? = nil) { self.minutes = minutes }

    func loadLastMinutes() -> Int? { minutes }

    func saveLastMinutes(_ minutes: Int) {
        self.minutes = minutes
        saveCount += 1
    }
}

@MainActor
final class RecordingNotifier: TimerNotifier {
    private(set) var authorizationRequests = 0
    private(set) var postCount = 0
    var authorizationError: (any Error)?
    var postError: (any Error)?

    func requestAuthorization() async throws {
        authorizationRequests += 1
        if let authorizationError { throw authorizationError }
    }

    func postTimeUp() async throws {
        postCount += 1
        if let postError { throw postError }
    }
}
