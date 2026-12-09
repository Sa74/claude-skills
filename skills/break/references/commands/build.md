# build

The whole method, end to end. This is also what runs when the skill loads
from a plain request ("make this page engaging").

## Steps

1. **Diagnose, briefly.** Name the template, write the kill-list and the
   fact manifest (method steps 1 and 5), and find the crux (step 2): search
   everything the source comes with before calling it missing. If a
   person is present, show it. Read references/commands/diagnose.md only if unsure how.
2. **Pitch.** If a person is present, follow references/commands/pitch.md
   and wait for their pick. If not, decide with no questions:
   - **Write the brief yourself**, three lines: who the piece is for, what
     they should do or feel, and what this subject has that no other has.
   - **Sketch three concepts** with different consumption models.
   - **Choose by rule, not taste.** Drop any that survives the topic swap
     (it would work for any subject), any the source can't supply after
     you searched it, any that leaves out the crux when the source has
     it, and any whose concept is the subject presenting itself (the
     product's own UI rebuilt, the report's own tables restyled): that is
     one object inside a concept, not a concept. Also drop any whose
     audience action the subject doesn't really do or need (a contest,
     quiz or game the subject never offers). Write each concept's
     retelling sentence first; if it only describes the subject, or
     describes something the subject doesn't do, drop it. Of the rest, pick
     the one that best gives both awe and understanding in ten seconds
     (SKILL.md "What a finished piece does"), then the one furthest from
     the baseline.
   - Put the brief and the two runners-up, one line each, in the delivery
     note, so the person can redirect with one word.
3. **Build it once**, with the craft rules in SKILL.md method step 7:
   - the visual bar: a striking first screen, identity from the subject,
     no holes;
   - motion teaches or is physical; nothing loops for decoration;
   - pressing a thing causes the real phenomenon wherever the medium allows;
   - constraints are played openly;
   - inside the host design system, native in light and dark;
   - floors: `prefers-reduced-motion` freezes everything, sound is opt-in,
     semantic structure and alt text stay.
4. **Run the audit.** `python3 scripts/audit.py <page.html> --facts <source>`
   (the script sits in this skill's folder). Fix every error and run it
   again until it is clean; warnings need a reason in the delivery note.
   A `break-card-grid` error means those facts need a different form, not
   new labels. Then count the words against the budget and walk the
   manifest: nothing the audience didn't come for. Then the words-only
   test: the text alone must say what the subject is, what it does for the
   reader and why this one, at least as well as the baseline would.
5. **Look at it once.** `python3 scripts/shot.py <page.html>` (add `--dark`
   for dark mode) and open the PNG. Fix collisions, clipping and wrong
   content; screenshot again only after a fix. Then the first-screen test
   (SKILL.md self-tests): a pale page of boxes under a headline fails, and
   so does one the baseline beats; either way, rebuild the first screen
   before anything else. Check dark mode and reduced motion in the code
   (tokens, the media query) unless the piece uses its own colours, then
   screenshot dark once.
6. **Self-test** against SKILL.md "Self-tests before you ship". Run the full
   `check` (references/commands/check.md) only when asked.

## Delivery note

Ship a short note with the piece:

```
Brief: <for whom; what they do or feel; what only this subject has>.
Template avoided: <the default named in the diagnosis>.
Kill-list: <what was deleted, not restyled>.
Crux: <what it is and where it came from>, or <where you searched>.
Concept: <name>, <one line>. Rejected: <the others, one line each>.
Ten seconds: awe = <what is fresh>; understanding = <what they now know it does for them>.
Lines: <the page's line for what it is>; <its line for what it does for the reader>.
The audience: <what they do>.
Words: <count> of <budget>. Audit: clean (or each warning with its reason).
Looked at: <the screenshot path>, or "not looked at: no browser found".
Facts: <n> of <n> in the manifest present; nothing invented.
Floors: reduced motion <how>, sound <opt-in or none>, alt text <yes>.
Baseline: <what the visitor does here that the template page can't offer>.
Retelling: "<one sentence a stranger would smile at>"
```
