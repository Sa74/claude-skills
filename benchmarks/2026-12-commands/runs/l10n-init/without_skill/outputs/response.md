I've worked out how Reel is set up and written it down, but I have five questions before anything gets translated. I haven't changed the project.

**How it's set up**
- **Languages:** English is the source. The project lists German and Tamil, plus a "Base" entry that has no files behind it and does no harm.
- **Where the text lives:** in String Catalogs only, one for the app (`Localizable.xcstrings`) and one for the app name (`InfoPlist.xcstrings`).
- **Code I could see:** a single SwiftUI screen (`HomeView.swift`) and the movie API client (`MovieAPI.swift`).
- **Missing:** the project file contains almost nothing, so I can't tell the platform or the localisation build settings.

**How much is translated (6 strings)**
- **German:** 4 of 6. Missing: "Add to Watchlist" and "%lld minutes".
- **Tamil:** 2 of 6. Has "Trailers" and "Search movies"; missing "Cast", "Watchlist", "Add to Watchlist" and "%lld minutes".
- **App name:** "Reel" in both languages, kept in Latin letters in Tamil too.

**Problems to fix when we localise**
1. **"Now showing" will always appear in English.** The code stores it as a plain `String`, so the translation system never picks it up and it isn't in the catalog.
2. **"%lld minutes" has no singular/plural forms.** As it stands, a 1-minute runtime would show "1 minutes", and German and Tamil have the same problem.
3. **The movie API always asks for `language=en-US`.** Movie titles and descriptions will stay in English whatever language the app is in.
4. **"Cast" and "Watchlist" aren't used in the code I have.** Either there's more code somewhere, or these strings are left over and no longer needed.

**Questions for you (most important first)**
1. **Languages and platform:** is it German and Tamil only, or are more languages or regional versions planned (Austria/Switzerland for German, India/Sri Lanka for Tamil)? Is the app for iOS, macOS, or both?
2. **Tone:** should German use "du" or "Sie"? Should Tamil use the plain imperative (தேடு, as the current string does) or the respectful form (தேடுங்கள்)?
3. **App name in Tamil:** keep "Reel" in Latin letters, or write it in Tamil script (ரீல்)?
4. **Movie data:** should the API's language follow the user's language, and does your backend support German and Tamil? Or is the movie catalogue meant to stay English-only?
5. **More code and reviewers:** is there more code than these two files? Who checked the existing German and Tamil translations, and is there a glossary or a reviewer for each language?

The notes are in `outputs/LOCALIZATION.md`, with a "Decisions" section for your answers. I put them there because I was told to keep output out of the project. If you want later sessions to find them on their own, it should move into the repo, e.g. `work/Reel/LOCALIZATION.md`. Tell me and I'll move it.
