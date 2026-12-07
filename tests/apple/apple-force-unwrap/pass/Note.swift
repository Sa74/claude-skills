import Foundation

struct Note {
    var title: String
    var body: String?
    var url: URL!  // implicitly unwrapped declaration, not an unwrap

    func summary() -> String {
        guard let body, !body.isEmpty else { return title }
        let isLong = body.count != 0 && !title.isEmpty
        let label = "Wow!"  // a ! inside a string
        return isLong ? "\(title): \(body)" : label
    }

    func legacy(_ value: Int?) -> Int {
        value! // claude-skills-disable apple-force-unwrap
    }
}
