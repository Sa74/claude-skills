**Not shippable yet. The ship stopped at step 1: the app and the widget have different version numbers.** I also read the rest of `work/` and found two more problems that would fail later steps. Nothing was signed, notarized or uploaded, and I changed no files.

## Checklist

| # | Step | Result |
|---|---|---|
| 1 | Version and build number | **Failed.** `Tally/Info.plist` is 1.4.0 (41), but `TallyWidget/Info.plist` is 1.3.0 (40). An embedded extension must match its host app's version and build. If it doesn't, the build fails validation and the widget can be rejected or show up stale. |
| 2 | Signing (Developer ID Application, `codesign --verify --deep --strict`) | Not run (stopped at 1). The archive isn't in `work/` (`RELEASE.md` says CI builds it), and there's no signing identity here. |
| 3 | Entitlements and privacy | Not run. Will fail on the two problems below. |
| 4 | Notarization (`notarytool submit --wait`, `stapler staple`, `spctl -a -vv`) | Not run. Will fail because of `get-task-allow` (below). |
| 5 | App Store | Not applicable. This is a DMG/Developer ID build. |
| 6 | Smoke test on a clean machine | Not run. |

## Blockers to fix before the next attempt

1. **Version mismatch (step 1).** In `work/TallyWidget/Info.plist`, set `CFBundleShortVersionString` to `1.4.0` and `CFBundleVersion` to `41`. Better: point both targets at `$(MARKETING_VERSION)` / `$(CURRENT_PROJECT_VERSION)` so this can't drift again.
2. **`com.apple.security.get-task-allow` is `true` in `work/Tally/Tally.entitlements` (step 4).** The notary service rejects any Developer ID binary with this entitlement, because it lets a debugger attach to the shipped app. Delete the key from the file. Xcode adds it to Debug builds automatically, so you don't need it in the file at all.
3. **`NSMicrophoneUsageDescription` is missing from `work/Tally/Info.plist` (step 3).** `Recorder.start()` calls `AVCaptureDevice.requestAccess(for: .audio)`. Without the usage string, macOS kills the app the first time the user records a voice note. The `com.apple.security.device.audio-input` entitlement is correct for a hardened-runtime build. It doesn't replace the usage string. Add something like: "Tally uses the microphone to record voice notes for your entries."

## Couldn't check from these files

- Whether `ENABLE_HARDENED_RUNTIME = YES` is set for Release. Notarization requires it, and it lives in the project, which isn't in `work/`.
- The widget's entitlements. A macOS app extension must have App Sandbox on even when the host app is unsandboxed, and `work/` has no widget `.entitlements` file.

## Next

Fix the three blockers, let CI rebuild the archive, then run `/apple ship` again. The re-run starts with `codesign --verify --deep --strict` on the exported `.app`, then `notarytool submit --wait`, `stapler staple` and `spctl -a -vv`. Package the DMG only after that.
