Added en-GB and en-AU to `outputs/Localizable.xcstrings`.

Both locales get the same wording for these 10 strings:

- Color -> Colour
- Organize your favorites -> Organise your favourites
- License -> Licence
- Move to Trash -> Move to Bin
- Canceled -> Cancelled
- Customize the center panel -> Customise the centre panel
- Analyze -> Analyse
- Gray -> Grey
- Behavior -> Behaviour
- Catalog -> Catalogue

Left without en-GB/en-AU entries because the US text is already correct for both: "Check your mailbox" and "Program". Both fall back to the en source text. "Program" stays as is because it reads as software or a schedule; if you mean a TV or event programme, say so and I'll add it.

Two things to check:

- "License" is mapped to the noun "Licence". If it's used as a verb, it should stay "License".
- "Move to Bin" is the macOS wording for both en-GB and en-AU.

All new entries are marked `translated`. I didn't change any existing keys, and the source language is still `en`.
