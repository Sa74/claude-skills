#!/bin/zsh
# Export a Developer ID build of Tally from a CI archive, package it as a DMG,
# sign, notarize, staple and verify it. Stops at the first failure.
#
# Required environment:
#   ARCHIVE          path to Tally.xcarchive produced by CI
#   SIGN_IDENTITY    e.g. "Developer ID Application: Your Name (TEAMID)"
#   NOTARY_PROFILE   keychain profile created once with
#                    xcrun notarytool store-credentials <profile> --apple-id ... --team-id ...
# Optional:
#   OUT_DIR          defaults to ./build-release
set -euo pipefail

: "${ARCHIVE:?set ARCHIVE to the .xcarchive path}"
: "${SIGN_IDENTITY:?set SIGN_IDENTITY to the Developer ID Application identity}"
: "${NOTARY_PROFILE:?set NOTARY_PROFILE to a notarytool keychain profile}"
OUT_DIR="${OUT_DIR:-./build-release}"
SCRIPT_DIR="${0:A:h}"

rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR/export" "$OUT_DIR/dmgroot"

echo "==> Exporting Developer ID build"
xcodebuild -exportArchive \
  -archivePath "$ARCHIVE" \
  -exportOptionsPlist "$SCRIPT_DIR/ExportOptions.plist" \
  -exportPath "$OUT_DIR/export"

APP="$OUT_DIR/export/Tally.app"
[[ -d "$APP" ]] || { echo "Tally.app not found in export" >&2; exit 1; }

echo "==> Pre-flight checks on the exported app"
codesign --verify --deep --strict --verbose=2 "$APP"
# Hardened runtime must be on for every signed binary (flags=0x10000(runtime)).
codesign -dv "$APP" 2>&1 | grep -q 'runtime' || { echo "Hardened runtime is OFF on Tally.app" >&2; exit 1; }
# get-task-allow must not be present: notarization rejects it.
if codesign -d --entitlements - --xml "$APP" 2>/dev/null | grep -q 'get-task-allow'; then
  echo "Tally.app still carries com.apple.security.get-task-allow" >&2; exit 1
fi
plutil -extract NSMicrophoneUsageDescription raw "$APP/Contents/Info.plist" >/dev/null \
  || { echo "NSMicrophoneUsageDescription missing from Tally.app" >&2; exit 1; }

APP_VER=$(plutil -extract CFBundleShortVersionString raw "$APP/Contents/Info.plist")
APP_BUILD=$(plutil -extract CFBundleVersion raw "$APP/Contents/Info.plist")
for appex in "$APP"/Contents/PlugIns/*.appex(N); do
  codesign -dv "$appex" 2>&1 | grep -q 'runtime' || { echo "Hardened runtime is OFF on $appex" >&2; exit 1; }
  EXT_VER=$(plutil -extract CFBundleShortVersionString raw "$appex/Contents/Info.plist")
  EXT_BUILD=$(plutil -extract CFBundleVersion raw "$appex/Contents/Info.plist")
  if [[ "$EXT_VER" != "$APP_VER" || "$EXT_BUILD" != "$APP_BUILD" ]]; then
    echo "$appex is $EXT_VER ($EXT_BUILD), app is $APP_VER ($APP_BUILD)" >&2; exit 1
  fi
  # macOS WidgetKit extensions must be sandboxed or the system will not load them.
  codesign -d --entitlements - --xml "$appex" 2>/dev/null | grep -q 'com.apple.security.app-sandbox' \
    || { echo "$appex is not sandboxed; WidgetKit will not load it" >&2; exit 1; }
done

echo "==> Building DMG"
cp -R "$APP" "$OUT_DIR/dmgroot/"
ln -s /Applications "$OUT_DIR/dmgroot/Applications"
DMG="$OUT_DIR/Tally-$APP_VER.dmg"
hdiutil create -volname "Tally" -srcfolder "$OUT_DIR/dmgroot" -fs HFS+ -format UDZO -ov "$DMG"

echo "==> Signing DMG"
codesign --force --sign "$SIGN_IDENTITY" --timestamp "$DMG"

echo "==> Notarizing (waits for the result)"
SUBMIT_JSON="$OUT_DIR/notary-submit.json"
xcrun notarytool submit "$DMG" --keychain-profile "$NOTARY_PROFILE" --wait --output-format json | tee "$SUBMIT_JSON"
SUB_ID=$(plutil -extract id raw "$SUBMIT_JSON")
STATUS=$(plutil -extract status raw "$SUBMIT_JSON")
xcrun notarytool log "$SUB_ID" --keychain-profile "$NOTARY_PROFILE" "$OUT_DIR/notary-log.json"
[[ "$STATUS" == "Accepted" ]] || { echo "Notarization status: $STATUS (see $OUT_DIR/notary-log.json)" >&2; exit 1; }

echo "==> Stapling and verifying"
xcrun stapler staple "$DMG"
xcrun stapler validate "$DMG"
spctl --assess --type open --context context:primary-signature --verbose=2 "$DMG"

# Gatekeeper check on the app as the user will get it, from the mounted DMG.
MNT=$(mktemp -d)
hdiutil attach "$DMG" -nobrowse -readonly -mountpoint "$MNT" >/dev/null
trap 'hdiutil detach "$MNT" >/dev/null 2>&1 || true' EXIT
spctl --assess --type execute --verbose=2 "$MNT/Tally.app"

echo "==> Done: $DMG"
