import SwiftUI

struct RecipeListView: View {
    let store: RecipeStore

    var body: some View {
        List(store.recipes) { recipe in
            Label("\(recipe.title), \(recipe.minutes) min", systemImage: "fork.knife").foregroundStyle(recipe.tint)
        }
        .task { await store.reload() }
    }
}
