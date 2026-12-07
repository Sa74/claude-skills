# distill

Shorter and faster to scan, with zero facts lost. Target: the whole README,
or one section.

## Steps

1. **List the facts first** (fact sheet, or build one): every number,
   command, link and claim in the target. These all survive (Rule 1).
2. **Cut repeats** (Rule 2): each number, install step and hero once.
3. **Shrink the hook** to one sentence and one visual (L2); move the rest
   into a `<details>` with a summary line worth clicking (L4).
4. **Turn prose into scannable forms**: a paragraph of features → cards;
   a paragraph of comparisons → a table with ✅ ❌; a long explanation → a
   collapsed table that reads in 3 seconds (L8).
5. **Keep verbatim** what Rule 1 protects: code blocks, `--help` output,
   diagrams (wrap them, never trim them).
6. **Re-check the facts list.** Every item still present.

## Output

The edited README, then:

```
Lines: <before> → <after>. Visible above the first <details>: <before> → <after>.
Facts: <n> of <n> kept.
Moved into <details>: <list>
```
