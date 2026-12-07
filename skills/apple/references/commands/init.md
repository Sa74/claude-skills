# init

Ask once about the project and save the answers to `.skill-context/apple.md`
at the project root. Every other command reads it.

## Steps

1. **Detect first.** Read the Xcode project or `Package.swift`: targets,
   platforms and deployment targets, Swift language mode, test framework in
   use (`import Testing` or `XCTest`), signing settings, any `.entitlements`,
   any system extension targets, the CI config.
2. **Ask in one batch** for what detection could not settle, with a proposed
   answer for each:
   - platforms and minimum OS versions;
   - architecture (plain SwiftUI + `@Observable`, MVVM with a coordinator,
     or layered: presentation, domain, data);
   - distribution: App Store, DMG with Developer ID, TestFlight, enterprise;
   - **is this an indie macOS app?** (one person or a small team that ships
     and maintains it);
   - anything that must not change (a dependency, a minimum OS, a module
     boundary).
3. **Write the file** and show it.

## File format

```markdown
# Apple project: <name>
Updated: <date>

Platforms: <platform> <min OS>, ...
Swift: <version>, language mode <5|6>
Architecture: <pattern>, modules: <list>
Distribution: <App Store | DMG (Developer ID) | TestFlight | enterprise>
Tests: <Swift Testing | XCTest | both, migrating>
Indie macOS app: <yes | no>
Constraints:
- <what must not change, and why>
Decisions:
- <date>: <decision> (from `shape`)
```

End with the next step: `shape` for an open decision, otherwise `build`.
When `shape` settles a decision later, add it under Decisions.
