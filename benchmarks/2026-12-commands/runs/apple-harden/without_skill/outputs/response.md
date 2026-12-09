I've rewritten the upload queue to fix all of the problems below and added 19 tests. They pass in Swift 6 language mode, ran 5 times with no flaky results, and the build has no warnings. The public API has changed, so every caller needs updating (see "Breaking changes").

## What was wrong (original `UploadQueue.swift`)

| # | Problem | Effect |
|---|---|---|
| 1 | `try!` decode of the store file | A corrupt or half-written `q.json` crashed the app on every launch |
| 2 | `try?` read treated every error as "no file" | A permissions or I/O error silently gave an empty queue, which was then saved over the real one |
| 3 | `Task.detached` changed `pending` and `finishedBytes` with no synchronisation | Data race: lost updates, crashes from changing the array during iteration |
| 4 | No concurrency limit | "Several at a time" actually meant *all at once* |
| 5 | `catch {}` | Failures were dropped: no retry, no report, no way to know |
| 6 | Queue saved right after starting the sends, before any finished | The file never recorded a completed upload. After a relaunch everything was sent again |
| 7 | Not atomic, no parent directory, `try?` on write | Torn file on a crash (which led to #1); save failures went unnoticed |
| 8 | Removed items by `==` on name and size | Two identical files: one success removed both, so one never uploaded |
| 9 | Calling `sendAll()` again while a run was going | Every upload was sent twice |
| 10 | `averageBytes()` with nothing finished | Divide-by-zero crash |
| 11 | No input checks | Empty names and negative sizes were accepted |
| 12 | Fire-and-forget `sendAll()` | Callers couldn't wait for it, cancel it, or see results |

## What changed

- **`UploadQueue` is now an `actor`.** All state changes go through one place, so #3 is fixed by design rather than by locks. Package moved to `swift-tools-version:6.0` so the compiler checks for data races.
- **Bounded concurrency** with a `TaskGroup`: at most `maxConcurrentUploads` (default 3) run at once. New uploads start only as earlier ones finish.
- **Retries**: up to `maxAttempts` (default 3) per run, waiting `retryDelay` (default 1 s) and doubling the wait each time. An `isRetryable` check lets you stop retrying permanent errors (for example a 4xx).
- **`sendAll() async -> SendReport`** returns `succeeded`, `failed` (each with its error and attempt count), `cancelled`, and `saveError`. Failed and cancelled uploads stay queued for the next run.
- **Cancellation**: cancelling the calling task stops new sends, cancels the ones running, and keeps all unfinished uploads queued. A `CancellationError` is never counted as a failure or retried.
- **Re-entrancy**: a set of in-flight IDs means overlapping `sendAll()` calls never send the same upload twice. A second call picks up only items that aren't already being sent, such as ones added during the run.
- **Identity**: `Upload` gets an `id: UUID`. Old files without `id` still load, and each entry gets a new ID.
- **Persistence**:
  - Atomic write, and the parent directory is created if missing.
  - The queue is saved after each `enqueue` and after each finished upload.
  - A missing file means an empty queue.
  - An unreadable file throws `.storeUnreadable`.
  - Bad JSON, invalid entries or duplicate IDs throw `.storeCorrupt`. **The file is left untouched**, so nothing is silently lost.
- **`enqueue(_:)`** is the new way to add uploads.
  - It rejects empty or whitespace names and negative sizes.
  - Adding an `id` that is already queued does nothing.
  - If the save fails, the queue in memory stays unchanged, so memory and disk don't drift apart.
- **`averageBytes() -> Int?`** returns `nil` when nothing has finished. It sums as a `Double`, so the total can't overflow.

## Breaking changes (every caller must update)

- `try UploadQueue(storeURL:configuration:send:)`: the init now throws. The `send` closure must be `@Sendable`.
- `pending` and `finishedBytes` are now read-only and must be read with `await`. Use `enqueue` instead of appending to `pending`.
- `await queue.sendAll()` instead of the fire-and-forget call.
- `averageBytes()` returns an optional.

## Decisions I made without you (say if you want any changed)

1. **Corrupt store: throw, don't auto-recover.** The other option was to move the bad file aside and start empty. That keeps the app running but drops the user's queue without telling them. I chose to throw so the caller decides.
2. **Uploads that fail every attempt stay queued for good.** There is no "dead letter" list and no limit across runs. A file the server always rejects will be retried on every `sendAll()`, once per run if `isRetryable` returns false for that error. If you want to drop or park such uploads after N runs, that needs a policy from you.
3. **If saving after a finished upload fails, it is reported, not thrown.** The upload has already happened, so throwing would throw away the report. The side effect: after a relaunch, that upload may be sent again. Your server should handle a repeat upload safely, keyed on `Upload.id`.

## Not changed

- `finishedBytes` still grows for as long as the queue object exists. I kept it because it is public API. If the speed estimate only needs the average, a running total and count would be enough.

## Files

- `work/Uploads/Sources/Uploads/UploadQueue.swift`
- `work/Uploads/Tests/UploadsTests/UploadQueueTests.swift`: 19 tests covering:
  - missing, corrupt, unreadable and old-format stores
  - validation
  - save failure
  - the concurrency limit
  - retry, giving up, and errors that aren't retried
  - identical uploads
  - overlapping `sendAll()` calls
  - cancellation
  - empty average
- `work/Uploads/Package.swift`: tools version 5.10 → 6.0.
