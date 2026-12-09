I hardened `work/Uploads`. `UploadQueue` had five ways to fail in real use: it crashed on a bad queue file, raced on shared state, lost errors without a trace, saved the queue before any upload finished, and divided by zero. All five are fixed and each has a test. The build has 0 warnings under strict concurrency, all 17 tests pass (3 runs in a row), and `audit.py` finds nothing (it found 2 problems before).

## Cases

| Case | Before | Now | Test |
|---|---|---|---|
| Damaged queue file | `try!` decode crashed the app at launch, and kept crashing on every launch after | `init` throws `UploadQueueError.storeCorrupt` and the caller decides what to do | `corruptStoreThrowsInsteadOfCrashing` |
| Queue file can't be read (permissions, I/O) | Ignored by `try?`, so the queue quietly started empty | Throws `.storeUnreadable` with the reason | `unreadableStoreThrowsStoreUnreadable` |
| No file / empty file (first launch) | No file worked; a 0-byte file crashed | Both load as an empty queue | `startsEmptyWithoutAFile`, `emptyStoreFileLoadsAsEmptyQueue` |
| Upgrade from the previous version | n/a | File format is unchanged; an old file loads as is | `loadsQueueSavedByPreviousVersion` |
| Shared state across tasks | `Task.detached` children changed `pending` and `finishedBytes` at the same time (data race, could corrupt the arrays) | `UploadQueue` is an `actor`; `Upload` is `Sendable`; `send` is `@Sendable`; strict concurrency is on in `Package.swift` | All `sendAll` tests |
| Queue saved too early | Saved right after starting the sends, so the file still listed every upload. After a relaunch, finished uploads were sent again | Saved after each finished upload, with `.atomic` writes, so a crash or full disk never leaves a cut-off file | `sendAllWaitsForSendsAndPersistsOnlyUnsentUploads` |
| Upload fails | Empty `catch {}`: the error was lost and the caller never found out | `sendAll()` returns a `SendReport` with `sent` and `failed` (each failure keeps its upload and its error). Failed uploads stay queued | `sendAllWaitsForSendsAndPersistsOnlyUnsentUploads` |
| Two identical uploads, one fails | `removeAll { $0 == upload }` dropped both, so the failed one was lost | Removes one copy for each success | `identicalUploadsAreRemovedOneAtATime` |
| Many uploads | No limit: 500 files started 500 requests at once | At most `maxConcurrentSends` at a time (default 4) | `manyUploadsNeverExceedConcurrencyLimit` |
| `sendAll()` called twice | Every upload was sent twice | The second call throws `.alreadySending`; `isSending` is available for the UI | `secondSendAllWhileSendingThrowsAlreadySending` |
| Task cancelled (app quits, view goes away) | Detached tasks ignored cancellation | Stops starting new sends and throws `CancellationError`. Unsent uploads stay queued and are not reported as failures | `cancellingLeavesUnsentUploadsQueued` |
| Disk full / store read-only | `try?` dropped the write error | `enqueue` throws `.saveFailed` and leaves the queue unchanged. `sendAll` throws `.saveFailed` and stops sending more | `enqueueSaveFailureLeavesQueueUnchanged`, `saveFailureDuringSendIsThrown` |
| Missing store folder | Write failed without a sound | Folder is created on save | `enqueuePersistsAndCreatesMissingDirectory` |
| No finished uploads yet | `averageBytes()` divided by zero and crashed | Returns `Int?`, `nil` until something finishes | `averageBytesIsNilBeforeAnyUploadFinishes`, `averageBytesAveragesFinishedUploads` |
| Error shown to a user | None | Every `UploadQueueError` is a `LocalizedError` with a `String(localized:)` message | `everyQueueErrorHasAUserFacingMessage` (4 cases) |

Accessibility and locale: this package has no UI, so VoiceOver, Dynamic Type, Reduce Motion and right-to-left layout don't apply. Error messages use `String(localized:)`, so they can be translated.

## API changes (callers must update)

- `UploadQueue` is now an `actor`. Reads need `await` (`await queue.pending`).
- `init` now `throws`, and `send` must be `@Sendable`. There's a new optional `maxConcurrentSends:`.
- `pending` and `finishedBytes` are `private(set)`. Use the new `enqueue(_:)` to add uploads; it saves before it returns. Before, adding to `pending` never saved.
- `sendAll()` is now `async throws` and returns a `@discardableResult SendReport`.
- `averageBytes()` returns `Int?`.

## Decisions I made (say if you want them changed)

- **Damaged file → throw, not delete.** The app decides whether to tell the user, move the file aside or start fresh. Deleting it quietly would lose uploads the user still expects to send.
- **A failed save still updates memory.** The upload really did reach the server, so `pending` drops it. The next successful save fixes the file. If the app quits before that, the upload is sent again on next launch. A duplicate upload is the safer failure than a lost one.
- **Swift 6 language mode not turned on.** I left `swift-tools-version:5.10` and turned on `StrictConcurrency`. That gives the same race checking without raising the required toolchain.

## Build and tests

- `swift build --build-tests` (clean): succeeded, 0 warnings, 0 errors.
- `swift test`: 17 tests (20 with the argument cases), all passed. Run 3 times, no flakes.
- `scripts/audit.py`: 0 findings (before: `try!` at line 27, empty `catch` at line 39).

Files changed:
- `work/Uploads/Package.swift`
- `work/Uploads/Sources/Uploads/UploadQueue.swift`
- `work/Uploads/Tests/UploadsTests/UploadQueueTests.swift`
