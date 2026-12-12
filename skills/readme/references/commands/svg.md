# svg

One SVG drawn from this project's real data or structure: a chart of
measured numbers, a data-flow diagram with the real component names, a
timeline from the changelog. Not a banner, not decoration. If a screenshot
or a Mermaid block would show it as well, use that instead and say so.

## Steps

1. **Name what it shows and its source** (file, command, measurement).
   No number without a source.
2. **Draw it** small and plain: system font stack, two or three colours.
   One file for both themes: draw an opaque background of its own, or keep
   every colour on a transparent background at 3:1 or more against both
   #ffffff and #0d1117. No `-light`/`-dark` pair with `<picture>` and no
   `prefers-color-scheme` inside the SVG: both follow the reader's system,
   not their GitHub theme, and break when the two differ. Static unless motion itself explains
   something (data moving along a path); then respect
   `prefers-reduced-motion`.
3. **Valid XML:** no emoji, no `&nbsp;`; numeric entities only. Run
   `xmllint --noout <file>.svg`.
4. **Render it on a light and a dark background** and look at both: every
   label readable, nothing clipped or overlapping. `audit.py` checks the
   contrast (`readme-theme-contrast`).
5. **Embed** with alt text that states what it shows, numbers included.

## Output

Path(s), the embed snippet, and: `source: <...>, xmllint ok, rendered light and dark`.
