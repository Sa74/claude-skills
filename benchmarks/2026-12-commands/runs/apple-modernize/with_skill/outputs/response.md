Modernized `work/Notes/Sources/Notes/NotesStore.swift`. It builds clean on the macOS 14 target. Every replacement works on macOS 14, so the minimum OS stays where it is.

| File:line | Was | Now | Why |
|---|---|---|---|
| NotesStore.swift:19 | `final class NotesStore: ObservableObject` | `@MainActor @Observable final class NotesStore` | `ObservableObject` is the old observation model. `@Observable` (macOS 14) updates views per property and needs no Combine. `@MainActor` states in the type what the old `DispatchQueue.main` hops only did by convention. |
| NotesStore.swift:21, 23, 25 | `@Published` on `notes`, `query`, `results` | plain stored properties | `@Observable` tracks them. `fileURL` and the new search task are `@ObservationIgnored`. |
| NotesStore.swift:1, 27, 33-36 | `import Combine`, `cancellables`, `$query.debounce(for: .milliseconds(300), scheduler: DispatchQueue.main).sink` | `query`'s `didSet` cancels the old `Task` and starts a new one that sleeps with `Task.sleep(for: .milliseconds(300))` and then searches. Combine import removed. | `$query` doesn't exist under `@Observable`. A cancellable `Task` gives the same trailing debounce with no Combine and no GCD. |
| NotesStore.swift:42 | `NSKeyedUnarchiver.unarchiveObject(with:) as? [Note]` | `try NSKeyedUnarchiver.unarchivedArrayOfObjects(ofClass: Note.self, from:)` | Deprecated since macOS 10.14 (it was the only compiler warning). The old call is not secure coding, so anyone who can write the file can choose which class gets instantiated. The new call decodes only `Note`, which already adopts `NSSecureCoding`. |
| NotesStore.swift:40 | `func loadFromDisk()`: any read failure → silent return; corrupt file → `notes = []` | `func loadFromDisk() throws`: a missing file is still a no-op. Other read errors and decode errors are thrown, and `notes` is left as it was. | The secure unarchiver throws. Before, a corrupt file silently wiped the in-memory notes, and the next save would have made that permanent. **API change:** callers now need `try`. |
| NotesStore.swift:46-55 | `fetchShared(from:completion:)` with `URLSession.dataTask` + `DispatchQueue.main.async` | `@discardableResult func fetchShared(from:) async throws -> Int` using `URLSession.shared.data(from:)` | Completion handler → async/await. The main-queue hop is gone because the method runs on the main actor. A missing body is no longer read as empty data, because the async API returns `Data`, not `Data?`. **API change:** callers move to `try await`. |

Left as is:
- `swift-tools-version:5.10`: not deprecated. Moving to 6.0 turns on Swift 6 language mode and strict concurrency checking. That's a separate decision, and it's yours.
- `fetchShared` still doesn't check the HTTP status, so a 404 or 500 error page would be added as notes. That's error handling, not deprecated API, so it's out of scope for `modernize`. `/apple harden work/Notes` covers it.
- `Note` (NSObject + `NSSecureCoding`): still needed because the file on disk is a keyed archive. Moving to `Codable` would change the file format and need a migration, so I left it.

Build: `swift build` passes with 0 warnings (before: 1 deprecation warning). Tests: none. The package has no test target (`swift test` reports "no tests found"), so nothing checks the debounce or load behaviour. `/apple test NotesStore` would add Swift Testing coverage for both.
