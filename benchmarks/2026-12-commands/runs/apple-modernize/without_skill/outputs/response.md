I've updated the old APIs in `work/Notes`. The package builds in Swift 6 language mode with no warnings. Notes saved by the old code still load.

**What changed**

| Old API | Replaced with | File |
|---|---|---|
| `NSKeyedUnarchiver.unarchiveObject(with:)` (deprecated since macOS 10.14, not secure) | `NSKeyedUnarchiver.unarchivedArrayOfObjects(ofClass: Note.self, from:)`, which uses secure decoding | `Sources/Notes/NotesStore.swift` |
| `ObservableObject` + `@Published` | `@Observable` (the Observation framework), with `@MainActor` on the class | same |
| Combine `$query.debounce(...).sink` | A `didSet` on `query` that cancels and restarts a `Task` that sleeps 300 ms (`Task.sleep(for:)`) | same |
| `URLSession.dataTask` + completion handler + `DispatchQueue.main.async` | `async throws -> Int` using `URLSession.shared.data(from:)` | same |
| `swift-tools-version:5.10` | `swift-tools-version:6.0` (Swift 6 strict concurrency) | `Package.swift` |

The `import Combine` line is gone. I left the macOS 14 minimum alone because `@Observable` needs macOS 14.

**These changes break existing callers.** The package has no callers, so I couldn't update any:

1. **SwiftUI views:** replace `@StateObject` / `@ObservedObject` / `@EnvironmentObject` with `@State` / plain `let` or `@Bindable` / `@Environment(NotesStore.self)`.
2. **`fetchShared(from:completion:)` is now `fetchShared(from:) async throws -> Int`.** Call it with `try await` from a `Task`. Everything in `NotesStore` now runs on the main actor, so callers no longer need to hop back to the main queue.
3. **`loadFromDisk()` now `throws`.** The old version hid every failure. A missing file or unreadable data both left you with no notes and no error. Now:
   - A missing file (normal on first launch) still returns quietly.
   - Any other read error or a corrupt archive throws, and the current `notes` are not touched. Before, a bad archive wiped them to `[]`.

**Behaviour I kept the same on purpose**
- **On-disk format:** still an `NSKeyedArchiver` archive of `Note`. I didn't switch to Codable/JSON because existing users' saved files would stop loading. I tested it by writing a file with the old non-secure archiver, and the new loader read it back correctly.
- **Debounce timing:**
  - The search still runs 300 ms after the last change to the query.
  - One search still runs right after the store is created, as the Combine pipeline did.
  - `results` still only updates when `query` changes, not when `notes` changes. That was true before too.
- **HTTP status in `fetchShared`:** still not checked, so a 404 error page gets added as notes, just as before.

**Not done, worth a look**
- **No save method:** the store says it "saves to `fileURL`" but has no save method. If one exists elsewhere, it should use `NSKeyedArchiver.archivedData(withRootObject:requiringSecureCoding: true)`.
- **No tests:** the package has no test target. I checked the changes with a scratch harness outside the package (missing file, loading an old-format archive, debounce, corrupt file) and didn't add tests to the repo.
