import Foundation
import Observation
import SwiftUI

/// Holds the recipes shown in the list.
@MainActor
@Observable
final class RecipeStore {
    private let api: RecipeAPI
    private(set) var recipes: [Recipe] = []
    var errorBanner: Text?

    init(api: RecipeAPI) { self.api = api }

    /// Reloads from the server.
    func reload() async {
        do { recipes = try await api.fetchAll() } catch { errorBanner = Text("Couldn't load recipes.") }
    }
}
