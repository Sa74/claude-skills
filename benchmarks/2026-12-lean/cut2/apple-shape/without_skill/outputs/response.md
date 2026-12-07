**Recommendation: SwiftData backed by a private CloudKit database, with search done through SwiftData predicates (`localizedStandardContains`). Add a SQLite FTS5 index only if you later need ranked or stemmed search.**

## Why this fits the brief

- **Scale:** a few thousand short notes is small. A predicate scan over title and body takes milliseconds, so a dedicated search engine buys you little at this size.
- **Sync:** SwiftData with `cloudKitDatabase: .private(...)` gives you Mac-to-Mac sync without writing sync code. That matters for a one-person team that has to maintain it.
- **DMG distribution:** CloudKit works outside the App Store. You need the iCloud/CloudKit entitlement, a Developer ID provisioning profile that grants it, and notarization. The sandbox is not required. Test this early, because entitlement or profile mistakes only show up in signed builds.
- **OS support:** the last two macOS releases are well above SwiftData's floor (macOS 14), so the minimum version is not a constraint here. Decide the exact floor when you ship, but any choice of "last two" works.

## Options considered

| Option | Sync | Full-text search | Cost to you | Verdict |
|---|---|---|---|---|
| **SwiftData + CloudKit** | Built in | Predicate substring or word match, no ranking | Lowest | **Pick this** |
| Core Data + `NSPersistentCloudKitContainer` | Built in | Same as above | Slightly more boilerplate, more mature and better documented for edge cases | Fallback if SwiftData bites you |
| SQLite (GRDB) + FTS5 + `CKSyncEngine` | You write it | Best: ranking, stemming, prefix | Highest. You own the schema, migrations, change tokens and conflict handling | Only if search quality is the product |
| Plain files in iCloud Drive (one file per note) + a local index | iCloud Drive | You build the index | Medium. Conflict files and eviction are awkward for small, frequently edited items | No |

## Constraints you accept with the pick

- CloudKit-backed models must have every property optional or defaulted, must have no unique constraints, and must use optional relationships. Design the schema around that from day one, because changing it afterwards is painful.
- Tags: store them as an array on the note (or a small related model) and do not rely on uniqueness. De-duplicate in code.
- Schema changes must be additive once the CloudKit production schema is deployed. Plan the model carefully before first release.
- Sync conflicts resolve as last-writer-wins per record. That is fine for short notes, and the modified date is the tiebreaker you already have.
- Sync needs the user to be signed in to iCloud. Handle the signed-out and over-quota states in the UI explicitly.
- The search limits are no ranking, no stemming and no typo tolerance. If that is not enough, add a local-only FTS5 table rebuilt from the store. It is a derived index and does not sync, so it adds no sync complexity.

## Questions that could change this

1. Do you need ranked or stemmed search (like Spotlight or Bear), or is "contains these words" enough? If ranked, add the local FTS5 index.
2. Will there ever be an iOS app or a non-Apple client? If non-Apple, CloudKit is the wrong choice and you would need your own backend.
3. Are notes plain text, or will they have attachments or images? Large blobs need `.externalStorage` and change the sync cost.
4. Do you have a paid Apple Developer account with the iCloud capability enabled for the app ID? CloudKit sync requires it.
5. Must the data stay readable outside the app (plain files, export)? If yes, add an export feature or reconsider files.

If the answers are "contains is enough, Apple only, text only, yes to the account", go ahead with SwiftData + CloudKit as described above.
