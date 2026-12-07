Added en-GB and en-AU to every string and wrote the result to `outputs/Localizable.xcstrings`.

Both locales get the same values, since these strings don't differ between British and Australian English:

- Color: Colour
- Organize your favorites: Organise your favourites
- License: Licence
- Move to Trash: Move to Bin (Apple's UK and AU wording for the Finder action)
- Canceled: Cancelled
- Customize the center panel: Customise the centre panel
- Analyze: Analyse
- Gray: Grey
- Behavior: Behaviour
- Catalog: Catalogue

Unchanged, copied as-is into both locales: "Program" (the software sense is spelled the same in GB and AU) and "Check your mailbox".

Notes:
- "License" is translated as the noun "Licence". If it is used as a verb anywhere, it should stay "License".
- I did not run the file through Xcode. It is valid JSON and uses Xcode's usual formatting, so Xcode may reflow whitespace when you open it.
