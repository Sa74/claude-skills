# structure

Propose the module layout for the project, or check an existing one.

## Steps

1. **Read what exists:** `Package.swift`, Xcode targets, imports between
   modules (`grep -rh '^import ' --include=*.swift`).
2. **Propose the layout** from "Project Structure" in references/engineering-defaults.md (and
   `references/indie-macos.md` for an indie macOS app): App targets, Domain,
   Data, DesignSystem, SharedUI, extension targets, and one test target per
   source module.
3. **State the dependency rules** as a list ("Domain imports nothing"), and
   list every current import that breaks one.
4. **Give the migration order** when modules already exist: smallest,
   least-depended-on first, each step leaving the app buildable.

## Output

The tree, the dependency rules, the violations (file:line), and the
migration steps. No code moves until the user agrees.
