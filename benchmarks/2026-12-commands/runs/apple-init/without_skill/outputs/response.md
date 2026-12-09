I read all of Tally and wrote what I found to `work/Tally/CLAUDE.md`, so later sessions can load it. That is the only file I added. I built it and ran the tests with Swift 6.4.2 using a scratch build folder, then deleted that folder. The build is clean and the 1 XCTest test passes.

**What the code tells me:**
- A SwiftPM executable using Swift 6 mode, macOS 14+, with no dependencies. A `MenuBarExtra` shows a count and has an "Add one" button. `CounterStore` is an `@Observable` class that only keeps the count in memory.
- The repo is on `master` and has no commits or `.gitignore`.

**Gaps you should know about now:**
- **Dock icon:** There is no app bundle, Info.plist or `LSUIElement`. When run, it shows a Dock icon as well as the menu bar item.
- **Entitlements unused:** Nothing references `Tally.entitlements`, because SwiftPM doesn't sign with it. It turns off the sandbox, so the app can't go on the App Store as it stands.
- **Count resets:** The count goes back to 0 every launch.
- **No Quit item:** Once the Dock icon is hidden, there will be no way to quit the app.
- **XCTest:** The test uses XCTest, but your standing rule is Swift Testing only.

**Questions I can't answer from the code** (most important first):

1. **Distribution:** Will you ship it as a Developer ID notarized DMG, through the Mac App Store, or keep it for personal use? This decides the sandbox setting, signing and packaging.
2. **Packaging:** Should it stay pure SwiftPM with a script that builds the `.app` (Info.plist with `LSUIElement`, codesigned with the entitlements)? Or should it move to an Xcode project?
3. **Persistence:** Should the count survive relaunch? If so, is UserDefaults enough, or are several counters or a history coming?
4. **Scope:** Should there be one counter or several named ones? Do you want reset, decrement, the count shown in the menu bar itself, a keyboard shortcut, or launch at login?
5. **Tests and minimum macOS:** Should I migrate the test to Swift Testing? Is macOS 14 the real minimum, or can it go to 15 like your other apps?

I'm stopping here until you answer. Your answers will replace the "Open questions" section in `CLAUDE.md`.
