Audit of `work/README.md`: 12 rules run, 12 findings (9 errors, 3 warnings). Ran `scripts/audit.py`; nothing was changed. Say the word and I'll fix them.

```
Audit: 12 rules, 12 FAIL
FAIL  readme-missing-file     line 59  LICENSE does not exist
FAIL  readme-svg-invalid      line 3   assets/hero.svg: undefined entity (line 1, col 94)
FAIL  readme-svg-emoji        line 3   assets/hero.svg: &nbsp; and emoji 🌊
FAIL  readme-theme-pair       line 42  assets/bench-light.svg has no bench-dark.svg
FAIL  readme-number-repeat    line 44  "340" appears twice (lines 19, 44)            [warning]
FAIL  readme-install-once     line 54  install command in "Quick start" and "Install" (line 31) [warning]
FAIL  readme-toc-and-badges   line 14  table of contents plus nav badges (line 8)
FAIL  readme-one-hero         line 3   capsule-render banner and hero SVG
FAIL  readme-anchor           line 17  #license matches no heading
FAIL  readme-alt-text         line 42  <img assets/bench-light.svg> has no alt
FAIL  readme-mermaid-type     line 46  block starts with "graphs", not a diagram type
FAIL  readme-feature-bullets  line 21  "Features" is a plain list of 4 bullets       [warning]
```

Fixes, in order of impact:

1. **LICENSE missing (line 59).** Add a `LICENSE` file with the MIT text, or remove the link. I can't know the copyright holder, so I won't invent one.
2. **hero.svg is broken XML (line 3).** `&nbsp;` is an HTML entity, so GitHub won't render the image. Replace it with `&#160;` or a plain space and drop the 🌊 (use a text label or numeric entity). Then run `xmllint --noout assets/hero.svg`. It's your hero, so I'd want your OK before editing it.
3. **Two heroes (lines 1 and 3).** Keep either the capsule-render banner or `hero.svg`, not both.
4. **Contents list and nav badges together (lines 8 and 12-17).** The badges are the navigation, so delete the "Contents" list, or the badges if you prefer.
5. **`#license` anchor is dead (line 17).** The heading is "Licence", so the slug is `#licence`. Fix the spelling on one side. If you delete the Contents list (item 4), this goes away.
6. **bench-light.svg has no alt (line 42) and no dark twin.** Add something like `alt="Full rebuild of 2,000 notes: 340 ms"`, and create `assets/bench-dark.svg` or use a `<picture>` with both. The two SVGs are valid and emoji-free.
7. **Mermaid typo (line 47).** `graphs LR` should be `graph LR` (or `flowchart LR`).
8. **"340 ms" appears twice (lines 19 and 44).** Keep it where it lands hardest, which is the hook, and make the benchmark caption say "2,000 notes, full rebuild" without repeating the number.
9. **Install commands in two sections (lines 31 and 54).** Remove "Quick start", or fold it into "Install" as a one-line variant.
10. **Features is a plain bullet list (line 21).** Turn it into cards or a grid. Per the skill's rule of never losing content, all four items stay.

The script can't judge how the page renders. Once fixed, open the README on GitHub to check the images, SVG animation and dark mode.
