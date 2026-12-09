# variants

Produce US, UK and Australian English from one English source. Rules:
references/languages/en.md.

## Steps

1. **Pick the source** (usually en_US).
2. **Change only what differs:** spelling (-ize/-ise, -or/-our, -er/-re,
   -og/-ogue), vocabulary where it differs, date and number formats in
   literal examples. Never touch keys, specifiers or product names.
3. **Check the room** of every string that got longer (Favorites →
   Favourites): SKILL.md "Fit the app". A fixed-room label is seen on screen
   in each variant, or listed as not checked.
4. **List every change** so a reviewer can scan it.

## Output

The variant files, then a table: key, en_US, en_GB, en_AU, for every key
that differs. Keys identical in all three are not listed.
