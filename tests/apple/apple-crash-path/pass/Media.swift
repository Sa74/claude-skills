enum Media: Decodable {
    case movie(String)

    init(from decoder: Decoder) throws {
        let title = try decoder.singleValueContainer().decode(String.self)
        self = .movie(title)
    }
}
