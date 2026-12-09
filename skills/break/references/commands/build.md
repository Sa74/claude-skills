# build

The whole method, end to end. This is also what runs when the skill loads
from a plain request ("make this page engaging").

## Steps

1. **Diagnose, briefly.** Name the template, write the kill-list and the
   fact manifest (method steps 1 and 4). If a person is present, show it.
   Read references/commands/diagnose.md only if unsure how.
2. **Pitch.** If a person is present, follow references/commands/pitch.md
   and wait for their pick. If not, decide with no questions:
   - **Write the brief yourself**, three lines: who the piece is for, what
     they should do or feel, and what this subject has that no other has.
   - **Sketch three concepts** with different consumption models.
   - **Choose by rule, not taste.** Drop any that survives the topic swap
     (it would work for any subject) and any the source can't supply (no
     posters, no poster wall). Of the rest, pick the one furthest from the
     baseline, not the safest.
   - Put the brief and the two runners-up, one line each, in the delivery
     note, so the person can redirect with one word.
3. **Build it once**, with the craft rules in SKILL.md method step 6:
   - the visual bar: a striking first screen, identity from the subject,
     no holes;
   - motion teaches or is physical; nothing loops for decoration;
   - pressing a thing causes the real phenomenon wherever the medium allows;
   - constraints are played openly;
   - inside the host design system, native in light and dark;
   - floors: `prefers-reduced-motion` freezes everything, sound is opt-in,
     semantic structure and alt text stay.
4. **Count the copy.** Every visible text unit has two sentences or fewer;
   total words within the budget. Walk the manifest: every fact present,
   nothing added, and nothing the audience didn't come for.
5. **Look at it once.** Render one screenshot and fix collisions, clipping
   and wrong content; screenshot again only after a fix. Check dark mode and
   reduced motion in the code (tokens, the media query) unless the piece
   uses its own colours, then screenshot dark once. Hold the first screen
   against the baseline (SKILL.md self-tests); if the baseline wins, rebuild
   the first screen before anything else.
6. **Self-test** against SKILL.md "Self-tests before you ship". Run the full
   `check` (references/commands/check.md) only when asked.

## Delivery note

Ship a short note with the piece:

```
Brief: <for whom; what they do or feel; what only this subject has>.
Template avoided: <the default named in the diagnosis>.
Kill-list: <what was deleted, not restyled>.
Concept: <name>, <one line>. Rejected: <the others, one line each>.
The audience: <what they do>.
Words: <count> of <budget>. Units over two sentences: 0.
Facts: <n> of <n> in the manifest present; nothing invented.
Floors: reduced motion <how>, sound <opt-in or none>, alt text <yes>.
Baseline: <what the visitor does here that the template page can't offer>.
Retelling: "<one sentence a stranger would smile at>"
```
