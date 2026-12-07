**Recommendation: SwiftData with CloudKit sync (private database). Do search with a predicate over the note text at first. Add a separate local SQLite FTS5 index only if the search turns out to need it.**

I'm treating "last two releases" as macOS 26 and 27, since 27 is current. Both have SwiftData and CKSyncEngine. If you meant something older, see the questions below.

## Options

| Option | Sync | Full-text search | Cost and risk |
|---|---|---|---|
| **SwiftData + CloudKit** (recommended) | Built in. Syncs via `ModelConfiguration(cloudKitDatabase:)` | `#Predicate` with `localizedStandardContains`. This is a scan, with no ranking or stemming. A few thousand short notes scan in milliseconds. | Least code. SwiftData is the youngest framework here, so some of its bugs are still being found. |
| **Core Data + `NSPersistentCloudKitContainer`** | Same CloudKit mirroring, mature, works back to macOS 10.15 | Same limits as SwiftData: predicate scan | Verbose, but the most proven. Choose this only if you need to support older than macOS 14, or if SwiftData bites you. |
| **SQLite (GRDB or raw) + FTS5 + CKSyncEngine** | Hand-written. You map records to CloudKit and handle tokens, conflicts and retries yourself. | Best: ranking, prefix search, tokenizers, snippets | Most control and most code. You maintain the sync layer yourself, forever. |
| **Plain files (Markdown/JSON) in iCloud Drive** | iCloud Drive | You build your own index | Conflict files and partial downloads make it fragile. Not worth it for structured data with tags. |

Why SwiftData first:
- Sync is the hardest part of this brief, and CloudKit mirroring gives it to you for free.
- A few thousand short notes do not need an inverted index. FTS5's advantages (ranking, stemming, speed at 100k+ rows) don't matter at this size.
- You can add FTS5 later without touching the sync layer. Keep a rebuildable index in a separate local SQLite file, fed from the store. Nothing is lost if it gets corrupted, because you just rebuild it. This avoids paying for a custom sync engine just to get better search.

## Constraints to design for now (expensive to fix later)

1. **DMG distribution is fine for CloudKit**, but you need a Developer ID provisioning profile that carries the iCloud/CloudKit entitlement. Set this up in your signing and notarization pipeline early, because it breaks easily.
2. **The CloudKit production schema can only grow.** You can add fields but you can't remove or retype them. Settle the model carefully before the first release, and add fields only afterwards.
3. **Model rules imposed by CloudKit mirroring:** no unique constraints, every property optional or defaulted, and relationships must be optional. Model tags as a string array or a simple to-many relationship, depending on whether you need tag rename or merge.
4. **Conflicts are resolved by last writer wins** (per record). That is acceptable for notes as long as you never need to merge edits to the same note made on two Macs while offline. If you do, that pushes you towards the custom option.
5. **Sync needs the user to be signed into iCloud.** Decide what the app does without it: local-only mode or a clear prompt.
6. **Run a CloudKit sync test on two physical Macs** before you commit fully to this option. Sync issues don't show up in unit tests.

## Questions that could change the decision (in priority order)

1. **Does search need ranking, stemming, typo tolerance, or search over very large note bodies?** If yes, add the FTS5 side index from the start. If a plain substring match is enough, skip it.
2. **Is requiring iCloud for sync acceptable?** If you want sync that works without iCloud, or later on Windows or the web, CloudKit is the wrong layer and you need a custom backend.
3. **Will you ever support a minimum older than macOS 14, or did you mean something other than 26 and 27?** Older than 14 rules out SwiftData and means Core Data.
4. **Do users need to keep their notes as plain files (Markdown on disk) or export them?** If the files are the source of truth, the design changes.
5. **Are there attachments or large bodies (images, long documents)?** The brief says short notes. If attachments come later, plan for CKAsset or external storage.

If you have no strong answers to 1 and 2, go with SwiftData and CloudKit as above.
