# ship

Get a build out: signing, notarization, and the distribution checklist.
Read `references/10-distribution-release.md` (and
`references/indie-macos/distribution.md` for an indie macOS app). For the
whole release flow (notes, tag, CI, publish), use the `release` skill.

## Checklist

1. **Version and build number** bumped and consistent across targets.
2. **Signing:** right team, certificate (Developer ID Application for DMG,
   Apple Distribution for the App Store), provisioning profiles,
   `codesign --verify --deep --strict` passes.
3. **Entitlements and privacy:** only what the app uses; every privacy
   usage string present; sandbox on for the App Store build.
4. **Notarization (DMG):** `xcrun notarytool submit --wait`, then
   `xcrun stapler staple`, then `spctl -a -vv` on the stapled app.
5. **App Store:** archive, validate, upload; App Store Connect metadata,
   screenshots and privacy answers current.
6. **Smoke test** the exact artifact on a clean machine or user account:
   launch, first-run flow, the main feature, update from the previous version.

## Output

Each step: done, failed (with the error), or not applicable. Stop at the
first failure; never upload an artifact that failed a step.
