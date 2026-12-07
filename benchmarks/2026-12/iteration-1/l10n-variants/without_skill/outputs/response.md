I added en-GB and en-AU to every one of the 12 strings and wrote the result to `outputs/Localizable.xcstrings`. The file parses as valid JSON. I haven't opened it in Xcode. Every entry is marked `translated`, including the ones that are identical to the source.

Changes that apply to both variants:
- Color is Colour, Gray is Grey and Behavior is Behaviour.
- License is Licence, because the noun takes the c in both British and Australian English.
- Canceled is Cancelled, and Catalog is Catalogue.
- Analyze is Analyse.
- Organize your favorites is Organise your favourites.
- Customize the center panel is Customise the centre panel.

Differences between the two variants:
- Move to Trash is Move to Bin in en-GB, following Apple's UK macOS wording. en-AU keeps Move to Trash.

Unchanged in both variants:
- Program, because it reads as software here. Say if you mean a schedule or programme of events, and I'll change en-GB to Programme.
- Check your mailbox.

Tell me if you want any of the unchanged strings left out of the new locales and falling back to `en` instead.
