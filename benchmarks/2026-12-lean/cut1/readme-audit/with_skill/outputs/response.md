Audit of `work/README.md`: 12 rules run, 12 failed, 15 findings (9 errors, 6 warnings). Nothing was changed; audit only reports. Tell me if you want the fixes applied.

Command: `python3 scripts/audit.py README.md`

| Line | Level | Rule | Finding | Fix |
|---|---|---|---|---|
| 1 | warning | readme-decoration | capsule-render generated banner | Delete the line |
| 3 | error | readme-one-hero | 2 heroes before the first section (banner and `hero.svg`) | Keep one. Deleting the banner fixes it |
| 3 | error | readme-svg-emoji | `assets/hero.svg` contains `&nbsp;` and the emoji 🌊 | Replace `&nbsp;` with a normal space or `&#160;`, and remove the emoji |
| 3 | error | readme-svg-invalid | `assets/hero.svg` is not valid XML: undefined entity (line 1, col 94, the `&nbsp;`) | Same edit as above, then re-check with `xmllint --noout` |
| 8-9 | warning | readme-decoration | Badges used as navigation | Remove them; plain headings are enough |
| 14 | error | readme-toc-and-badges | Both a table of contents (line 14) and navigation badges (line 8) | Keep one. Remove the badges, keep the contents list |
| 17 | error | readme-anchor | `#license` matches no heading. The heading is spelled "Licence" | Change the link to `#licence`, or rename the heading |
| 34 | warning | readme-decoration | Emoji in heading "⚡ Usage" | Rename it to "Usage" and change `#-usage` to `#usage` in the links |
| 42 | error | readme-alt-text | `<img assets/bench-light.svg>` has no `alt` | Add a description, for example the rebuild time in ms |
| 42 | error | readme-theme-pair | `bench-light.svg` has no `bench-dark.svg` | Add the dark variant as a new file, or drop the light/dark naming |
| 44 | warning | readme-number-repeat | "340" appears on lines 19 and 44 | State it once |
| 46 | error | readme-mermaid-type | The mermaid block starts with `graphs`, which is not a diagram type | Use `graph LR` or `flowchart LR` |
| 54 | warning | readme-install-once | Install command in both "Quick start" and "Install" (line 31) | Keep one section |
| 59 | error | readme-missing-file | `LICENSE` does not exist | Add the file, or remove the link |

Notes beyond the script:
- The `bench-light.svg` bar is 340 px wide, matching the 340 ms claim on lines 19 and 44. The README gives no source for the 340 ms or for the 2,000-note benchmark (line 44). I did not verify either; there is no code or benchmark in the folder.
- The script cannot judge a render. Check the images and dark mode on GitHub after the fixes.

Needs you:
- Whether to apply the fixes. The `LICENSE` file and a dark benchmark image need your input or a new file.
- Confirmation of where the 340 ms figure comes from.
