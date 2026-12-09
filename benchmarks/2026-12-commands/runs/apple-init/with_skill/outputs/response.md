I've checked `work/Tally`. Before I write `work/Tally/.skill-context/apple.md` I need answers to five questions. Each one has a proposed answer, so you can reply "yes" to accept them all or correct only the ones that are wrong.

## What I found in the project

| Item | Found |
|---|---|
| Project | SwiftPM only (`Package.swift`, tools 6.0). No `.xcodeproj` and no CI config. |
| Targets | `Tally` (executable: a SwiftUI `MenuBarExtra` app) and `TallyTests` |
| Platforms | `.macOS(.v14)` only |
| Swift | tools 6.0, so language mode 6 by default (no `swiftLanguageModes` override) |
| Architecture | Plain SwiftUI with one `@Observable` store (`CounterStore`) held in `@State`. There's one module and no layers. |
| Tests | XCTest (`CounterStoreTests`, one test). No Swift Testing yet. |
| Entitlements | `Tally.entitlements` turns the sandbox off (`app-sandbox = false`). `Package.swift` doesn't reference this file, so right now it does nothing. |
| Signing | Nothing is set up: no team, no bundle ID, no `Info.plist`. A SwiftPM executable doesn't produce a signed `.app` bundle on its own. |
| System extensions | None |

There are two problems you should know about whichever way you answer:
- **The sandbox setting conflicts with the App Store.** The App Store requires the sandbox, and your entitlements file turns it off. If the App Store is the target, the sandbox has to go on. If DMG is the target, turning it off is fine, but nothing in Tally needs it off (it's a counter in the menu bar), so I'd still leave the sandbox on unless you have a reason.
- **You can't ship this build as it stands.** Signing, notarization, an `Info.plist` with `LSUIElement` (so there's no Dock icon), and a bundle ID all need an Xcode app target or a bundling script. That's a `structure`/`ship` decision for later. I won't make it here.

## Questions (proposed answers in bold)

1. **Platforms and minimum OS:** macOS only, minimum **macOS 14**, as `Package.swift` already says. Raising it to 15 would drop Sonoma users, so that's your decision.
2. **Architecture:** **plain SwiftUI + `@Observable`**, single module, matching what's there. MVVM or a layered domain/data split isn't justified for an app this size. I'd add modules only when there's a second feature or a persistence layer.
3. **Distribution:** **DMG (Developer ID, notarized)**. That fits the sandbox-off entitlement, but see the conflict above. If you want the App Store instead, the sandbox goes on and the entitlements change.
4. **Is this an indie macOS app** (you, or a small team, ship and maintain it)? **Yes.**
5. **Anything that must not change** (a minimum OS, a dependency, a module boundary)? **None** that I can see. Also, should the tests move to **Swift Testing** (the one XCTest test would be migrated)? I propose **yes**.

## What I'll do once you answer

1. Write `work/Tally/.skill-context/apple.md` with this content (shown here with the proposed answers):

```markdown
# Apple project: Tally
Updated: 2026-12-08

Platforms: macOS 14
Swift: 6.0 (tools), language mode 6
Architecture: plain SwiftUI + @Observable, modules: Tally (executable), TallyTests
Distribution: DMG (Developer ID)
Tests: Swift Testing (migrating from XCTest: CounterStoreTests)
Indie macOS app: yes
Constraints:
- none stated
Decisions:
- (none yet)
```

2. Point you to the next step: `shape` to decide how Tally becomes a signed `.app` (an Xcode app target or a bundling script for SwiftPM) and whether the sandbox stays off. After that, `test CounterStoreTests` for the Swift Testing migration.

I haven't written anything to the project yet. Reply "yes" or send corrections.
