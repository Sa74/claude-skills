I've scanned Reel, but I haven't written `.skill-context/l10n.md` yet. I need your answers to the five questions below first. Each one has a proposed answer, so you can just reply "all as proposed" or correct the ones that are wrong.

**What I found**

- **App:** a movie catalogue (now showing, trailers, watchlist, search). Its own words are *trailer, watchlist, cast, movie, runtime (minutes)*.
- **Project:** source language `en`. `knownRegions` = en, Base, de, ta.
- **String files:**
  - `Reel/Localizable.xcstrings` (String Catalog): 6 keys. `de` has 4, `ta` has 2. `Add to Watchlist` and `%lld minutes` have no translations at all. `ta` is missing `Cast`, `Watchlist`, `Add to Watchlist` and `%lld minutes`.
  - `Reel/InfoPlist.xcstrings` (String Catalog): 1 key, `CFBundleDisplayName`, kept as "Reel" in both `de` and `ta`.
- **Runs in:** can't run here. `project.pbxproj` has no targets or schemes, so I can't build it or check it on screen. I'll list the strings most at risk of not fitting.
- **Problems in the code to fix before translating** (I've left them alone; tell me if you want them fixed):
  1. `HomeView.swift`: `private let heading = "Now showing"` is a plain `String`, so `Text(heading)` shows it as-is and it never reaches the catalog. It stays English in every locale. The fix is to declare it as `LocalizedStringKey` or `LocalizedStringResource`.
  2. `%lld minutes` (`Text("\(runtime) minutes")`) has no plural variation. The catalog needs one/other variations for en, de and ta.
  3. `Cast` and `Watchlist` are in the catalog, but no code in this project uses them. They may be left over, or they may be used in views not included here.
  4. `MovieAPI.swift` asks for `language=en-US`, so movie titles and overviews from the API stay in English on German and Tamil screens. I'm only reporting this, not changing it.

**Questions**

1. **Target locales:** keep exactly the project's `de` and `ta` (de_DE and ta_IN rules)? *Proposed: yes, no new locales.*
2. **Fallbacks:** *Proposed:* `de → en`, `ta → en`. If you add regional variants later, `de_AT`/`de_CH → de` and `ta_LK → ta`.
3. **Never translated:** *Proposed:* `Reel` (the app name; InfoPlist already does this). Should "Watchlist" be treated as a feature name and kept in English, or translated? *Proposed: translate it, since de already uses "Merkliste".*
4. **Fixed translations already in the catalog:** should these be locked in the project glossary? *Proposed: yes.*
   | Term | Locale | Translation |
   |---|---|---|
   | Trailers | de | Trailer |
   | Trailers | ta | முன்னோட்டங்கள் |
   | Watchlist | de | Merkliste |
   | Cast | de | Besetzung |
   | Search movies | de | Filme suchen |

   The Tamil existing search prompt "திரைப்படங்களைத் தேடு" uses the bare imperative, not the formal form. I'll check it in `review` rather than lock it now.
5. **Reviewers:** who reads the German and the Tamil before release? *Proposed: "none" for both unless you name someone. If so, I'll mark every new string as needing review.*

Once you answer, I'll write `.skill-context/l10n.md` and show it to you. Next step after that: `/l10n translate Reel/Localizable.xcstrings ta`, then `de`, to fill the missing keys (`ta` is missing 4, and `Add to Watchlist` and `%lld minutes` have no translation in either locale).
