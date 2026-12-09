import Foundation

/// A file waiting to upload.
public struct Upload: Codable, Hashable, Sendable, Identifiable {
    /// Stable identity, so two uploads with the same name and size stay distinct.
    public let id: UUID
    /// File name.
    public var name: String
    /// Size in bytes.
    public var bytes: Int

    /// Creates an upload.
    public init(id: UUID = UUID(), name: String, bytes: Int) {
        self.id = id
        self.name = name
        self.bytes = bytes
    }

    private enum CodingKeys: String, CodingKey {
        case id, name, bytes
    }

    /// Decodes an upload. Files written before `id` existed have no `id`; those
    /// entries get a fresh one so older queues still load.
    public init(from decoder: any Decoder) throws {
        let container = try decoder.container(keyedBy: CodingKeys.self)
        id = try container.decodeIfPresent(UUID.self, forKey: .id) ?? UUID()
        name = try container.decode(String.self, forKey: .name)
        bytes = try container.decode(Int.self, forKey: .bytes)
    }

    /// Throws if the upload can never be sent.
    func validate() throws(UploadQueueError) {
        if name.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
            throw .invalidUpload(id: id, reason: .emptyName)
        }
        if bytes < 0 {
            throw .invalidUpload(id: id, reason: .negativeSize)
        }
    }
}

/// Errors the queue itself raises. Errors from the `send` closure are passed
/// through unchanged in ``UploadFailure``.
public enum UploadQueueError: Error, Equatable {
    /// Why an upload was rejected.
    public enum InvalidReason: Sendable, Equatable {
        /// The name is empty or only whitespace.
        case emptyName
        /// The size is below zero.
        case negativeSize
    }

    /// The store file exists but could not be read (permissions, I/O).
    case storeUnreadable(url: URL, description: String)
    /// The store file was read but is not a valid queue. The file is left
    /// untouched so nothing is lost; move or delete it to start fresh.
    case storeCorrupt(url: URL, description: String)
    /// The queue could not be written to disk.
    case storeWriteFailed(url: URL, description: String)
    /// An upload failed validation.
    case invalidUpload(id: UUID, reason: InvalidReason)
}

/// An upload that did not finish during a ``UploadQueue/sendAll()`` run.
public struct UploadFailure: Sendable {
    /// The upload. It is still in ``UploadQueue/pending``.
    public let upload: Upload
    /// The last error `send` threw.
    public let error: any Error
    /// How many times `send` was called for this upload in the run.
    public let attempts: Int
}

/// What one ``UploadQueue/sendAll()`` run did.
public struct SendReport: Sendable {
    /// Uploads that finished and were removed from the queue.
    public internal(set) var succeeded: [Upload] = []
    /// Uploads that failed every attempt. They stay queued for the next run.
    public internal(set) var failed: [UploadFailure] = []
    /// Uploads not finished because the run was cancelled. They stay queued.
    public internal(set) var cancelled: [Upload] = []
    /// Set if saving the queue after a finished upload failed. The in-memory
    /// queue is correct; the file may still list uploads that already finished.
    public internal(set) var saveError: UploadQueueError?
}

/// Sends uploads to a server and keeps the queue on disk.
///
/// The queue is an actor: all state changes are serialized, so concurrent
/// `send` calls cannot corrupt it. Each upload is sent at most once at a time,
/// even if ``sendAll()`` is called again while a run is in progress.
public actor UploadQueue {
    /// Tuning for sending and retrying.
    public struct Configuration: Sendable {
        /// Most uploads sent at the same time. Values below 1 are treated as 1.
        public var maxConcurrentUploads: Int
        /// Most `send` calls per upload in one run, including the first. Values
        /// below 1 are treated as 1.
        public var maxAttempts: Int
        /// Wait before the first retry. Each later retry waits twice as long.
        public var retryDelay: Duration
        /// Whether an error is worth retrying. Return `false` for permanent
        /// failures, such as a server rejecting the file.
        public var isRetryable: @Sendable (any Error) -> Bool

        /// Creates a configuration.
        public init(
            maxConcurrentUploads: Int = 3,
            maxAttempts: Int = 3,
            retryDelay: Duration = .seconds(1),
            isRetryable: @escaping @Sendable (any Error) -> Bool = { _ in true }
        ) {
            self.maxConcurrentUploads = maxConcurrentUploads
            self.maxAttempts = maxAttempts
            self.retryDelay = retryDelay
            self.isRetryable = isRetryable
        }
    }

    /// Uploads not sent yet, in the order they were added.
    public private(set) var pending: [Upload] = []
    /// How many bytes each finished upload took, for the speed estimate.
    public private(set) var finishedBytes: [Int] = []

    private let storeURL: URL
    private let configuration: Configuration
    private let send: @Sendable (Upload) async throws -> Void
    /// Uploads a run is currently sending, so a second run skips them.
    private var inFlight: Set<UUID> = []

    /// Creates a queue that saves to `storeURL` and sends with `send`.
    ///
    /// A missing store file means an empty queue.
    /// - Throws: ``UploadQueueError/storeUnreadable(url:description:)`` or
    ///   ``UploadQueueError/storeCorrupt(url:description:)`` if the file exists
    ///   but cannot be loaded.
    public init(
        storeURL: URL,
        configuration: Configuration = Configuration(),
        send: @escaping @Sendable (Upload) async throws -> Void
    ) throws(UploadQueueError) {
        self.storeURL = storeURL
        self.configuration = configuration
        self.send = send
        self.pending = try Self.load(from: storeURL)
    }

    /// Adds an upload to the end of the queue and saves the queue.
    ///
    /// Adding an upload whose `id` is already queued does nothing.
    /// - Throws: ``UploadQueueError/invalidUpload(id:reason:)`` if the upload
    ///   is invalid, or ``UploadQueueError/storeWriteFailed(url:description:)``
    ///   if saving fails. On a save failure the upload is not added.
    public func enqueue(_ upload: Upload) throws(UploadQueueError) {
        try upload.validate()
        guard !pending.contains(where: { $0.id == upload.id }) else { return }
        let updated = pending + [upload]
        try Self.save(updated, to: storeURL)
        pending = updated
    }

    /// Sends every pending upload not already being sent, up to
    /// ``Configuration/maxConcurrentUploads`` at a time, and returns when all
    /// of them have finished, failed or been cancelled.
    ///
    /// Finished uploads are removed and the queue is saved after each one.
    /// Failed and cancelled uploads stay queued. Cancelling the calling task
    /// stops new sends and cancels the ones in progress.
    @discardableResult
    public func sendAll() async -> SendReport {
        let batch = pending.filter { !inFlight.contains($0.id) }
        inFlight.formUnion(batch.map(\.id))

        var report = SendReport()
        let limit = max(1, configuration.maxConcurrentUploads)
        let send = self.send
        let configuration = self.configuration

        await withTaskGroup(of: Outcome.self) { group in
            var remaining = batch[...]
            var running = 0

            while true {
                // Fill free slots. Once cancelled, start nothing new.
                while running < limit, !Task.isCancelled, let upload = remaining.popFirst() {
                    group.addTask {
                        await Self.deliver(upload, send: send, configuration: configuration)
                    }
                    running += 1
                }
                guard let outcome = await group.next() else { break }
                running -= 1
                record(outcome, into: &report)
            }

            // Uploads never started because the run was cancelled.
            for upload in remaining {
                record(Outcome(upload: upload, result: .cancelled), into: &report)
            }
        }
        return report
    }

    /// Average bytes per finished upload, or `nil` if none has finished.
    public func averageBytes() -> Int? {
        guard !finishedBytes.isEmpty else { return nil }
        // Sum in Double so a long session cannot overflow Int.
        let total = finishedBytes.reduce(0.0) { $0 + Double($1) }
        return Int((total / Double(finishedBytes.count)).rounded())
    }

    // MARK: - Sending

    private struct Outcome: Sendable {
        enum Result: Sendable {
            case success
            case failure(any Error, attempts: Int)
            case cancelled
        }

        let upload: Upload
        let result: Result
    }

    /// Calls `send` until it succeeds, the error is not retryable, attempts run
    /// out, or the task is cancelled.
    private static func deliver(
        _ upload: Upload,
        send: @Sendable (Upload) async throws -> Void,
        configuration: Configuration
    ) async -> Outcome {
        let maxAttempts = max(1, configuration.maxAttempts)
        var delay = configuration.retryDelay
        var attempt = 0
        while true {
            if Task.isCancelled { return Outcome(upload: upload, result: .cancelled) }
            attempt += 1
            do {
                try await send(upload)
                return Outcome(upload: upload, result: .success)
            } catch is CancellationError {
                return Outcome(upload: upload, result: .cancelled)
            } catch {
                if Task.isCancelled { return Outcome(upload: upload, result: .cancelled) }
                guard attempt < maxAttempts, configuration.isRetryable(error) else {
                    return Outcome(upload: upload, result: .failure(error, attempts: attempt))
                }
                do {
                    try await Task.sleep(for: delay)
                } catch {
                    return Outcome(upload: upload, result: .cancelled)
                }
                delay *= 2
            }
        }
    }

    private func record(_ outcome: Outcome, into report: inout SendReport) {
        let upload = outcome.upload
        inFlight.remove(upload.id)
        switch outcome.result {
        case .success:
            finishedBytes.append(upload.bytes)
            pending.removeAll { $0.id == upload.id }
            report.succeeded.append(upload)
            do {
                try Self.save(pending, to: storeURL)
            } catch {
                report.saveError = error
            }
        case let .failure(error, attempts):
            report.failed.append(UploadFailure(upload: upload, error: error, attempts: attempts))
        case .cancelled:
            report.cancelled.append(upload)
        }
    }

    // MARK: - Persistence

    private static func load(from url: URL) throws(UploadQueueError) -> [Upload] {
        let data: Data
        do {
            data = try Data(contentsOf: url)
        } catch let error as CocoaError where error.code == .fileReadNoSuchFile {
            return []
        } catch {
            throw .storeUnreadable(url: url, description: String(describing: error))
        }

        let uploads: [Upload]
        do {
            uploads = try JSONDecoder().decode([Upload].self, from: data)
        } catch {
            throw .storeCorrupt(url: url, description: String(describing: error))
        }

        var seen = Set<UUID>()
        for upload in uploads {
            do {
                try upload.validate()
            } catch {
                throw .storeCorrupt(url: url, description: "Invalid upload \(upload.id): \(error)")
            }
            guard seen.insert(upload.id).inserted else {
                throw .storeCorrupt(url: url, description: "Duplicate upload id \(upload.id)")
            }
        }
        return uploads
    }

    private static func save(_ uploads: [Upload], to url: URL) throws(UploadQueueError) {
        do {
            let data = try JSONEncoder().encode(uploads)
            try FileManager.default.createDirectory(
                at: url.deletingLastPathComponent(),
                withIntermediateDirectories: true
            )
            try data.write(to: url, options: .atomic)
        } catch {
            throw .storeWriteFailed(url: url, description: String(describing: error))
        }
    }
}
