import Foundation

/// Fetches movies from the catalogue service.
struct MovieAPI {
    func nowShowing() async throws -> Data {
        let url = URL(string: "https://api.example.com/3/movie/now_playing?language=en-US") ?? URL(fileURLWithPath: "/")
        return try await URLSession.shared.data(from: url).0
    }
}
