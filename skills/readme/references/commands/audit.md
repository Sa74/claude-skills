# audit

Mechanical checks you can prove with a command. Run them, report, then fix
only if the user asks (or `write`/`polish` called this step).

## 1. Run the script

```bash
python3 <this skill's directory>/scripts/audit.py README.md
```

It runs checks 1–12 below (`--list-rules` shows the rule ids and severities;
numbers repeated, install in two places and decoration are warnings).
No dependencies beyond Python 3.9. A finding that is right to keep gets
`<!-- claude-skills-disable <rule-id> -->` on its line or the line above.
If Python is not available, run the checks below with `grep` and `xmllint`
and say so.

## 2. Then look

The script cannot judge a render: open the README where it will be read
(GitHub, the package page) and confirm the images and dark mode.

## Checks

What the script checks, with the rule each one enforces.

1. **Referenced files exist**. Every local `src=`, `srcset=` and
   `](./…)` target is on disk.
   `grep -oE '(src|srcset)="[^"]+"|\]\([^)#]+\)' README.md` then test each
   local path.
2. **SVGs are valid XML**. `xmllint --noout` on every referenced SVG.
3. **No emoji or `&nbsp;` in SVGs**. Search each SVG for `&nbsp;` and
   for characters above U+2600 outside numeric entities.
4. **Light and dark pairs complete**. Every `-light.svg` has its
   `-dark.svg` and the reverse.
5. **Each number once**. List every number of 3+ digits or with a
   unit or `%`; any value outside version strings and code blocks that
   appears more than once is a finding (show each location).
6. **Install in one place**. Install commands in code blocks (`brew install`,
   `npm i`, `cargo install`, `pip install`, `curl … | sh`, `go install`)
   appear in one section only.
7. **TOC or nav badges, not both**.
8. **One hero.** At most one image or `<picture>` before the first section.
9. **Anchors resolve.** Every `#anchor` link matches a heading (GitHub
   slug rules: lowercase, spaces to `-`, punctuation dropped, emoji dropped
   but the leading `-` kept).
10. **Alt text.** Every `<img>` has a non-empty `alt` except purely
    decorative images, which use `alt=""`.
11. **Mermaid fences parse.** Each ```` ```mermaid ```` block starts with a
    known diagram type.
12. **No decoration.** No generated banners (capsule-render and similar),
    no badges used as navigation, no emoji in headings, no Mermaid
    `journey` diagrams (their scores are invented).

## Output

```
Audit: <n> checks, <n> passed
FAIL  1 Referenced files: ./assets/gauge.svg missing (line 42)
FAIL  5 Numbers: "412" ×3 (lines 8, 51, 210)
pass  2 SVG valid (3 files)
...
```

Every FAIL gives the line and the fix. Never report a pass you did not run.
