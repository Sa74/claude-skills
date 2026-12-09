import Testing
import Foundation
@testable import Uploads

// MARK: - Helpers

private struct ServerRejected: Error {}

/// A fresh directory per test, removed when the test ends.
private final class TempDirectory {
    let url: URL
    init() throws {
        url = FileManager.default.temporaryDirectory
            .appending(path: "UploadQueueTests-\(UUID().uuidString)", directoryHint: .isDirectory)
        try FileManager.default.createDirectory(at: url, withIntermediateDirectories: true)
    }
    var storeURL: URL { url.appending(path: "queue.json") }
    deinit { try? FileManager.default.removeItem(at: url) }
}

private func storedUploads(at url: URL) throws -> [Upload] {
    try JSONDecoder().decode([Upload].self, from: Data(contentsOf: url))
}

/// Holds sends until released.
private actor Gate {
    private var isOpen = false
    private var waiters: [CheckedContinuation<Void, Never>] = []
    func wait() async {
        if isOpen { return }
        await withCheckedContinuation { waiters.append($0) }
    }
    func open() {
        isOpen = true
        waiters.forEach { $0.resume() }
        waiters.removeAll()
    }
}

/// Tracks the highest number of sends in flight at once.
private actor InFlightCounter {
    private(set) var current = 0
    private(set) var peak = 0
    func enter() { current += 1; peak = max(peak, current) }
    func leave() { current -= 1 }
}

private func waitUntilSending(_ queue: UploadQueue) async {
    while await !queue.isSending { await Task.yield() }
}

// MARK: - Loading

@Test func startsEmptyWithoutAFile() async throws {
    let queue = try UploadQueue(storeURL: URL(fileURLWithPath: "/nonexistent/q.json")) { _ in }
    #expect(await queue.pending.isEmpty)
}

@Test func emptyStoreFileLoadsAsEmptyQueue() async throws {
    let dir = try TempDirectory()
    try Data().write(to: dir.storeURL)
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    #expect(await queue.pending.isEmpty)
}

@Test func corruptStoreThrowsInsteadOfCrashing() throws {
    let dir = try TempDirectory()
    try Data("{not json".utf8).write(to: dir.storeURL)
    #expect(throws: UploadQueueError.storeCorrupt(path: dir.storeURL.path(percentEncoded: false))) {
        _ = try UploadQueue(storeURL: dir.storeURL) { _ in }
    }
}

@Test func unreadableStoreThrowsStoreUnreadable() throws {
    let dir = try TempDirectory()
    // A directory where the file should be: exists, but can't be read as data.
    try FileManager.default.createDirectory(at: dir.storeURL, withIntermediateDirectories: true)
    #expect {
        _ = try UploadQueue(storeURL: dir.storeURL) { _ in }
    } throws: { error in
        if case .storeUnreadable = error as? UploadQueueError { return true }
        return false
    }
}

@Test func loadsQueueSavedByPreviousVersion() async throws {
    let dir = try TempDirectory()
    try Data(#"[{"name":"a.mov","bytes":10},{"name":"b.mov","bytes":20}]"#.utf8).write(to: dir.storeURL)
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    #expect(await queue.pending == [Upload(name: "a.mov", bytes: 10), Upload(name: "b.mov", bytes: 20)])
}

// MARK: - Enqueue

@Test func enqueuePersistsAndCreatesMissingDirectory() async throws {
    let dir = try TempDirectory()
    let storeURL = dir.url.appending(path: "nested/queue.json")
    let queue = try UploadQueue(storeURL: storeURL) { _ in }
    try await queue.enqueue([Upload(name: "a", bytes: 1)])
    #expect(try storedUploads(at: storeURL) == [Upload(name: "a", bytes: 1)])
}

@Test func enqueueSaveFailureLeavesQueueUnchanged() async throws {
    let dir = try TempDirectory()
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    // A read-only directory stands in for a full or locked disk.
    try FileManager.default.setAttributes([.posixPermissions: 0o555], ofItemAtPath: dir.url.path(percentEncoded: false))
    defer {
        try? FileManager.default.setAttributes([.posixPermissions: 0o755], ofItemAtPath: dir.url.path(percentEncoded: false))
    }
    await #expect {
        try await queue.enqueue([Upload(name: "a", bytes: 1)])
    } throws: { error in
        if case .saveFailed = error as? UploadQueueError { return true }
        return false
    }
    #expect(await queue.pending.isEmpty)
}

// MARK: - Sending

@Test func sendAllWithEmptyQueueReturnsEmptyReport() async throws {
    let dir = try TempDirectory()
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    let report = try await queue.sendAll()
    #expect(report.sent.isEmpty)
    #expect(report.failed.isEmpty)
}

@Test func sendAllWaitsForSendsAndPersistsOnlyUnsentUploads() async throws {
    let dir = try TempDirectory()
    let queue = try UploadQueue(storeURL: dir.storeURL) { upload in
        if upload.name == "bad" { throw ServerRejected() }
    }
    try await queue.enqueue([Upload(name: "good", bytes: 100), Upload(name: "bad", bytes: 5)])

    let report = try await queue.sendAll()

    #expect(report.sent == [Upload(name: "good", bytes: 100)])
    #expect(report.failed.map(\.upload) == [Upload(name: "bad", bytes: 5)])
    #expect(report.failed.first?.error is ServerRejected)
    #expect(await queue.pending == [Upload(name: "bad", bytes: 5)])
    #expect(try storedUploads(at: dir.storeURL) == [Upload(name: "bad", bytes: 5)])
    #expect(await queue.finishedBytes == [100])
}

@Test func identicalUploadsAreRemovedOneAtATime() async throws {
    let dir = try TempDirectory()
    let attempts = InFlightCounter()
    let queue = try UploadQueue(storeURL: dir.storeURL, maxConcurrentSends: 1) { _ in
        await attempts.enter()
        // Second attempt fails.
        if await attempts.current == 2 { throw ServerRejected() }
    }
    let same = Upload(name: "same", bytes: 1)
    try await queue.enqueue([same, same])

    let report = try await queue.sendAll()

    #expect(report.sent.count == 1)
    #expect(report.failed.count == 1)
    #expect(await queue.pending == [same])
}

@Test func manyUploadsNeverExceedConcurrencyLimit() async throws {
    let dir = try TempDirectory()
    let counter = InFlightCounter()
    let queue = try UploadQueue(storeURL: dir.storeURL, maxConcurrentSends: 3) { _ in
        await counter.enter()
        try await Task.sleep(for: .milliseconds(5))
        await counter.leave()
    }
    try await queue.enqueue((0..<20).map { Upload(name: "f\($0)", bytes: $0) })

    let report = try await queue.sendAll()

    #expect(report.sent.count == 20)
    #expect(await counter.peak <= 3)
    #expect(await queue.pending.isEmpty)
    #expect(try storedUploads(at: dir.storeURL).isEmpty)
}

@Test func secondSendAllWhileSendingThrowsAlreadySending() async throws {
    let dir = try TempDirectory()
    let gate = Gate()
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in await gate.wait() }
    try await queue.enqueue([Upload(name: "a", bytes: 1)])

    let first = Task { try await queue.sendAll() }
    await waitUntilSending(queue)
    await #expect(throws: UploadQueueError.alreadySending) {
        try await queue.sendAll()
    }
    await gate.open()

    let report = try await first.value
    #expect(report.sent == [Upload(name: "a", bytes: 1)])
}

@Test func cancellingLeavesUnsentUploadsQueued() async throws {
    let dir = try TempDirectory()
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in
        try await Task.sleep(for: .seconds(60))
    }
    try await queue.enqueue([Upload(name: "a", bytes: 1), Upload(name: "b", bytes: 2)])

    let task = Task { try await queue.sendAll() }
    await waitUntilSending(queue)
    task.cancel()

    await #expect(throws: CancellationError.self) { try await task.value }
    #expect(await queue.pending.count == 2)
    #expect(await !queue.isSending)
    #expect(try storedUploads(at: dir.storeURL).count == 2)
}

@Test func saveFailureDuringSendIsThrown() async throws {
    let dir = try TempDirectory()
    try Data(#"[{"name":"a","bytes":1}]"#.utf8).write(to: dir.storeURL)
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    // Make the store's directory read-only so the atomic save fails.
    try FileManager.default.setAttributes([.posixPermissions: 0o555], ofItemAtPath: dir.url.path(percentEncoded: false))
    defer {
        try? FileManager.default.setAttributes([.posixPermissions: 0o755], ofItemAtPath: dir.url.path(percentEncoded: false))
    }

    await #expect {
        try await queue.sendAll()
    } throws: { error in
        if case .saveFailed = error as? UploadQueueError { return true }
        return false
    }
    // The upload really was sent, so memory reflects it even though disk could not.
    #expect(await queue.pending.isEmpty)
}

// MARK: - Speed estimate

@Test func averageBytesIsNilBeforeAnyUploadFinishes() async throws {
    let queue = try UploadQueue(storeURL: URL(fileURLWithPath: "/nonexistent/q.json")) { _ in }
    #expect(await queue.averageBytes() == nil)
}

@Test func averageBytesAveragesFinishedUploads() async throws {
    let dir = try TempDirectory()
    let queue = try UploadQueue(storeURL: dir.storeURL) { _ in }
    try await queue.enqueue([Upload(name: "a", bytes: 10), Upload(name: "b", bytes: 30)])
    try await queue.sendAll()
    #expect(await queue.averageBytes() == 20)
}

// MARK: - Errors shown to users

@Test(arguments: [
    UploadQueueError.storeUnreadable(path: "/q.json", reason: "denied"),
    .storeCorrupt(path: "/q.json"),
    .saveFailed(path: "/q.json", reason: "disk full"),
    .alreadySending,
])
func everyQueueErrorHasAUserFacingMessage(_ error: UploadQueueError) {
    #expect(error.errorDescription?.isEmpty == false)
}
