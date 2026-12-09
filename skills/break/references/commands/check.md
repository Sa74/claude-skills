# check

Judge a finished or near-finished piece against the self-tests and floors.
Report first; fix only when asked, or when `build` called this step.

## Tests

| Test | Pass when |
|---|---|
| Manifest | Every load-bearing fact is present (unit changes fine). No number, date or named figure appears that is not in the manifest, unless framed as fiction. Nothing the audience didn't come for; no security weakness published |
| Baseline | The audience does something the no-skill page doesn't offer, and it is at least as well made |
| No holes | No empty boxes, placeholder letters or "blank until" cards |
| Template | The consumption loop differs from the template named in the diagnosis |
| Textbook | The main visual could not sit unchanged in a textbook |
| Topic swap | Swapping the subject breaks the structure |
| Ten seconds | In the first ten seconds the audience does something other than begin reading |
| Retelling | One sentence describes it and would make a stranger smile |
| Copy budget | No unit over two sentences; total within the word cap |
| Motion | Every animation teaches a fact or behaves like a real object |
| Reduced motion | `prefers-reduced-motion` freezes everything (check the CSS/JS, not the intent) |
| Sound | Strictly opt-in, or none |
| Access | Semantic structure and alt text for what screen readers need |
| Native | Uses the host design system; correct in light and dark |
| Rendered | You have looked at `scripts/shot.py` output; no clipping or collisions; the first screen passes the first-screen test |
| Ten seconds | Both halves hold: something fresh from the crux, and a true sense of what the subject does for the reader; nothing implies a feature or result the subject lacks |
| Words | The text alone says what it is, what it does for the reader and why this one, at least as well as the plain version would |

If there is no fact manifest yet, build one from the source before testing.
For an HTML page, run `python3 scripts/audit.py <page> --facts <source>`
first: its errors are evidence for the tests above (card grid → Template,
security or invented number → Manifest, long unit → Copy budget).

## Output

```
Score: <passes> of 15
P0 (ship-blocking: invented or missing facts, a published security weakness, holes, no reduced motion, broken render)
  - <test>: <evidence> → <fix>
P1 (still a template or worse than one: baseline, template, textbook, topic swap, ten seconds)
  - ...
P2 (craft: copy budget, motion, native)
P3 (polish)
Next: <escalate if any P1, otherwise fix the P0s and ship>
```
