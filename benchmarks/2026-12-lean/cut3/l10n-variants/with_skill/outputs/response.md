Wrote `outputs/Localizable.xcstrings` with `en-GB` and `en-AU` added to every key. The source stays `en` (US), and I added no `en-US` entries. `audit.py` passes with no errors.

The two variants are identical, since none of the strings needed an Australian-only idiom. Every other key has the same value in GB and AU as in US.

| Key (en_US) | en_GB | en_AU |
|---|---|---|
| Color | Colour | Colour |
| Organize your favorites | Organise your favourites | Organise your favourites |
| License | Licence | Licence |
| Customize the center panel | Customise the centre panel | Customise the centre panel |
| Analyze | Analyse | Analyse |
| Gray | Grey | Grey |
| Behavior | Behaviour | Behaviour |
| Canceled | Cancelled | Cancelled |
| Catalog | Catalogue | Catalogue |

Same in all three, so the catalog repeats the source text for them: Move to Trash, Check your mailbox, Program.

Two things to check:
- "License" becomes "Licence" on the assumption it is a noun label, such as a settings pane. If it is a verb, revert it to "License".
- "Move to Trash" is unchanged. macOS en_GB says "Bin", but I haven't confirmed that against your app and didn't want to guess. Say if you want it changed.

The `.xcstrings` format needs a value for every key in each locale, so the unchanged keys are filled with the source text.
