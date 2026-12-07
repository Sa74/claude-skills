I added `en-GB` and `en-AU` to `outputs/Localizable.xcstrings`. The source stays `en` (US), so I didn't add an `en-US` entry. Keys, order and format are unchanged, and none of these strings has a specifier or product name.

10 of the 12 keys differ and now have GB and AU values. The other two are unchanged, so I left them empty and they fall back to the source text.

| Key (en_US) | en_GB | en_AU |
|---|---|---|
| Color | Colour | Colour |
| Organize your favorites | Organise your favourites | Organise your favourites |
| License | Licence | Licence |
| Move to Trash | Move to Bin | Move to Bin |
| Canceled | Cancelled | Cancelled |
| Customize the center panel | Customise the centre panel | Customise the centre panel |
| Analyze | Analyse | Analyse |
| Gray | Grey | Grey |
| Behavior | Behaviour | Behaviour |
| Catalog | Catalogue | Catalogue |

Unchanged in all three: "Check your mailbox" and "Program".

Questions for you:
1. "License" has no context. I treated it as a noun (a settings pane or label), so GB and AU get "Licence". If it is a verb, such as a button that licenses the app, both should stay "License".
2. "Program" could be a computer program or something like a TV programme. I assumed a computer program, which is spelled "program" in all three. If it is a schedule or show, GB and AU should be "Programme".
3. "Move to Trash" becomes "Move to Bin". That is Apple's wording in UK and Australian macOS, not a spelling change. Say so if you'd rather keep "Trash".
