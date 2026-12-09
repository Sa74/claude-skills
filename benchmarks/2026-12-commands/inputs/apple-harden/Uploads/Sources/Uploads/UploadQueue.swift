import Foundation

/// A file waiting to upload.
public struct Upload: Codable, Equatable {
    /// File name.
    public var name: String
    /// Size in bytes.
    public var bytes: Int
    /// Creates an upload.
    public init(name: String, bytes: Int) { self.name = name; self.bytes = bytes }
}

/// Sends uploads to a server and keeps the queue on disk.
public final class UploadQueue {
    /// Uploads not sent yet.
    public var pending: [Upload] = []
    /// How many bytes each finished upload took, for the speed estimate.
    public var finishedBytes: [Int] = []
    private let storeURL: URL
    private let send: (Upload) async throws -> Void

    /// Creates a queue that saves to `storeURL` and sends with `send`.
    public init(storeURL: URL, send: @escaping (Upload) async throws -> Void) {
        self.storeURL = storeURL
        self.send = send
        if let data = try? Data(contentsOf: storeURL) {
            pending = try! JSONDecoder().decode([Upload].self, from: data)
        }
    }

    /// Sends everything pending, several at a time.
    public func sendAll() {
        for upload in pending {
            Task.detached {
                do {
                    try await self.send(upload)
                    self.finishedBytes.append(upload.bytes)
                    self.pending.removeAll { $0 == upload }
                } catch {}
            }
        }
        try? JSONEncoder().encode(pending).write(to: storeURL)
    }

    /// Average bytes per finished upload.
    public func averageBytes() -> Int {
        finishedBytes.reduce(0, +) / finishedBytes.count
    }
}
