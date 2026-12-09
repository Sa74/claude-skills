import Testing
import Foundation
@testable import Uploads

// MARK: - Helpers

private struct TransientError: Error {}
private struct PermanentError: Error {}

/// A fresh store path inside a unique temporary directory that does not exist yet.
private func makeStoreURL() -> URL {
    FileManager.default.temporaryDirectory
        .appendingPathComponent("UploadQueueTests-\(UUID().uuidString)", isDirectory: true)
        .appendingPathComponent("nested", isDirectory: true)
        .appendingPathComponent("q.json")
}

private func removeStore(_ url: URL) {
    try? FileManager.default.removeItem(at: url.deletingLastPathComponent().deletingLastPathComponent())
}

private let fastConfig = UploadQueue.Configuration(maxConcurrentUploads: 3, maxAttempts: 3, retryDelay: .zero)

/// Records calls and concurrency from inside a `send` closure.
private actor SendRecorder {
    private(set) var calls: [UUID: Int] = [:]
    private(set) var running = 0
    private(set) var peakRunning = 0

    func begin(_ upload: Upload) -> Int {
        calls[upload.id, default: 0] += 1
        running += 1
        peakRunning = max(peakRunning, running)
        return calls[upload.id, default: 0]
    }

    func end() { running -= 1 }

    func totalCalls() -> Int { calls.values.reduce(0, +) }
}

/// Lets a test hold `send` open until it decides to release it.
private actor Gate {
    private var waiters: [CheckedContinuation<Void, Never>] = []
    private var isOpen = false
    private(set) var arrivals = 0

    func wait() async {
        arrivals += 1
        if isOpen { return }
        await withCheckedContinuation { waiters.append($0) }
    }

    func open() {
        isOpen = true
        waiters.forEach { $0.resume() }
        waiters.removeAll()
    }
}

private func waitUntil(_ condition: @Sendable () async -> Bool) async {
    for _ in 0..<2_000 {
        if await condition() { return }
        await Task.yield()
        try? await Task.sleep(for: .milliseconds(1))
    }
}

// MARK: - Loading

@Test func startsEmptyWithoutAFile() async throws {
    let queue = try UploadQueue(storeURL: URL(fileURLWithPath: "/nonexistent/q.json")) { _ in }
    #expect(await queue.pending.isEmpty)
}

@Test func corruptStoreThrowsAndIsLeftUntouched() throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    try FileManager.default.createDirectory(at: url.deletingLastPathComponent(), withIntermediateDirectories: true)
    let garbage = Data("not json".utf8)
    try garbage.write(to: url)

    #expect {
        _ = try UploadQueue(storeURL: url) { _ in }
    } throws: { error in
        guard case .storeCorrupt = error as? UploadQueueError else { return false }
        return true
    }
    #expect(try Data(contentsOf: url) == garbage)
}

@Test func storeWithInvalidEntryIsCorrupt() throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    try FileManager.default.createDirectory(at: url.deletingLastPathComponent(), withIntermediateDirectories: true)
    try Data(#"[{"name":"a","bytes":-5}]"#.utf8).write(to: url)

    #expect {
        _ = try UploadQueue(storeURL: url) { _ in }
    } throws: { error in
        guard case .storeCorrupt = error as? UploadQueueError else { return false }
        return true
    }
}

@Test func unreadableStoreThrows() throws {
    // A directory at the store path exists but cannot be read as a file.
    let url = makeStoreURL()
    defer { removeStore(url) }
    try FileManager.default.createDirectory(at: url, withIntermediateDirectories: true)

    #expect {
        _ = try UploadQueue(storeURL: url) { _ in }
    } throws: { error in
        guard case .storeUnreadable = error as? UploadQueueError else { return false }
        return true
    }
}

@Test func loadsLegacyFileWithoutIDs() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    try FileManager.default.createDirectory(at: url.deletingLastPathComponent(), withIntermediateDirectories: true)
    try Data(#"[{"name":"a","bytes":1},{"name":"a","bytes":1}]"#.utf8).write(to: url)

    let queue = try UploadQueue(storeURL: url) { _ in }
    let pending = await queue.pending
    #expect(pending.map(\.name) == ["a", "a"])
    #expect(pending[0].id != pending[1].id)
}

// MARK: - Enqueue

@Test func enqueuePersistsAndReloads() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url) { _ in }
    let upload = Upload(name: "photo.jpg", bytes: 1_024)
    try await queue.enqueue(upload)

    let reloaded = try UploadQueue(storeURL: url) { _ in }
    #expect(await reloaded.pending == [upload])
}

@Test(arguments: [
    (Upload(name: "", bytes: 1), UploadQueueError.InvalidReason.emptyName),
    (Upload(name: "  \n", bytes: 1), .emptyName),
    (Upload(name: "a", bytes: -1), .negativeSize),
])
func enqueueRejectsInvalidUploads(upload: Upload, reason: UploadQueueError.InvalidReason) async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url) { _ in }

    await #expect(throws: UploadQueueError.invalidUpload(id: upload.id, reason: reason)) {
        try await queue.enqueue(upload)
    }
    #expect(await queue.pending.isEmpty)
}

@Test func enqueueSameIDTwiceKeepsOne() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url) { _ in }
    let upload = Upload(name: "a", bytes: 1)
    try await queue.enqueue(upload)
    try await queue.enqueue(upload)
    #expect(await queue.pending.count == 1)
}

@Test func enqueueSaveFailureLeavesQueueUnchanged() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url) { _ in }
    // After loading, put a regular file where the store's directory belongs,
    // so the directory cannot be created and the write fails.
    let parent = url.deletingLastPathComponent()
    try FileManager.default.createDirectory(at: parent.deletingLastPathComponent(), withIntermediateDirectories: true)
    try Data().write(to: parent)

    await #expect {
        try await queue.enqueue(Upload(name: "a", bytes: 1))
    } throws: { error in
        guard case .storeWriteFailed = error as? UploadQueueError else { return false }
        return true
    }
    #expect(await queue.pending.isEmpty)
}

// MARK: - Sending

@Test func sendAllRemovesFinishedUploadsAndPersists() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url, configuration: fastConfig) { _ in }
    try await queue.enqueue(Upload(name: "a", bytes: 10))
    try await queue.enqueue(Upload(name: "b", bytes: 30))

    let report = await queue.sendAll()

    #expect(report.succeeded.count == 2)
    #expect(report.failed.isEmpty)
    #expect(report.saveError == nil)
    #expect(await queue.pending.isEmpty)
    #expect(await queue.finishedBytes.sorted() == [10, 30])
    #expect(await queue.averageBytes() == 20)
    let reloaded = try UploadQueue(storeURL: url) { _ in }
    #expect(await reloaded.pending.isEmpty)
}

@Test func sendAllOnEmptyQueueIsANoOp() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let queue = try UploadQueue(storeURL: url) { _ in Issue.record("send must not be called") }
    let report = await queue.sendAll()
    #expect(report.succeeded.isEmpty && report.failed.isEmpty && report.cancelled.isEmpty)
}

@Test func respectsConcurrencyLimit() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let recorder = SendRecorder()
    let config = UploadQueue.Configuration(maxConcurrentUploads: 2, maxAttempts: 1, retryDelay: .zero)
    let queue = try UploadQueue(storeURL: url, configuration: config) { upload in
        _ = await recorder.begin(upload)
        try await Task.sleep(for: .milliseconds(20))
        await recorder.end()
    }
    for index in 0..<8 { try await queue.enqueue(Upload(name: "f\(index)", bytes: index)) }

    let report = await queue.sendAll()

    #expect(report.succeeded.count == 8)
    #expect(await recorder.peakRunning <= 2)
    #expect(await recorder.peakRunning == 2)
}

@Test func retriesTransientErrorsThenSucceeds() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let recorder = SendRecorder()
    let queue = try UploadQueue(storeURL: url, configuration: fastConfig) { upload in
        let attempt = await recorder.begin(upload)
        await recorder.end()
        if attempt < 3 { throw TransientError() }
    }
    let upload = Upload(name: "a", bytes: 1)
    try await queue.enqueue(upload)

    let report = await queue.sendAll()

    #expect(report.succeeded == [upload])
    #expect(await recorder.calls[upload.id] == 3)
    #expect(await queue.pending.isEmpty)
}

@Test func exhaustedRetriesKeepUploadQueued() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let recorder = SendRecorder()
    let queue = try UploadQueue(storeURL: url, configuration: fastConfig) { upload in
        _ = await recorder.begin(upload)
        await recorder.end()
        throw TransientError()
    }
    let upload = Upload(name: "a", bytes: 1)
    try await queue.enqueue(upload)

    let report = await queue.sendAll()

    #expect(report.failed.count == 1)
    #expect(report.failed.first?.attempts == 3)
    #expect(report.failed.first?.error is TransientError)
    #expect(await queue.pending == [upload])
    #expect(await queue.averageBytes() == nil)
    let reloaded = try UploadQueue(storeURL: url) { _ in }
    #expect(await reloaded.pending == [upload])
}

@Test func nonRetryableErrorsAreNotRetried() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let recorder = SendRecorder()
    let config = UploadQueue.Configuration(
        maxConcurrentUploads: 1, maxAttempts: 5, retryDelay: .zero,
        isRetryable: { !($0 is PermanentError) }
    )
    let queue = try UploadQueue(storeURL: url, configuration: config) { upload in
        _ = await recorder.begin(upload)
        await recorder.end()
        throw PermanentError()
    }
    try await queue.enqueue(Upload(name: "a", bytes: 1))

    let report = await queue.sendAll()

    #expect(report.failed.first?.attempts == 1)
    #expect(await recorder.totalCalls() == 1)
}

@Test func identicalUploadsAreTrackedSeparately() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let first = Upload(name: "same.txt", bytes: 5)
    let second = Upload(name: "same.txt", bytes: 5)
    let config = UploadQueue.Configuration(maxConcurrentUploads: 2, maxAttempts: 1, retryDelay: .zero)
    let failingID = second.id
    let queue = try UploadQueue(storeURL: url, configuration: config) { upload in
        if upload.id == failingID { throw PermanentError() }
    }
    try await queue.enqueue(first)
    try await queue.enqueue(second)

    let report = await queue.sendAll()

    #expect(report.succeeded == [first])
    #expect(await queue.pending == [second])
}

@Test func overlappingSendAllNeverSendsAnUploadTwice() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let recorder = SendRecorder()
    let gate = Gate()
    let queue = try UploadQueue(storeURL: url, configuration: fastConfig) { upload in
        _ = await recorder.begin(upload)
        await gate.wait()
        await recorder.end()
    }
    for index in 0..<3 { try await queue.enqueue(Upload(name: "f\(index)", bytes: 1)) }

    let firstRun = Task { await queue.sendAll() }
    await waitUntil { await gate.arrivals == 3 }
    let secondReport = await queue.sendAll()
    await gate.open()
    let firstReport = await firstRun.value

    #expect(secondReport.succeeded.isEmpty)
    #expect(firstReport.succeeded.count == 3)
    #expect(await recorder.totalCalls() == 3)
    #expect(await queue.pending.isEmpty)
}

@Test func cancellationKeepsUnfinishedUploadsQueued() async throws {
    let url = makeStoreURL()
    defer { removeStore(url) }
    let gate = Gate()
    let config = UploadQueue.Configuration(maxConcurrentUploads: 1, maxAttempts: 3, retryDelay: .zero)
    let queue = try UploadQueue(storeURL: url, configuration: config) { _ in
        await gate.wait()
        try Task.checkCancellation()
    }
    for index in 0..<3 { try await queue.enqueue(Upload(name: "f\(index)", bytes: 1)) }

    let run = Task { await queue.sendAll() }
    await waitUntil { await gate.arrivals == 1 }
    run.cancel()
    await gate.open()
    let report = await run.value

    #expect(report.succeeded.isEmpty)
    #expect(report.failed.isEmpty)
    #expect(report.cancelled.count == 3)
    #expect(await queue.pending.count == 3)

    // The items are free to send again on the next run.
    let retry = try UploadQueue(storeURL: url, configuration: config) { _ in }
    #expect(await retry.sendAll().succeeded.count == 3)
}

@Test func averageBytesIsNilWhenNothingFinished() async throws {
    let queue = try UploadQueue(storeURL: URL(fileURLWithPath: "/nonexistent/q.json")) { _ in }
    #expect(await queue.averageBytes() == nil)
}
