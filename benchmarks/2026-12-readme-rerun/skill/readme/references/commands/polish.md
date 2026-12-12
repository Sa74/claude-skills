# polish

The last pass before publishing.

## Steps

1. **Audit:** `python3 scripts/audit.py README.md`; fix every error.
2. **Truth pass:** every price, licence, platform, version and number matches
   a source you can name. Anything unconfirmed goes to the user as a
   question, not into the README.
3. **Render once** (GitHub preview or a GFM renderer) and look at every
   image in light and dark.
4. **Fix P0/P1 from `critique`** only if a critique was run or something is
   plainly broken; list the rest for the user.

## Output

```
Audit: clean.  Fixed: <list>
Left for you: <list, unconfirmed facts, Needs you items>
Rendered: light ✓ dark ✓
```
