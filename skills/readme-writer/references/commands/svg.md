# svg

Make one SVG asset, save it, embed it, and prove it renders. Read
`references/visual-patterns.md` for starting points.

## Steps

1. **Decide what it shows.** A capability or a number, as an abstract
   infographic: gauge, bar chart, flow, signal path, terminal with lines
   appearing (L7: never something that looks like the app's own UI).
   Numbers come from the fact sheet or the user; never invent one.
2. **Draw it.** Animation via CSS `@keyframes` or SMIL `<animate>` (L3),
   with a `@media (prefers-reduced-motion: reduce)` block that shows the
   final state. For a theme-aware asset, make both `-light` and `-dark`
   files and use `<picture>` (Rule 4: both files exist).
3. **Keep it valid XML** (L6): no emoji, no `&nbsp;`, numeric entities
   only (`&#8594;`, `&#183;`, `&#160;`).
4. **Validate:** `xmllint --noout <file>.svg` must print nothing.
5. **Render it** in a browser (or convert to PNG) and look at it: text not
   clipped, nothing overlapping, readable in light and dark.
6. **Embed it** in the README with real alt text that states what it
   shows, including any number in it.

## Output

The file path(s), the embed snippet, and one line: `xmllint ok, rendered,
alt text: "<text>"`.
