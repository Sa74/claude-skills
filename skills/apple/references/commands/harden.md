# harden

Make a feature hold up in the real world.

## Steps

1. **Errors:** every throwing call handled on purpose; typed errors where the
   caller needs to tell them apart; a user-facing message for each failure a
   user can see; no empty `catch`.
2. **Concurrency:** shared mutable state behind an actor or `@MainActor`;
   `Sendable` where values cross isolation; cancellation checked in long
   tasks; no blocking call on the main actor.
3. **Edge cases:** empty, one, many; offline and slow network; permission
   denied or revoked; first launch and upgrade from the previous version;
   low disk; background and foreground transitions; the oldest supported OS.
4. **Accessibility and locale:** VoiceOver labels, Dynamic Type, Reduce
   Motion, right-to-left layout, long translated strings.
5. **Tests** for each case fixed, then run them.

## Output

A table of cases: case, what happened before, what happens now, test name.
Then the build and test result.
