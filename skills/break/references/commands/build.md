# build

The whole method, end to end. This is also what runs when the skill loads
from a plain request ("make this page engaging").

## Steps

1. **Diagnose** (references/commands/diagnose.md). Show the result briefly.
2. **Pitch** (references/commands/pitch.md). If a person is present, wait
   for their pick. If not, take the recommendation.
3. **Build** with the craft rules in SKILL.md method step 6:
   - motion teaches or is physical; nothing loops for decoration;
   - pressing a thing causes the real phenomenon wherever the medium allows;
   - constraints are played openly;
   - inside the host design system, native in light and dark;
   - floors: `prefers-reduced-motion` freezes everything, sound is opt-in,
     semantic structure and alt text stay.
4. **Count the copy.** Go through every visible text unit (paragraph,
   label, caption, bubble, slip) and count its sentences; fragments ending
   in a full stop count. Any unit with three or more gets split or cut.
   Total words within the budget from the diagnosis. Report both.
5. **Look at it.** Render it, screenshot it in light and dark, and once
   with reduced motion. Fix collisions, clipping and wrong content.
6. **Check** (references/commands/check.md). Fix every P0 and P1 before
   delivering.

## Delivery note

Ship a short note with the piece:

```
Template avoided: <the default named in the diagnosis>.
Kill-list: <what was deleted, not restyled>.
Concept: <name>, <one line>. Rejected: <the others, one line each>.
The audience: <what they do>.
Words: <count> of <budget>. Units over two sentences: 0.
Facts: <n> of <n> in the manifest present; nothing invented.
Floors: reduced motion <how>, sound <opt-in or none>, alt text <yes>.
Retelling: "<one sentence a stranger would smile at>"
```
