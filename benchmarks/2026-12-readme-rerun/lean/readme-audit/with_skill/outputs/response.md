Audit of `work/README.md`: 15 findings (9 errors, 6 warnings) across 12 rules, 0 rules clean. I ran `scripts/audit.py` and changed nothing. The audit command only reports; fixes happen if you ask.

```
Audit: 12 rules, 1 files, 15 findings
FAIL  readme-missing-file    line 59  LICENSE does not exist
FAIL  readme-svg-invalid     line 3   assets/hero.svg: undefined entity (line 1, col 94)
FAIL  readme-svg-emoji       line 3   assets/hero.svg contains &nbsp; and emoji
FAIL  readme-theme-pair      line 42  assets/bench-light.svg has no bench-dark.svg
FAIL  readme-number-repeat   lines 19, 44  "340" appears twice
FAIL  readme-install-once    line 54  install command in "Quick start" and "Install" (line 31)
FAIL  readme-toc-and-badges  line 14  contents list plus nav badges (line 8)
FAIL  readme-one-hero        line 3   2 heroes before first section
FAIL  readme-anchor          line 17  #license matches no heading
FAIL  readme-alt-text        line 42  bench-light.svg <img> has no alt
FAIL  readme-mermaid-type    line 46  block starts with 'graphs', not a diagram type
FAIL  readme-decoration      lines 1, 8, 9, 34  banner, nav badges, emoji heading
```

Fixes, by finding:

1. **Missing file (line 59).** `LICENSE` is not on disk. Add the file, or drop the link.
2. **hero.svg is invalid XML (line 3).** It has an undefined entity at line 1, col 94, plus `&nbsp;` and the emoji 🌊. Do not edit it in place if it is a brand asset. Write a new SVG with numeric entities and no emoji, then point the README at it.
3. **bench-light.svg has no dark pair (line 42).** Add `assets/bench-dark.svg` and use a `<picture>` element with both.
4. **Missing alt (line 42).** Give the benchmark image alt text that states the result.
5. **Anchor (line 17).** The heading is `## Licence` (slug `#licence`) but the link points to `#license`. Change the link to `#licence`.
6. **Mermaid (line 46).** `graphs LR` should be `graph LR` (or `flowchart LR`).
7. **Two heroes (line 3).** The capsule-render banner and `hero.svg` both sit before the first section. Keep one; the banner is also decoration (line 1) and should go.
8. **Nav badges and a contents list (lines 8, 14).** Keep one. The for-the-badge buttons (lines 8-9) are decoration, so drop them and keep the list.
9. **Emoji in heading (line 34).** Change "⚡ Usage" to "Usage". That also fixes the `#-usage` anchor in the contents list.
10. **"340" twice (lines 19, 44).** The opening sentence says 340 ms and the benchmark section repeats it. State it once, with the 2,000-note setup.
11. **Install in two places (lines 31, 54).** "Quick start" repeats `brew install driftwood`. Merge it into "Install" or remove it.

Not covered, because the script cannot judge it:
- I did not render the README as GitHub will, so I have not checked how the images look or how dark mode behaves.
- The audit checks mechanics only. Beyond the rules above, the README has no proof it works (no real output or screenshot), and the Features list is bare. `critique` covers that.

Next, type one of:
- `/readme polish work/README.md` to audit, fix, truth-check and render in one pass.
- `/readme critique work/README.md` for the scored review of evidence and truth.
