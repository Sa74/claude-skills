Question: How should the notes app store, search and sync a few thousand short notes (tags, modified date) on macOS, shipped as a DMG?

Unclear (batched; my proposed answer in brackets, so a "yes" settles it):
1. Is iCloud-only sync acceptable, i.e. every user is signed into iCloud and no Windows/Android/web client is planned? [Yes.] A non-Apple client would rule out CloudKit-backed options.
2. Minimum macOS: you said "last two releases". Today that is macOS 26 and 27, both above the macOS 14 floor of SwiftData. [Minimum = macOS 26.] Dropping users is your call (Rule 1), so please confirm the number.
3. Is search "find notes containing these words" (substring/word match, no ranking, no typo tolerance)? [Yes.] Ranked or fuzzy search would push toward SQLite FTS5.
4. Are you willing to accept the CloudKit schema limits in the model (every attribute optional or defaulted, no unique constraints, optional relationships)? [Yes.] These are hard rules of CloudKit-backed stores and are cheap to honour now and painful to retrofit.
5. Do you have, or will you add, an iCloud container and the CloudKit entitlement under your Developer ID provisioning profile? CloudKit works in DMG builds, but it needs the profile and a separately deployed production schema. [Yes.] This is the main DMG-specific setup cost.

No `.skill-context/apple.md` exists in work/, so there are no prior decisions to conflict with. Project context is inferred from BRIEF.md only.

| Option | Now | In 3 releases | Platforms | Testability | Risk |
|---|---|---|---|---|---|
| A. SwiftData with CloudKit (private database) + `localizedStandardContains` search | Least code. Sync is a configuration, not code you write. A few thousand short notes make a scan-based predicate fast enough. | First-party and where Apple is investing. Model changes go through `VersionedSchema` migration plans. | macOS 14+, so covers macOS 26/27 and leaves room for iOS later. | In-memory `ModelConfiguration` makes logic tests easy. Sync behaviour itself is only verifiable on real devices. | Medium. You do not control conflict handling (last-writer-wins per field). Search is an unindexed scan, so it stops scaling if notes get long or reach tens of thousands. Sync failures are opaque and hard to debug. |
| B. Core Data with `NSPersistentCloudKitContainer` + `NSPredicate` search | Same sync as A, with more boilerplate. Mature and well understood. | Stable, but Apple's new investment goes to SwiftData. Core Data is not deprecated. | macOS 10.15+ | Fine with in-memory stores. | Low to medium. Same CloudKit schema limits and the same opaque sync as A. Mainly buys older-OS reach you do not need. |
| C. SQLite (FTS5) as local store + CloudKit via `CKSyncEngine` | Most work: schema, migrations, FTS index maintenance and the record-to-row mapping are all yours. | Full control. SQLite is not going away. FTS5 gives ranked, prefix, and tokenised search. | `CKSyncEngine` is macOS 14+. SQLite itself is everywhere. | Best: a plain database and explicit sync state are testable without iCloud. Custom conflict resolution is unit-testable. | Medium to high for a solo developer. You own the sync correctness (tombstones, ordering, partial failures). Needs a SQLite wrapper; GRDB is third-party, raw SQLite3 is verbose. |
| D. Plain files (one JSON/Markdown file per note) in the iCloud Drive container + Spotlight/own index | Simple on disk. Notes stay user-visible and portable. | Stable. | macOS, iOS, others via files. | Easy. | High for this brief. iCloud Drive file sync is slow and conflict-prone for thousands of small files, and tags/modified-date queries and full-text search must be built separately. |

Recommendation: A (SwiftData + CloudKit private database, search via `localizedStandardContains` on title/body, with the minimum set to macOS 26), because it is the least code that meets all three requirements for a one-person shop at this data size, and nothing in the brief needs ranked search or custom conflict logic. Keep the search behind a small protocol (`NoteSearching`) so that, if notes grow long or you need ranked results, you can swap in an FTS5 index later without touching the UI. Do not add that protocol or any other abstraction until there are two implementations.

Known limits of A that you should accept before saying yes:
- Search is substring/word matching with no relevance ranking and no stemming. If that is not enough, pick C now, not later; migrating stores is the expensive part.
- Sync conflicts are resolved by the framework, not by you. Two Macs editing the same note offline can overwrite one another's changes to a field.
- I have not verified in this session how SwiftData's CloudKit sync behaves on the current macOS 27 betas/releases; the skill's reference only documents that SwiftData sync goes through CloudKit. Treat sync reliability as something to prove on two real Macs before you commit further.

Conflicts with earlier decisions: none (no context file, no earlier decisions in this conversation).

Waiting for your yes (or corrections to answers 1 to 5). On yes I will record it under Decisions in `.skill-context/apple.md`: store = SwiftData with CloudKit, search = `localizedStandardContains` behind `NoteSearching`, minimum macOS as you confirm. I have not written the file yet.
