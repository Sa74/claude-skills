**Recommendation: SwiftData with its CloudKit private-database sync. Do search with a plain predicate first, and add a SQLite FTS5 index only if measurement shows you need it.**

Three open questions could change this. They are at the bottom. I've stated what I assumed for each.

## Options

| Option | Sync | Full-text search | Cost / risk |
|---|---|---|---|
| **A. SwiftData + CloudKit** | Built in, near-zero code | `localizedStandardContains` predicate. No FTS engine. | Least code. Sync is a black box. Model rules apply: no unique constraints, every property optional or defaulted. |
| **B. Core Data + `NSPersistentCloudKitContainer`** | Same engine as A, more mature | Same as A, plus you can reach the underlying SQLite | More boilerplate. Same sync and model rules as A. Fewer SwiftData-era bugs. |
| **C. SQLite via GRDB (or raw SQLite3) + FTS5** | You build it with `CKSyncEngine` | Best: ranking, prefix, snippets | Most work. You own conflict resolution, tombstones and change tokens. GRDB is a third-party dependency. |
| **D. Files (one per note) in iCloud Drive** | iCloud Drive, no control | You build your own index | Conflict copies, evicted files, slow enumeration. Poor fit for tags and dates. |

## Why A

- **Deployment target is not a blocker.** "Last two releases" today is macOS 26 and 27. SwiftData needs macOS 14, so it is available on every version you would support. The old reason to avoid SwiftData (needing macOS 14 or later) no longer applies.
- **Scale.** A few thousand short notes is small. A predicate scan over that many rows takes milliseconds, so FTS5 is not justified up front. Building C for that scale is over-engineering.
- **Sync is the expensive part.** A and B give you the same CloudKit sync with almost no code. C means writing a sync engine and maintaining it alone, which is a real ongoing cost for a solo developer.
- **Zero dependencies.** This stays all-Apple.

## Risks

1. **Sync needs Developer ID plus iCloud.** CloudKit works for DMG apps, but it needs the iCloud capability, a provisioning profile embedded in the app, and Developer ID signing. It will not work as an ad-hoc build. Set this up and test a notarized DMG early. Also deploy the CloudKit schema to Production before you ship, or release builds will not sync.
2. **Search quality.** Predicate search is substring matching only. It has no ranking, no stemming and no snippets. If that is too weak, add a derived FTS5 index in a local-only SQLite file, rebuilt from the store. That index is not synced and can be thrown away, so adding it later does not change the sync design.
3. **SwiftData maturity.** If you hit sync or migration bugs, Core Data (B) is the fallback. It uses the same CloudKit mirroring, so the move is contained. Keep the model simple (no ordered relationships, no unique constraints) so that migration stays easy.
4. **Tags.** Store tags as a simple relationship or a string array. Do not make them a separately uniqued entity, because CloudKit mirroring forbids unique constraints. Deduplicate in code.
5. **Conflicts.** CloudKit resolves them last-writer-wins per record. For short notes edited on one Mac at a time, that is acceptable. It is a bad fit for simultaneous edits to the same long note.

## Questions that could change the decision

1. **Will there ever be an iOS or iPadOS companion?** I assumed macOS only. If an iOS app is likely, A and B are even stronger because they carry over directly. D gets worse.
2. **Is the note body plain text or rich text or attachments?** I assumed short plain text. Attachments or images would push you toward `CKAsset` handling and make the CloudKit size limits matter.
3. **Do you need sync without an iCloud account, or sync to non-Apple devices?** I assumed iCloud-only. If you need either, CloudKit is out, and C with a custom backend is the only real path.

If you answer "macOS only, plain text, iCloud-only", go with A. If you answer "not iCloud-only", do not start building until we revisit.
