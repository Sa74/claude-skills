import Foundation

struct Note {
    var body: String?

    func length() -> Int {
        return body!.count
    }
}
