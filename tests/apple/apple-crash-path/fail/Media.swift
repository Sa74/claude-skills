enum Media: Decodable {
    case movie(String)

    init(from decoder: Decoder) throws {
        if let title = try? decoder.singleValueContainer().decode(String.self) {
            self = .movie(title)
            return
        }
        fatalError("Media Decoding: Unknown data type!")
    }
}
