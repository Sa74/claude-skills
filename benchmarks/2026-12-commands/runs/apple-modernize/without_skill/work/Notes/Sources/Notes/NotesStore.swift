import Foundation
import Observation

/// A note the user wrote.
public final class Note: NSObject, NSSecureCoding, Identifiable {
    public static var supportsSecureCoding: Bool { true }
    /// The note's text.
    public let text: String
    /// Creates a note.
    public init(text: String) { self.text = text }
    public func encode(with coder: NSCoder) { coder.encode(text, forKey: "text") }
    public required init?(coder: NSCoder) {
        guard let text = coder.decodeObject(of: NSString.self, forKey: "text") as String? else { return nil }
        self.text = text
    }
}

/// Holds the notes and the search query for the notes window.
@MainActor
@Observable
public final class NotesStore {
    /// Every note.
    public private(set) var notes: [Note] = []
    /// The search text. Setting it updates `results` after a 300 ms pause in typing.
    public var query = "" {
        didSet { scheduleSearch() }
    }
    /// Notes matching the query.
    public private(set) var results: [Note] = []

    @ObservationIgnored private let fileURL: URL
    @ObservationIgnored private var searchTask: Task<Void, Never>?

    /// How long `query` must stay unchanged before the search runs.
    private static let searchDebounce: Duration = .milliseconds(300)

    /// Creates a store that saves to `fileURL`.
    public init(fileURL: URL) {
        self.fileURL = fileURL
        // The Combine pipeline this replaces emitted the initial query, so run one search on start.
        scheduleSearch()
    }

    /// Reads the saved notes from disk.
    ///
    /// A missing file is the normal first-launch state and leaves `notes` unchanged.
    /// - Throws: The read error for any other file failure, or the decoding error if the
    ///   file is not a keyed archive of notes. `notes` is left unchanged when this throws.
    public func loadFromDisk() throws {
        let data: Data
        do {
            data = try Data(contentsOf: fileURL)
        } catch let error as CocoaError where error.code == .fileReadNoSuchFile {
            return
        }
        notes = try NSKeyedUnarchiver.unarchivedArrayOfObjects(ofClass: Note.self, from: data) ?? []
    }

    /// Downloads shared notes, one per line, and appends them to `notes`.
    /// - Returns: The number of notes added.
    /// - Throws: The `URLSession` error if the download fails.
    public func fetchShared(from url: URL) async throws -> Int {
        let (data, _) = try await URLSession.shared.data(from: url)
        let lines = String(decoding: data, as: UTF8.self).split(separator: "\n")
        notes += lines.map { Note(text: String($0)) }
        return lines.count
    }

    private func scheduleSearch() {
        searchTask?.cancel()
        searchTask = Task { [weak self] in
            do {
                try await Task.sleep(for: Self.searchDebounce)
            } catch {
                // Cancelled because the query changed again; the newer task searches instead.
                return
            }
            guard let self else { return }
            self.search(self.query)
        }
    }

    private func search(_ text: String) {
        results = text.isEmpty ? notes : notes.filter { $0.text.localizedCaseInsensitiveContains(text) }
    }
}
