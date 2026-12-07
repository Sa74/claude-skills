Wrote `outputs/Localizable.xcstrings`. en (US) stays the source; I added `en-GB` and `en-AU` entries for all 12 keys. Audit: 0 errors.

| Key | en_US | en_GB | en_AU |
|---|---|---|---|
| Color | Color | Colour | Colour |
| Organize your favorites | Organize your favorites | Organise your favourites | Organise your favourites |
| License | License | Licence | Licence |
| Move to Trash | Move to Trash | Move to Bin | Move to Bin |
| Canceled | Canceled | Cancelled | Cancelled |
| Customize the center panel | Customize the center panel | Customise the centre panel | Customise the centre panel |
| Analyze | Analyze | Analyse | Analyse |
| Gray | Gray | Grey | Grey |
| Behavior | Behavior | Behaviour | Behaviour |
| Catalog | Catalog | Catalogue | Catalogue |

Identical in all three (kept as explicit entries so key parity holds): "Check your mailbox", "Program" (the computer sense is "program" in UK/AU too).

Things to check:
- "License" is a noun here, so I used "Licence". If it is a verb button, it should stay "License" in all variants.
- "Move to Trash" became "Move to Bin" (vocabulary, not spelling). Revert it if you want the Mac Trash name kept everywhere.
- en_AU is identical to en_GB for every key; no Australian-only idiom applied.
- I did not check where the strings render in code (none supplied), so no length or layout check was done.
