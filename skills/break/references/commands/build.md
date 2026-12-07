# build

The whole method, end to end. This is also what runs when the skill loads
from a plain request ("make this page engaging").

## Steps

1. **Diagnose, briefly.** Name the template, write the kill-list and the
   fact manifest (method steps 1 and 4). If a person is present, show it.
   Read references/commands/diagnose.md only if unsure how.
2. **Pitch.** If a person is present, follow references/commands/pitch.md
   and wait for their pick. If not, do not write the pitches out: choose one
   concept, and name the two you rejected in one line each in the delivery
   note.
3. **Build it once**, with the craft rules in SKILL.md method step 6:
   - motion teaches or is physical; nothing loops for decoration;
   - pressing a thing causes the real phenomenon wherever the medium allows;
   - constraints are played openly;
   - inside the host design system, native in light and dark;
   - floors: `prefers-reduced-motion` freezes everything, sound is opt-in,
     semantic structure and alt text stay.
4. **Count the copy.** Every visible text unit has two sentences or fewer;
   total words within the budget. Walk the manifest: every fact present,
   nothing added.
5. **Look at it once.** Render one screenshot and fix collisions, clipping
   and wrong content; screenshot again only after a fix. Check dark mode and
   reduced motion in the code (tokens, the media query) unless the piece
   uses its own colours, then screenshot dark once.
6. **Self-test** against SKILL.md "Self-tests before you ship". Run the full
   `check` (references/commands/check.md) only when asked.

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
