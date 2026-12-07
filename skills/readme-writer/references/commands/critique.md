# critique

A scored review of how the README reads. Report only; change nothing unless
the user asks. Use the rules in SKILL.md as the yardstick.

## Score each, 0–4

| Area | 4 means | Rules |
|---|---|---|
| Hook | One bold sentence + one visual; the point lands in under 15 seconds | L2 |
| Navigation | For-the-badge links or a TOC, not both; sections reachable | Rule 2, toolkit 6 |
| No repetition | Every number, install step and hero appears once | Rule 2 |
| Nothing lost | Every fact, code block, diagram and `<details>` from the previous version survives (diff against git `HEAD` when there is one) | Rule 1 |
| Creative value | At least 2 of: scenarios, before/after, comparison, journey, troubleshooting tree | Rule 3, L1 |
| Visuals | Banner, real SVG asset(s), 2+ Mermaid types, features not as a bullet list | Toolkit |
| Scan speed | Every section has a way in (`<details>`, anchor, badge); collapsed content is faster to read than its summary promised | L4, L8 |
| Truth | Every number has a source; nothing about price, licence or open source assumed | Rule 1, L9 |
| Integrity | Referenced files exist; SVGs valid; brand assets untouched | Rule 4, L5, L6 |

## Output

```
Score: <total> / 36
Hook 3 · Navigation 4 · No repetition 1 · ...

P0 (wrong or broken: false facts, missing files, lost content)
  - <location>: <what> → <fix>
P1 (repetition, slow hook, no creative value)
P2 (visual and scan-speed gaps)
P3 (polish)

Next: <distill | bolder | write <section> | polish>, because <one line>
```

Quote the exact line or count the exact repeats ("412 appears 4 times:
badge, intro, pie caption, testing section"). No finding without evidence.
