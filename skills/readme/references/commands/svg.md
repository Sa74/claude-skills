# svg

One SVG drawn from this project's real data or structure: a chart of
measured numbers, a data-flow diagram with the real component names, a
timeline from the changelog. Not a banner, not decoration. If a screenshot
or a Mermaid block would show it as well, use that instead and say so.

## Steps

1. **Name what it shows and its source** (file, command, measurement).
   No number without a source.
2. **Draw it** small and plain: system font stack, two or three colours that
   work on GitHub light and dark (or a `-light`/`-dark` pair with
   `<picture>`; both files must exist). Static unless motion itself explains
   something (data moving along a path); then respect
   `prefers-reduced-motion`.
3. **Valid XML:** no emoji, no `&nbsp;`; numeric entities only. Run
   `xmllint --noout <file>.svg`.
4. **Render it on a light and a dark background** and look at both: every
   label readable, nothing clipped or overlapping.
5. **Embed** with alt text that states what it shows, numbers included.

## Output

Path(s), the embed snippet, and: `source: <...>, xmllint ok, rendered light and dark`.
