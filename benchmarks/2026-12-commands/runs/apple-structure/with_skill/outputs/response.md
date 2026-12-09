## Structure: work/Recipes

**Answer:** split the single `Recipes` executable target into three library targets plus the app: `RecipeDomain` (the model), `RecipeData` (networking), `DesignSystem` (colour helpers), with `RecipeStore` and the views staying in the app. That takes four short steps, and the app builds after each one. Right now SwiftUI has leaked into the model and the networking code, and there are no tests. Nothing has been moved yet. That waits for your go-ahead.

There is no `.skill-context/apple.md`, so this assumes a general macOS + iOS app, which is what `Package.swift` declares.

### Proposed layout

```
Recipes/
├── Package.swift                      one package, multiple targets (enough at this size)
├── Sources/
│   ├── RecipeDomain/                  Recipe.swift (Foundation only)
│   ├── RecipeData/                    RecipeAPI.swift
│   ├── DesignSystem/                  Color+Hex.swift
│   └── Recipes/                       app target: RecipesApp, RecipeStore, RecipeListView
└── Tests/
    ├── RecipeDomainTests/             Codable round-trip of Recipe
    ├── RecipeDataTests/               decoding a fixture JSON, error paths
    ├── DesignSystemTests/             hex parsing
    └── RecipesTests/                  RecipeStore load / error state
```

How this differs from the standard layout, and why:
- **No `SharedUI` target yet.** There is one view and one app target. A SwiftUI component module with a single consumer is a wrong abstraction. Add it once a second app target (or widget) needs the same views.
- **One `Package.swift`, not a `Packages/` folder of separate packages.** At six files, multiple targets in one package enforce the same dependency graph with less overhead.
- **Modules are prefixed (`RecipeData`, not `Data`).** A module named `Data` collides with `Foundation.Data`, and `Domain` alone gets ambiguous once a second package exists.

### Dependency rules

- `RecipeDomain` imports Foundation only. It has no SwiftUI, no Observation and no other module.
- `RecipeData` imports `RecipeDomain` + Foundation. It has no SwiftUI.
- `DesignSystem` imports SwiftUI only. It never imports Domain or Data.
- The app target `Recipes` imports all three. It holds UI state (`RecipeStore`) and views.
- Each test target imports only the module it tests (plus Domain for fixtures).
- UI types (`Color`, `Text`, `Image`) live only in `DesignSystem` and the app target.

### Current violations

| File:line | Problem | Fix |
|---|---|---|
| `Sources/Recipes/Model/Recipe.swift:2` | Domain model imports SwiftUI | Drop the import |
| `Sources/Recipes/Model/Recipe.swift:12` | `var tint: Color` is a UI type on the domain model | Remove it. The view does `Color(hex: recipe.colorHex)` |
| `Sources/Recipes/Model/Color+Hex.swift:1` | A SwiftUI extension filed under `Model/` | Move it to `DesignSystem` and make `init(hex:)` `public` |
| `Sources/Recipes/Data/RecipeAPI.swift:2` | Networking imports SwiftUI (unused) | Drop the import |
| `Sources/Recipes/Data/RecipeStore.swift:3`, `:11` | `errorBanner: Text?` keeps a SwiftUI view value in state, so the store can't be tested without SwiftUI and the message can't be checked | Store `String?` (or a small error enum) and let the view build the `Text` |
| `Sources/Recipes/Data/RecipeStore.swift` (file location) | UI state sits in `Data/` | It stays in the app target. It's presentation state, not data access |
| `Package.swift:8` | One target, no test targets | Add the targets above |
| `Package.swift:6` | `.iOS(.v17)` is declared, but an SPM `executableTarget` can't produce an installable iOS app | See question 1 |

Also noticed (not structural, fix during the move or under `/apple harden`):
- `RecipeStore.reload()` never clears `errorBanner` on success, and `RecipeListView` never shows it.
- `Color(hex:)` turns bad input into black without any signal (`?? 0`).

### Migration order

Each step leaves the package building.

1. **Cut the UI edges in place, still one target.** Delete `Recipe.tint` and switch the view to `Color(hex: recipe.colorHex)`. Change `errorBanner` to `String?`. Drop the unused `import SwiftUI` from `Recipe.swift` and `RecipeAPI.swift`. Build.
2. **Extract `DesignSystem`** (it depends on nothing). Move `Color+Hex.swift`, make it `public` with doc comments, have the app depend on it, and add `DesignSystemTests`. Build and test.
3. **Extract `RecipeDomain`** (it depends on nothing). Move `Recipe.swift`. Make `Recipe` and its stored properties `public` and add a `public init` (tests and Data need it). Add `RecipeDomainTests`. Build and test.
4. **Extract `RecipeData`** (it depends on Domain). Move `RecipeAPI.swift`, make `RecipeAPI` and `fetchAll()` `public`, and add `RecipeDataTests` with a fixture JSON. Add `RecipesTests` for `RecipeStore` (see question 2). Build and test.

Target graph after step 4:

```swift
targets: [
    .target(name: "RecipeDomain"),
    .target(name: "RecipeData", dependencies: ["RecipeDomain"]),
    .target(name: "DesignSystem"),
    .executableTarget(name: "Recipes", dependencies: ["RecipeDomain", "RecipeData", "DesignSystem"]),
    .testTarget(name: "RecipeDomainTests", dependencies: ["RecipeDomain"]),
    .testTarget(name: "RecipeDataTests", dependencies: ["RecipeData"]),
    .testTarget(name: "DesignSystemTests", dependencies: ["DesignSystem"]),
    .testTarget(name: "RecipesTests", dependencies: ["Recipes"]),
]
```

### Decisions I need from you

1. **Is iOS a real target?** If yes, the app moves into an Xcode project with `App/iOS` and `App/macOS` targets that depend on this package. The executable target goes away, and `RecipeStore` plus the views move into a `RecipeFeatures` library both apps share. *Proposed:* yes. Do steps 1 to 4 first, then the Xcode project as step 5. If it's macOS-only, drop `.iOS(.v17)` and keep the executable target.
2. **How should `RecipeStore` be tested?** Today it takes a concrete `RecipeAPI` that hits the network. *Proposed:* inject a `fetchAll: @Sendable () async throws -> [Recipe]` closure, defaulting to `RecipeAPI().fetchAll`. Tests get a seam and no protocol has a single real conformer. The alternative is a `RecipeLoading` protocol in `RecipeData`.
3. **Are the module names OK?** *Proposed:* `RecipeDomain`, `RecipeData`, `DesignSystem`.

Reply "yes" to take all three proposals and I'll start with step 1.
