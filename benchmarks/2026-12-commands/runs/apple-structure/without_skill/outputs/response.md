Here's the split I'd use: two library modules plus a thin app target. Four files are in the wrong place, and all four have the same problem: SwiftUI has leaked below the UI layer. Nothing has been moved yet.

## Proposed layout

```
Recipes/
  Package.swift
  Sources/
    RecipesCore/            library: Foundation + Observation only, no SwiftUI
      Recipe.swift          (the model, without `tint`)
      RecipeLoading.swift   (new protocol: `func fetchAll() async throws -> [Recipe]`)
      RecipeAPI.swift       (conforms to RecipeLoading)
      RecipeStore.swift     (@MainActor @Observable, depends on `any RecipeLoading`)
    RecipesUI/              library: SwiftUI, depends on RecipesCore
      RecipeListView.swift
      Color+Hex.swift
      Recipe+Tint.swift     (`extension Recipe { var tint: Color }`)
    Recipes/                executable: composition root only
      RecipesApp.swift      (builds RecipeAPI -> RecipeStore -> RecipeListView)
  Tests/
    RecipesCoreTests/       Swift Testing: store reload success/failure with a fake RecipeLoading, Recipe decoding
    RecipesUITests/         Color(hex:) parsing
```

Dependency graph: `Recipes -> RecipesUI -> RecipesCore`. RecipesCore must never import SwiftUI. Once it's a separate target, the compiler enforces that.

```swift
targets: [
    .target(name: "RecipesCore"),
    .target(name: "RecipesUI", dependencies: ["RecipesCore"]),
    .executableTarget(name: "Recipes", dependencies: ["RecipesUI", "RecipesCore"]),
    .testTarget(name: "RecipesCoreTests", dependencies: ["RecipesCore"]),
    .testTarget(name: "RecipesUITests", dependencies: ["RecipesUI"]),
]
```

Once the types cross a module boundary they need `public` (Recipe, RecipeStore and its members, RecipeAPI, RecipeLoading, RecipeListView, `Color(hex:)`, `tint`). Everything else stays internal.

## What's in the wrong place

1. **`Model/Recipe.swift`: the model imports SwiftUI and exposes `var tint: Color`.** A domain type that's `Codable` and `Sendable` shouldn't depend on the UI framework. Keep `colorHex: String` in the model and move `tint` into a `Recipe` extension in RecipesUI.

2. **`Model/Color+Hex.swift`: a SwiftUI extension inside the Model folder.** It's presentation code. Move it to RecipesUI.

3. **`Data/RecipeStore.swift`: `var errorBanner: Text?` stores a SwiftUI view value in state.** This is the worst one. It ties the store to SwiftUI, makes the error impossible to check in a test (`Text` isn't Equatable on its content), and swallows the underlying `error`. Replace it with a plain state value, e.g. `private(set) var loadError: LoadError?` (or a `String`), and let RecipeListView turn that into a banner. The store also depends on the concrete `RecipeAPI` type, so it can't be tested without the network. Inject `any RecipeLoading` instead.

4. **`Data/RecipeAPI.swift`: `import SwiftUI` serves no purpose.** It only uses Foundation. Drop the import and move the file to RecipesCore.

5. **`Package.swift`: everything is one `executableTarget`, and there are no test targets.** Folders inside a single target are only a naming convention, so nothing stops any of points 1–4 from coming back. The split above is what enforces the boundaries.

`App/RecipesApp.swift` and `Views/RecipeListView.swift` are already where they belong.

## Not placement problems, but I'd fix them during the move

- `RecipeAPI.fetchAll()` falls back to `URL(fileURLWithPath: "/")` if the URL fails to parse. That turns a programming error into a confusing decode failure. Make it a static constant and fail loudly, or throw a typed error.
- `fetchAll()` never checks the HTTP status code, so a 404 or 500 HTML body shows up as a JSON decode error.

## Options I considered

- **A. Core + UI + App (recommended).** This is the smallest split that makes the SwiftUI-leak mistakes impossible to repeat, and it lets the store be tested without SwiftUI or the network.
- **B. Model / Networking / UI / App (four modules).** This also isolates URLSession, but with one model and one API call it's ceremony for now. Pull `RecipeAPI` out into its own target if you later add persistence or more endpoints.
- **C. Keep one target and just fix the imports.** It's the least work, but nothing enforces the fix, so the same leaks will come back.

## Before I move anything, I need answers to these

1. **How does this ship?** `platforms` lists iOS 17, but an SPM `executableTarget` with `@main App` can't produce an installable iOS app, and on macOS it produces a bare binary with no bundle, Info.plist or signing. If this ships as a real app, the app target should live in an Xcode project that depends on this package's libraries, and the `Recipes` executable target goes away. If it's only meant to run as a macOS tool via `swift run`, the layout above stands as written.
2. **Where should RecipeStore live?** I'd put it in RecipesCore, since with the `Text` gone it only needs Observation, and that keeps it testable without SwiftUI. If you'd rather keep observable state next to the views, it goes in RecipesUI and the store tests move with it.
3. **Is option A the split you want, or do you want networking in its own module now (option B)?**

Once you confirm these, I'll make the moves, add the `public` modifiers and the `RecipeLoading` protocol, and write the Swift Testing tests.
