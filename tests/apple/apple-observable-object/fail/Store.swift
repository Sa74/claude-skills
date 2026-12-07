import Combine

final class NoteStore: ObservableObject {
    @Published var notes: [String] = []
}
