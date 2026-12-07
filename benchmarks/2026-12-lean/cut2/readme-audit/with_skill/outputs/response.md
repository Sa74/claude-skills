Audit of `work/README.md`: 12 rules run, all 12 fail, 15 findings (9 errors, 6 warnings). I ran `scripts/audit.py`. Nothing was changed, since audit only reports. Tell me if you want the fixes applied (`/readme polish work/README.md`).

**Errors**

| Line | Rule | Problem | Fix |
|---|---|---|---|
| 3 | one-hero | Two heroes before the first section: the capsule-render banner (line 1) and `assets/hero.svg` | Keep one |
| 3 | svg-invalid | `assets/hero.svg` is not valid XML (undefined entity, line 1 col 94) | Remove the `&nbsp;` |
| 3 | svg-emoji | `assets/hero.svg` contains `&nbsp;` and the emoji 🌊 | Use plain text or numeric entities. This is an existing asset, so the skill says new assets get new files rather than editing it |
| 14 | toc-and-badges | Contents list (line 14) and navigation badges (line 8) | Keep one; plain headings or the list is enough |
| 17 | anchor | `#license` matches no heading. The heading is "Licence" (line 57) | Change the link to `#licence` (or the heading to "License") |
| 42 | alt-text | `bench-light.svg` image has no `alt` | Describe the chart, e.g. rebuild time in ms |
| 42 | theme-pair | `bench-light.svg` has no `bench-dark.svg` | Add the dark twin |
| 46 | mermaid-type | Block starts with `graphs`, not a diagram type | Use `graph LR` or `flowchart LR` |
| 59 | missing-file | `LICENSE` does not exist | Add the file, or fix the link. The README says MIT, so I have not verified that |

**Warnings**

| Line | Rule | Problem |
|---|---|---|
| 1 | decoration | Generated capsule-render banner; show the project instead (a screenshot, real output) |
| 8, 9 | decoration | Badges used as navigation |
| 34 | decoration | Emoji in heading "⚡ Usage". Removing it changes the slug to `#usage`, so update the link on lines 9 and 15 |
| 44 | number-repeat | "340" appears on lines 19 and 44. Keep one |
| 54 | install-once | `brew install driftwood` appears in "Install" (line 31) and "Quick start" (line 54). Keep one section |

**Not checked**
- Render on GitHub, including dark mode, was not looked at. The script cannot judge a render.
- The claim "340 ms for 2,000 notes" and the MIT licence have no source in this folder. The audit checks structure, not truth. A `critique` or `polish` pass would check them.
- The `bench-light.svg` bar is 340 wide on a 600 canvas with no axis. I did not check that it matches the figure.

**Needs you**
- A `LICENSE` file, or confirmation of the licence.
- Which hero to keep: the banner or `hero.svg`.
