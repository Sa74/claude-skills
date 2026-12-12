# critique

A scored review. Report only; change nothing unless asked.

## Score each, 0–4

| Area | 4 means |
|---|---|
| Ten seconds | Line one says what it is; evidence and the run command are visible without scrolling far |
| Evidence | The project is shown working (capture, real output, example), not described |
| Truth | Every number and claim has a source; nothing invented or assumed |
| Economy | Each fact once; no filler; reference material collapsed |
| No decoration | No generated banners, nav badges, emoji headings, quota diagrams |
| Nothing lost | Every fact, code block and link from the previous version survives (diff against git `HEAD` when there is one) |
| Integrity | Referenced files exist, SVGs valid, alt text present, brand assets untouched |

## Output

```
Score: <total> / 28
Ten seconds 3 · Evidence 1 · ...

P0 (false or broken: invented facts, missing files, lost content)
  - <location>: <what> → <fix>
P1 (no evidence, slow start, repetition)
P2 (decoration, length)
P3 (polish)

Next: <bolder | distill | write <section> | polish>, because <one line>
```

Quote the exact line for every finding. No finding without evidence.
