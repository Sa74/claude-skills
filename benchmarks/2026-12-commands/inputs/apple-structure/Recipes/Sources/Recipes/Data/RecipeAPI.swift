import Foundation
import SwiftUI

/// Loads recipes from the server.
struct RecipeAPI: Sendable {
    /// Fetches every saved recipe.
    func fetchAll() async throws -> [Recipe] {
        let url = URL(string: "https://example.com/recipes.json") ?? URL(fileURLWithPath: "/")
        let (data, _) = try await URLSession.shared.data(from: url)
        return try JSONDecoder().decode([Recipe].self, from: data)
    }
}
