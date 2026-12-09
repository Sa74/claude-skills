import Foundation

/// A file waiting to upload.
public struct Upload: Codable, Equatable, Sendable {
    /// File name.
    public var name: String
    /// Size in bytes.
    public var bytes: Int
    /// Creates an upload.
    public init(name: String, bytes: Int) { self.name = name; self.bytes = bytes }
}

/// Failures of the queue itself, as opposed to failures of a single upload.
public enum UploadQueueError: Error, Equatable, LocalizedError {
    /// The queue file exists but could not be read (permissions, I/O error).
    case storeUnreadable(path: String, reason: String)
    /// The queue file was read but does not contain a valid queue.
    case storeCorrupt(path: String)
    /// The queue could not be written to disk (low disk, permissions, missing volume).
    case saveFailed(path: String, reason: String)
    /// `sendAll()` was called while a previous call is still running.
    case alreadySending

    /// A message that can be shown to the user.
    public var errorDescription: String? {
        switch self {
        case .storeUnreadable(let path, let reason):
            return String(localized: "The upload queue at \(path) couldn't be read: \(reason)")
        case .storeCorrupt(let path):
            return String(localized: "The upload queue at \(path) is damaged and couldn't be loaded.")
        case .saveFailed(let path, let reason):
            return String(localized: "The upload queue couldn't be saved to \(path): \(reason)")
        case .alreadySending:
            return String(localized: "Uploads are already being sent.")
        }
    }
}

/// An upload that the server rejected or that failed in transit.
public struct UploadFailure: Sendable {
    /// The upload that failed. It stays in the queue.
    public let upload: Upload
    /// The error thrown by the send function.
    public let error: any Error
}

/// The outcome of one `sendAll()` call.
public struct SendReport: Sendable {
    /// Uploads that were sent and removed from the queue.
    public internal(set) var sent: [Upload] = []
    /// Uploads that failed and remain in the queue.
    public internal(set) var failed: [UploadFailure] = []
}

/// Sends uploads to a server and keeps the queue on disk.
///
/// The queue is an actor: all state changes are serialized, and the file on
/// disk is rewritten atomically after every change, so a crash or a full disk
/// never leaves a truncated queue file behind.
public actor UploadQueue {
    /// Uploads not sent yet.
    public private(set) var pending: [Upload]
    /// How many bytes each finished upload took, for the speed estimate.
    public private(set) var finishedBytes: [Int] = []
    /// Whether a `sendAll()` call is running.
    public private(set) var isSending = false

    private let storeURL: URL
    private let maxConcurrentSends: Int
    private let send: @Sendable (Upload) async throws -> Void

    /// Creates a queue that saves to `storeURL` and sends with `send`.
    ///
    /// A missing or empty file means an empty queue.
    /// - Parameters:
    ///   - storeURL: The file the queue is saved to.
    ///   - maxConcurrentSends: How many uploads are in flight at once. Values below 1 are treated as 1.
    ///   - send: Sends one upload. Throwing leaves the upload in the queue.
    /// - Throws: `UploadQueueError.storeUnreadable` or `.storeCorrupt` if an existing file can't be loaded.
    public init(
        storeURL: URL,
        maxConcurrentSends: Int = 4,
        send: @escaping @Sendable (Upload) async throws -> Void
    ) throws {
        self.storeURL = storeURL
        self.maxConcurrentSends = max(1, maxConcurrentSends)
        self.send = send
        self.pending = try Self.load(from: storeURL)
    }

    /// Adds uploads to the end of the queue and saves it.
    /// - Throws: `UploadQueueError.saveFailed`; the queue is unchanged in that case.
    public func enqueue(_ uploads: [Upload]) throws {
        let updated = pending + uploads
        try save(updated)
        pending = updated
    }

    /// Sends everything pending, up to `maxConcurrentSends` at a time.
    ///
    /// Each sent upload is removed from the queue and the queue is saved right
    /// away, so a crash mid-batch does not resend finished uploads. Failed
    /// uploads stay queued and are listed in the report. Uploads added while
    /// sending are left for the next call.
    /// - Returns: Which uploads were sent and which failed.
    /// - Throws: `UploadQueueError.alreadySending` if a call is already running,
    ///   `UploadQueueError.saveFailed` if the queue couldn't be saved (remaining
    ///   sends are stopped), or `CancellationError` if the task was cancelled
    ///   (unsent uploads stay queued).
    @discardableResult
    public func sendAll() async throws -> SendReport {
        guard !isSending else { throw UploadQueueError.alreadySending }
        isSending = true
        defer { isSending = false }

        let batch = pending
        let send = self.send

        let (report, saveError) = await withTaskGroup(of: SendOutcome.self) { group in
            var report = SendReport()
            var saveError: UploadQueueError?
            var next = 0
            func startNext() {
                guard next < batch.count, saveError == nil, !Task.isCancelled else { return }
                let upload = batch[next]
                next += 1
                group.addTask {
                    do {
                        try await send(upload)
                        return .sent(upload)
                    } catch {
                        return .failed(upload, error)
                    }
                }
            }

            for _ in 0..<maxConcurrentSends { startNext() }

            while let outcome = await group.next() {
                switch outcome {
                case .sent(let upload):
                    report.sent.append(upload)
                    do {
                        try recordSent(upload)
                    } catch let error as UploadQueueError {
                        saveError = error
                        group.cancelAll()
                    } catch {
                        saveError = .saveFailed(path: storePath, reason: error.localizedDescription)
                        group.cancelAll()
                    }
                case .failed(_, is CancellationError):
                    break // Not a failure: the upload stays queued for the next call.
                case .failed(let upload, let error):
                    report.failed.append(UploadFailure(upload: upload, error: error))
                }
                startNext()
            }
            return (report, saveError)
        }

        if let saveError { throw saveError }
        try Task.checkCancellation()
        return report
    }

    /// Average bytes per finished upload, or `nil` before any upload has finished.
    public func averageBytes() -> Int? {
        guard !finishedBytes.isEmpty else { return nil }
        return finishedBytes.reduce(0, +) / finishedBytes.count
    }

    // MARK: - Private

    private enum SendOutcome: Sendable {
        case sent(Upload)
        case failed(Upload, any Error)
    }

    private var storePath: String { storeURL.path(percentEncoded: false) }

    /// Removes one copy of `upload` from the queue and saves.
    /// Memory is updated even if the save fails, because the upload really was sent.
    private func recordSent(_ upload: Upload) throws {
        finishedBytes.append(upload.bytes)
        guard let index = pending.firstIndex(of: upload) else { return }
        pending.remove(at: index)
        try save(pending)
    }

    private func save(_ uploads: [Upload]) throws {
        do {
            let data = try JSONEncoder().encode(uploads)
            try FileManager.default.createDirectory(
                at: storeURL.deletingLastPathComponent(),
                withIntermediateDirectories: true
            )
            try data.write(to: storeURL, options: .atomic)
        } catch {
            throw UploadQueueError.saveFailed(path: storePath, reason: error.localizedDescription)
        }
    }

    private static func load(from url: URL) throws -> [Upload] {
        let path = url.path(percentEncoded: false)
        let data: Data
        do {
            data = try Data(contentsOf: url)
        } catch let error as CocoaError where error.code == .fileReadNoSuchFile {
            return []
        } catch {
            throw UploadQueueError.storeUnreadable(path: path, reason: error.localizedDescription)
        }
        guard !data.isEmpty else { return [] }
        do {
            return try JSONDecoder().decode([Upload].self, from: data)
        } catch {
            throw UploadQueueError.storeCorrupt(path: path)
        }
    }
}
