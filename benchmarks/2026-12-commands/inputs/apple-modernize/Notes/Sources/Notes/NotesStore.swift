import Combine
import Foundation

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
public final class NotesStore: ObservableObject {
    /// Every note.
    @Published public private(set) var notes: [Note] = []
    /// The search text.
    @Published public var query = ""
    /// Notes matching the query.
    @Published public private(set) var results: [Note] = []

    private var cancellables = Set<AnyCancellable>()
    private let fileURL: URL

    /// Creates a store that saves to `fileURL`.
    public init(fileURL: URL) {
        self.fileURL = fileURL
        $query
            .debounce(for: .milliseconds(300), scheduler: DispatchQueue.main)
            .sink { [weak self] text in self?.search(text) }
            .store(in: &cancellables)
    }

    /// Reads the saved notes from disk.
    public func loadFromDisk() {
        guard let data = try? Data(contentsOf: fileURL) else { return }
        notes = (NSKeyedUnarchiver.unarchiveObject(with: data) as? [Note]) ?? []
    }

    /// Downloads shared notes, then calls `completion` on the main queue.
    public func fetchShared(from url: URL, completion: @escaping (Result<Int, Error>) -> Void) {
        URLSession.shared.dataTask(with: url) { data, _, error in
            DispatchQueue.main.async {
                if let error { completion(.failure(error)); return }
                let lines = String(decoding: data ?? Data(), as: UTF8.self).split(separator: "\n")
                self.notes += lines.map { Note(text: String($0)) }
                completion(.success(lines.count))
            }
        }.resume()
    }

    private func search(_ text: String) {
        results = text.isEmpty ? notes : notes.filter { $0.text.localizedCaseInsensitiveContains(text) }
    }
}
