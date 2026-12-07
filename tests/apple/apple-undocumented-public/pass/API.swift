/// A note the user wrote.
public struct Note: Sendable {
    /// The note's title.
    public let title: String

    /// Creates a note.
    /// - Parameter title: The title.
    @inlinable
    public init(title: String) { self.title = title }

    let internalOnly = 0
}

public extension Note {
    /** Whether the title is empty. */
    var isUntitled: Bool { title.isEmpty }
}
