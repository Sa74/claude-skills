Question: How should the notes app store data (few thousand short notes, tags, modified date, full-text search, sync between the user's Macs, DMG distribution)?

Unclear (answers I need before this becomes a decision):
1. Minimum macOS: you said "at least the last two releases". Today that is macOS 26 and 27. Confirm 26 as the floor? This is your call, not mine. It decides whether SwiftData is usable at all (it needs macOS 14+, so both options below are fine at 26).
2. Is an iOS/iPadOS companion planned in the next year or two? If yes, CloudKit-backed storage is almost certainly right. If never, file-based sync (option D) becomes a real contender.
3. What does "full-text search" mean to you: type-and-filter substring matching, or ranked results with stemming and phrase/prefix queries? A few thousand short notes scan in milliseconds, so substring needs no search engine. Ranking would.
4. Can a conflict (same note edited on two Macs) resolve as "latest edit wins per record", or do you need field-level or text merge?

No `.skill-context/apple.md` exists, so there are no earlier decisions to conflict with. I took the brief's "indie, DMG only" as given. Note the skill's indie default assumes DMG plus Mac App Store, and the brief says DMG only, so I treated the brief as the decision.

| Option | Now | In 3 releases | Platforms | Testability | Risk |
|---|---|---|---|---|---|
| A. SwiftData + CloudKit private database (`ModelConfiguration` with CloudKit); search via `localizedStandardContains` predicate | Least code. Sync is built in. Search is a scan, which is fine at this size. | Apple's stated direction for persistence; first-party. | macOS, iOS, iPadOS, visionOS | Good: in-memory `ModelContainer` in Swift Testing. CloudKit sync itself is device-only. | Younger framework with a thinner debugging story than Core Data. CloudKit forces schema rules: no unique constraints, optional or defaulted properties, optional relationships. No ranking or stemming in search. |
| B. Core Data + `NSPersistentCloudKitContainer` | Same sync, more boilerplate. Same search limit (`CONTAINS[cd]`). | Stable and mature, not where Apple is investing. | Same | Good | Same CloudKit schema rules. Writing new Core Data code in 2026 only pays if SwiftData blocks you. |
| C. SQLite with FTS5 (GRDB or raw) + own sync on `CKSyncEngine` | Most work by far. You own the schema, migrations, change tracking, tombstones and conflict logic. | Highest maintenance load for one developer. GRDB is a third-party dependency. | Same, plus any SQLite platform | Best for search and storage (plain SQL, in-memory DB). Sync logic needs its own tests. | Sync bugs lose user data. Only justified if you need ranked search now. |
| D. One Markdown/JSON file per note in an iCloud Drive container, in-memory index for tags and search | Simple to reason about. Sync is "free". No CloudKit schema. | Stable. | Mac, iOS | Good (plain files) | Sync is file-level: conflicts produce duplicate or conflicted files and iCloud Drive's eager-download and eviction behaviour is outside your control. A few thousand tiny files is workable but not pleasant. Tags and modified date live in file contents or xattrs and need your own index. |

DMG-specific constraint that applies to A, B and C: CloudKit in a Developer ID app needs the iCloud/CloudKit entitlement and an embedded provisioning profile that grants it, signed with your Developer ID. It works outside the App Store, but the profile becomes part of your signing and notarization pipeline, and you must test a notarized DMG build, not only Xcode debug runs. The user must be signed into iCloud for sync to work. Without it the app should still work locally. Check this on a clean machine before you commit.

Recommendation: A, SwiftData with CloudKit, minimum macOS 26 (pending your answer to 1). It is the only option that meets sync and a tidy store with no custom sync code, which is the biggest maintenance and data-loss risk for a solo developer. Treat search as one function over the store using `localizedStandardContains`. At a few thousand short notes that costs milliseconds. If your answer to 3 is "ranked, stemmed, phrase search", then A does not satisfy it and the honest choice is C (accepting the sync cost) or A plus a separate derived FTS5 index. Say so before building, not after.

Design rules that go with A, so the choice stays cheap to change:
- Model with CloudKit's rules from day one (defaults on every property, no unique constraints, optional relationships). Retrofitting them later forces a migration.
- Tags: store as a plain `[String]` on the note unless you need tag rename or tag-level metadata. A separate `Tag` model needs optional many-to-many relationships under CloudKit.
- Keep the SwiftData types in a Data module behind your own plain Swift domain types, with SwiftUI never importing storage. This is also what lets you replace the store later.
- Deploy the CloudKit schema to Production before shipping the DMG. Development-only schemas do not reach customers.

Conflicts with earlier decisions: none recorded.

Waiting for: your yes on A (or a different pick), plus answers to questions 1 to 4. On a yes I will record the decision, the minimum OS, and the CloudKit rules above in `.skill-context/apple.md`. I have not written code or changed anything else.
