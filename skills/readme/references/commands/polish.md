# polish

The last pass before publishing.

## Steps

1. **Run `audit`** (references/commands/audit.md) and fix every FAIL.
2. **Run `critique`** (references/commands/critique.md). Fix every P0 and
   P1; list P2/P3 for the user rather than fixing them unasked.
3. **Truth pass** (L9): every price, licence, platform, version and number
   matches the fact sheet or a source you can name. Anything unconfirmed goes
   to the user as a question, not into the README.
4. **Render it.** View the README on GitHub, or a GitHub-flavoured preview,
   in light and dark. Look at every image and diagram.
5. **Changelog** (when an earlier version exists): added, changed,
   preserved, per "Output" in SKILL.md.

## Output

```
Audit: <n>/<n> pass.  Critique: <score>/36.
Fixed: <list>
Left for you: <P2/P3 list, unconfirmed facts>
Rendered: light ✓ dark ✓
```
