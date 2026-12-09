# Reel: localisation notes

Read this before doing any localisation work on `work/Reel`.
Last surveyed: 2026-12-08. Status: **waiting on the owner's answers (see Open questions).**

## How the project is set up

| Item | What's there |
|---|---|
| Source language | `en` (`developmentRegion = en`; `sourceLanguage: "en"` in both catalogs) |
| Project regions | `en`, `Base`, `de`, `ta` (`knownRegions` in `Reel.xcodeproj/project.pbxproj`) |
| String format | String Catalogs only: `Reel/Localizable.xcstrings`, `Reel/InfoPlist.xcstrings`. No `.strings`, `.stringsdict` or `.lproj` folders. |
| UI | SwiftUI (`Reel/Views/HomeView.swift`). The string literals passed to `Text`, `Button`, `.navigationTitle` and `.searchable(prompt:)` are `LocalizedStringKey`s, so Xcode extracts them. |
| Networking | `Reel/Data/MovieAPI.swift` calls `https://api.example.com/3/movie/now_playing?language=en-US`. |
| Build settings | Not in the checked-in `project.pbxproj`, which is a stub with only the project object. Platform, deployment target, `SWIFT_EMIT_LOC_STRINGS` and `LOCALIZATION_PREFERS_STRING_CATALOGS` are all unknown. |

## Coverage in Localizable.xcstrings (6 keys)

| Key | de | ta | Used in code we have? |
|---|---|---|---|
| `Trailers` | Trailer | முன்னோட்டங்கள் | yes (`.navigationTitle`) |
| `Search movies` | Filme suchen | திரைப்படங்களைத் தேடு | yes (`.searchable` prompt) |
| `Cast` | Besetzung | missing | **no** |
| `Watchlist` | Merkliste | missing | **no** |
| `Add to Watchlist` | missing | missing | yes (`Button`) |
| `%lld minutes` | missing | missing | yes (`Text("\(runtime) minutes")`) |

German has 4 of 6 and Tamil has 2 of 6. Every existing entry is marked `translated`, and none is `needs_review`.

InfoPlist.xcstrings has one key, `CFBundleDisplayName`, set to "Reel" for both `de` and `ta` (Latin script in Tamil too).

## Defects to fix during localisation (not fixed yet)

1. **"Now showing" is never localised.** `HomeView` declares `private let heading = "Now showing"`, which makes it a `String`, so `Text(heading)` uses the verbatim `StringProtocol` initialiser. The string is not extracted into the catalog and always shows in English. Fix: make it `LocalizedStringResource` / `LocalizedStringKey`, or use `String(localized:)`.
2. **`%lld minutes` has no plural variants.** It needs plural variations in `en`, `de` (Minute/Minuten) and `ta`, or "1 minutes" will ship. A `Duration`/`DateComponentsFormatter`-style formatted runtime would also avoid the problem.
3. **The API language is hard-coded to `en-US`.** Movie titles and overviews from the API stay in English whatever the app locale. Whether that should change is an open question (Q4).
4. **`Cast` and `Watchlist` are not referenced in the two Swift files we have.** Either more source exists or these are stale keys that Xcode will mark stale. Don't translate them further until that's confirmed (Q5).
5. **`Base` is listed in `knownRegions` but has no Base.lproj content.** This is harmless and needs no action.

## Decisions

None yet. Record each one here when the owner answers.

## Open questions (asked 2026-12-08)

1. Target locales and platform: is it `de` and `ta` only, or are other languages or regional variants planned (e.g. `de-AT`/`de-CH`, `ta-IN` vs `ta-LK`)? Is the app iOS, macOS or both?
2. Register: should German use du or Sie? Should Tamil use the plain imperative (தேடு, as now) or the respectful form (தேடுங்கள்)?
3. App name in Tamil: keep "Reel" in Latin script (as now), or transliterate it (e.g. ரீல்)?
4. Movie data language: should the API `language` parameter follow the user's locale (e.g. `de-DE`, `ta-IN`), and does the backend support it? Or is catalogue content English-only by design?
5. Source and review: is there more source code than `HomeView.swift` and `MovieAPI.swift` (where are `Cast` and `Watchlist` used)? Who wrote and checked the existing `de`/`ta` translations, and is there a glossary or reviewer for each language?
