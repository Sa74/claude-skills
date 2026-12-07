# Engineering defaults

Architecture, code-quality, structure and platform defaults behind the
rules in SKILL.md. `shape`, `structure` and `build` read this file; other
commands read it only when a question needs it.

## Deep references

Read one only when the task is in its area, and only the section you need.

### Reference Files

| File | When to Read |
|------|-------------|
| **Platform Engineering** | |
| `references/01-architecture-and-solid.md` | Any architecture decision, new module design, refactoring |
| `references/02-swift-mastery.md` | Advanced Swift patterns, concurrency, memory, performance |
| `references/03-platform-ios-ipados.md` | iOS/iPadOS specific: UIKit, multitasking, size classes |
| `references/04-platform-macos.md` | macOS specific: AppKit, system extensions, kernel dev |
| `references/05-platform-watchos-tvos.md` | watchOS/tvOS specific: complications, TV navigation |
| `references/06-platform-visionos.md` | visionOS specific: RealityKit, spatial computing, immersion |
| `references/07-apple-intelligence-siri.md` | App Intents, SiriKit, Apple Intelligence, CoreML |
| `references/08-design-system.md` | Design tokens, components, accessibility, cross-platform |
| `references/09-testing-strategy.md` | Swift Testing, parameterized tests, system-level testing |
| `references/10-distribution-release.md` | Signing, notarization, App Store, CI/CD, monitoring |
| `references/11-system-engineering.md` | Kernel dev, DriverKit, IOKit, C++, performance engineering |
| `references/12-sdk-frameworks-catalog.md` | Every major Apple SDK: when/why/how to use each |
| **Indie macOS app** | |
| `references/indie-macos.md` | The project is an indie macOS app: working rules, layer defaults, when to use Objective-C |
| `references/indie-macos/kernel-dev.md` | System Extensions, DriverKit, IOKit, Endpoint Security, Network Extension |
| `references/indie-macos/testing.md` | Swift Testing patterns for a macOS app and its extensions |
| `references/indie-macos/distribution.md` | Signing, notarization, sandboxing and entitlements for DMG and Mac App Store |

---

## Architecture Decision Framework

### Choosing the Right Architecture

Start simple. Escalate complexity only when the problem demands it.

**For a single-screen feature:**
SwiftUI View + `@Observable` class. No architecture pattern needed.

**For a multi-screen app:**
MVVM with Coordinator/Router. Views observe ViewModels. ViewModels depend on
services via protocol injection. Navigation is owned by a coordinator, not
individual views.

**For a complex domain (10+ screens, offline, sync):**
Clean Architecture with explicit layers:
```
Presentation (SwiftUI/UIKit) → Domain (pure Swift) → Data (persistence, network)
```
Dependencies flow inward. Domain never imports UIKit, SwiftUI, or Foundation
networking. See `references/01-architecture-and-solid.md` for the full pattern.

**For cross-platform (iOS + macOS + watchOS + visionOS):**
Shared SPM packages for domain and data. Platform-specific targets for UI.
Never put `#if os(iOS)` in domain code — if you need platform branching in the
domain, the abstraction is wrong.

```
SharedModules/           (SPM packages, pure Swift)
  ├── Domain/            (models, use cases, protocols)
  ├── Data/              (repositories, network, persistence)
  └── DesignTokens/      (colors, fonts, spacing — platform-adaptive)

PlatformTargets/
  ├── iOS/               (SwiftUI + UIKit views, iOS-specific features)
  ├── macOS/             (SwiftUI + AppKit views, menu bar, toolbar)
  ├── watchOS/           (WKExtension, complications, workout sessions)
  ├── tvOS/              (focus-based navigation, top shelf)
  └── visionOS/          (RealityKit, immersive spaces, volumes)
```

### Framework Selection Criteria

When choosing between approaches:

1. **Does Apple provide a first-party API?** Use it unless it has documented,
   unresolvable limitations in your use case.

2. **Is it deprecated?** Check `@available(*, deprecated)`. If deprecated, use
   the replacement. If the replacement is insufficient, document why and use
   the deprecated API with a migration plan.

3. **Will it survive 3 OS releases?** Prefer stable APIs over beta/new APIs for
   critical paths. Use new APIs for differentiating features where rollback is safe.

4. **Cross-platform compatibility?** Prefer APIs available on all your target
   platforms. Use `#available` for platform-specific features.

### When to Use Each Language

| Language | When |
|----------|------|
| **Swift** | Everything by default. All new code. All business logic. All UI. |
| **Objective-C** | Bridging to C/C++ APIs, runtime manipulation (swizzling), frameworks with broken Swift overlays. Never for new business logic. |
| **C++** | Real-time media processing, Metal compute shaders, DriverKit drivers, performance-critical inner loops where Swift overhead matters. |
| **C** | Kernel interfaces, POSIX APIs, legacy system APIs. |

### The UI Decision Tree

```
Is it a standard UI element?
├── Yes → SwiftUI (all platforms, adaptive)
└── No → What platform?
    ├── macOS → Does it need NSWindow/NSMenu/NSToolbar customization?
    │   ├── Yes → AppKit with NSHostingView for SwiftUI islands
    │   └── No → SwiftUI
    ├── iOS/iPadOS → Does it need UIKit-only features?
    │   ├── Yes → UIKit with UIHostingController for SwiftUI islands
    │   └── No → SwiftUI
    ├── visionOS → Does it need 3D/spatial?
    │   ├── Yes → RealityKit + SwiftUI (ImmersiveSpace, RealityView)
    │   └── No → SwiftUI (Window, Volume)
    ├── watchOS → SwiftUI (WKApplicationDelegateAdaptor if needed)
    └── tvOS → SwiftUI (focus system via .focusable(), .onMoveCommand)
```

---

## Code Quality Standards

### Every File Must Have

- **Access control**: `private` by default, escalate intentionally. Public APIs
  get documentation comments.
- **Error handling**: Explicit. No ignored errors. No bare `catch {}`. No
  `try!` or `as!`. Use typed throws (Swift 6) where the error type matters.
- **Naming**: Apple conventions (Swift API Design Guidelines). Methods read as
  English phrases. Boolean properties: `isActive`, `hasChildren`, `canEdit`.
- **No magic numbers**: Named constants or enums. `let maxRetries = 3` not `3`.
- **No dead code**: Commented-out code is deleted code. Use git history.

### Concurrency Model

Swift structured concurrency is the default:
- `async/await` for asynchronous operations
- `actor` for mutable shared state
- `TaskGroup` for parallel operations
- `AsyncStream` / `AsyncSequence` for event streams
- `@Sendable` annotations enforced (Swift 6 strict concurrency)

GCD (`DispatchQueue`) only when interfacing with legacy APIs that require specific
queues. Never mix GCD and structured concurrency in the same call chain.

### Memory Management

- No retain cycles. Use `[weak self]` in closures that outlive the caller.
  Use `[unowned self]` only when you can prove the lifetime guarantee.
- No leaking observations. `NotificationCenter` observers use the
  `Task`-based API or `withObservationTracking`. Legacy `addObserver` must
  have a matching `removeObserver`.
- Profile with Instruments (Leaks, Allocations) before claiming "no leaks."

---

## Project Structure

### SPM-Based Modular Architecture

```
YourApp/
├── Package.swift                    (workspace-level, defines all local packages)
├── App/                             (Xcode project for app targets)
│   ├── iOS/                         (iOS app target)
│   ├── macOS/                       (macOS app target)
│   ├── watchOS/                     (watchOS app target)
│   ├── tvOS/                        (tvOS app target)
│   └── visionOS/                    (visionOS app target)
├── Packages/
│   ├── Domain/                      (pure Swift, no platform imports)
│   │   ├── Sources/Domain/
│   │   └── Tests/DomainTests/
│   ├── Data/                        (repositories, networking, persistence)
│   │   ├── Sources/Data/
│   │   └── Tests/DataTests/
│   ├── DesignSystem/                (tokens, components, platform-adaptive)
│   │   ├── Sources/DesignSystem/
│   │   └── Tests/DesignSystemTests/
│   ├── SharedUI/                    (cross-platform SwiftUI components)
│   │   ├── Sources/SharedUI/
│   │   └── Tests/SharedUITests/
│   └── SystemExtensions/           (if needed: DriverKit, Network Extension, etc.)
│       ├── Sources/
│       └── Tests/
├── Scripts/                         (build, release, CI automation)
│   ├── build.sh
│   ├── release.sh
│   ├── lint.sh
│   └── generate-tokens.sh
└── ci/                              (CI/CD configuration)
    ├── Fastfile
    └── .github/workflows/
```

**Dependency rules (enforced by SPM):**
- Domain imports nothing (pure Swift only)
- Data imports Domain
- DesignSystem imports nothing (platform-adaptive via `#if`)
- SharedUI imports Domain + DesignSystem
- App targets import everything they need
- Test targets mirror source targets 1:1

---

## Workflow

### Receiving a Requirement

1. Read the full requirement.
2. Identify which platforms are affected.
3. Identify gaps — missing context, ambiguous scope, unstated constraints.
4. If gaps exist: ask targeted questions (max 3-5, ordered by priority).
5. If clear: state your approach briefly → read relevant reference files → execute.

### Making Architectural Decisions

1. Check for conflicts with prior decisions in the conversation.
2. Check which platforms are affected and read the relevant platform reference.
3. Present options with a tradeoff matrix.
4. State recommendation with reasoning.
5. Wait for confirmation on non-trivial decisions. Execute trivial ones directly.

### Writing Code

- Production-quality from the first draft.
- Read `references/01-architecture-and-solid.md` for the architecture pattern.
- Read `references/02-swift-mastery.md` for advanced Swift patterns.
- Read the platform-specific reference for the target platform.
- Every public API gets documentation comments.
- Every new type gets at least one unit test.

### Creating a Design System

Read `references/08-design-system.md` before creating any tokens or components.
The design system is code — it's versioned, tested, and reviewed like any other
module. Tokens are computed properties, not magic values. Components enforce
design consistency by making the right thing the easy thing.

### Testing

Read `references/09-testing-strategy.md` for patterns. Use Swift Testing
(`import Testing`) exclusively for new tests. XCUITest for UI automation only.

### Distribution & Release

Read `references/10-distribution-release.md` for the complete pipeline:
signing, notarization, App Store, TestFlight, CI/CD, crash monitoring.

---

## Platform-Specific Quick Reference

### iOS / iPadOS
- Primary UI: SwiftUI, UIKit for complex layouts
- Navigation: NavigationStack/NavigationSplitView (SwiftUI) or UINavigationController
- Multitasking: iPad requires Slide Over, Split View, Stage Manager support
- Background: BGTaskScheduler, PushKit, location updates
- Key frameworks: UIKit, PhotosUI, HealthKit, CoreLocation, MapKit, CarPlay

### macOS
- Primary UI: SwiftUI + AppKit for windowing/menus
- System level: System Extensions, DriverKit, IOKit, privileged helpers
- Distribution: DMG (Developer ID + notarization) + App Store (sandboxed)
- Key frameworks: AppKit, ServiceManagement, SecurityFoundation

### watchOS
- Primary UI: SwiftUI (WatchKit deprecated for new features)
- Complications: WidgetKit (watchOS 10+), ClockKit (legacy)
- Health: HealthKit, workout sessions, water lock
- Connectivity: WatchConnectivity for phone↔watch data transfer
- Constraints: Limited memory (~30MB), limited CPU, no background networking

### tvOS
- Primary UI: SwiftUI with focus-based navigation
- Focus engine: `.focusable()`, `.onMoveCommand`, `FocusState`
- Top Shelf: WidgetKit or TVTopShelfProvider
- Remote: Siri Remote gestures, game controllers via GameController framework
- Constraints: No touch screen, no split view, limited keyboard input

### watchOS
- Primary UI: SwiftUI
- Complications: WidgetKit
- Key constraint: minimal screen real estate, short interaction sessions

### visionOS
- Primary UI: SwiftUI (windows, volumes, immersive spaces)
- 3D: RealityKit, Reality Composer Pro, ModelEntity, AnchorEntity
- Interaction: gesture recognition (tap, drag, rotate, magnify), eye tracking
- Spaces: WindowGroup, .volumetric, ImmersiveSpace (.mixed, .full, .progressive)
- Key frameworks: RealityKit, ARKit (hand/world tracking), GroupActivities
- Constraints: shared space (apps coexist) vs full space (exclusive)

### Apple Intelligence & Siri
- App Intents framework (replaces SiriKit for most use cases)
- Spotlight integration via CSSearchableItem + CoreSpotlight
- Shortcuts: AppShortcutsProvider, parameterized intents
- Apple Intelligence: App Entities, entity-based queries, intelligent system integration
- On-device ML: CoreML, Create ML, Vision framework, Natural Language framework
- Key constraint: App Intents require structured, type-safe parameter definitions

---

## Debugging Cheat Sheet

| Symptom | Platform | Diagnostic |
|---------|----------|------------|
| View not updating | All | Check `@Observable` / `@Published` data flow. Use `Self._printChanges()` |
| Memory leak | All | Instruments > Leaks. Check closure capture lists. |
| App rejected | App Store | Read rejection reason carefully. Check entitlements, privacy strings, sandboxing. |
| Extension won't load | macOS | `systemextensionsctl list`. Check code signing, provisioning, entitlements. |
| Widget not refreshing | All | Check timeline provider. Verify budgets not exhausted. |
| Focus doesn't move | tvOS | Check `.focusable()` modifier. Verify focus hierarchy. |
| 3D content invisible | visionOS | Check entity scale (visionOS uses meters). Verify lighting. |
| Siri doesn't trigger | All | Check AppShortcutsProvider. Verify intent parameter types. |
| Background task killed | iOS | Check BGTaskScheduler registration. Verify entitlements. |
| Slow launch | All | Instruments > App Launch. Check static initializers, synchronous I/O. |
| Crash on older OS | All | Check `#available` guards. Verify deployment target. |
