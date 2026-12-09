**Where it stands: not shippable yet.** I fixed three blockers in the source. Two more can't be checked from this folder, and nothing has been built, signed or notarized. The archive isn't here, I have no signing identity or notary credentials, and I had no network.

## Fixed in `work/`

1. **`com.apple.security.get-task-allow` removed** from `Tally/Tally.entitlements`. Notarization rejects any binary that has this entitlement set to true. It was hard-coded in the file, so Release builds would carry it too. Now the only entitlement left is `com.apple.security.device.audio-input`, which is the right one for microphone access under the hardened runtime.
2. **`NSMicrophoneUsageDescription` added** to `Tally/Info.plist`. `Recorder.start()` calls `AVCaptureDevice.requestAccess(for: .audio)`. Without this key, macOS kills the app at that call instead of showing the permission prompt. I wrote placeholder wording: "Tally uses the microphone to record voice notes for your entries." Replace it if you want different copy.
3. **Widget version aligned** to match the app. `TallyWidget/Info.plist` was 1.3.0 (40) and the app is 1.4.0 (41). It is now 1.4.0 (41). An extension's versions should match its host app, and a stale widget build number makes it hard to tell which build is installed.

All three plists pass `plutil -lint`. The original files are copied unchanged to `outputs/original-work-snapshot/`.

## Not fixed: need your input or the Xcode project

1. **The widget extension has no entitlements file.** On macOS, WidgetKit extensions must be sandboxed (`com.apple.security.app-sandbox`), or the system won't load them. The widget would then silently never appear. The fix is a `TallyWidget.entitlements` file with app-sandbox set to true, plus `CODE_SIGN_ENTITLEMENTS` set on the widget target. That's a change to the project file, which isn't in this folder.
2. **The widget `Info.plist` has no `NSExtension` / `NSExtensionPointIdentifier` (`com.apple.widgetkit-extension`) entry.** The app `Info.plist` also has no `CFBundleExecutable` or `CFBundlePackageType`. If the targets use `GENERATE_INFOPLIST_FILE = YES`, Xcode fills these in and this is fine. If not, the widget won't register. I can't tell which without the project.
3. **The bundle ID is `com.example.tally`.** Notarization accepts it, but it looks like a placeholder. Change it before the first public release. Changing it afterwards resets the user's microphone permission and preferences. Is this the real ID?
4. **Hardened runtime:** this must be on (`ENABLE_HARDENED_RUNTIME = YES`) for both the app and the widget, or notarization fails. It's set in the project, which I can't see. The script below checks the exported build and stops if it's off.

## Not a notarization issue, but check it

- `Recorder.start()` is documented as "Asks for the microphone, then starts recording". It only asks. It returns the permission result and never records anything. Either the doc comment is wrong or the recording code is missing.

## Shipping pipeline (written, not run)

- `outputs/ship_dmg.sh` does the full release from the CI archive:
  1. Exports a Developer ID build.
  2. Checks before packaging: signature, hardened runtime on the app and widget, no `get-task-allow`, the microphone usage key present, widget version matching the app, widget sandboxed.
  3. Builds the DMG with an Applications link.
  4. Signs the DMG with a timestamp.
  5. Notarizes with `notarytool --wait` and saves the notary log.
  6. Staples the ticket, then runs Gatekeeper (`spctl`) on both the DMG and the app inside it.

  It stops at the first failure. It passes `zsh -n` (syntax only).
- `outputs/ExportOptions.plist` uses `method = developer-id`. Fill in `teamID`.

To run it:

```
ARCHIVE=/path/to/Tally.xcarchive \
SIGN_IDENTITY="Developer ID Application: <Name> (<TEAMID>)" \
NOTARY_PROFILE=<profile> \
outputs/ship_dmg.sh
```

Create the profile once with `xcrun notarytool store-credentials`.

## Questions before this can ship

1. Is `com.example.tally` the real bundle ID? If not, what is it?
2. Can you share the `.xcodeproj` (or confirm its settings)? I need to add the widget sandbox entitlement and confirm hardened runtime and generated `Info.plist` keys.
3. Is the microphone prompt wording above OK?
4. Is `Recorder.start()` meant to record, or is the doc comment just out of date?
