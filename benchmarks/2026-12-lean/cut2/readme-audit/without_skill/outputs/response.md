I checked `work/README.md` and the two SVGs in `work/assets/`. I found 11 problems, ordered by severity. I changed nothing.

**Broken**

1. **Broken Mermaid diagram (lines 46-49).** `graphs LR` is not valid. It must be `graph LR` or `flowchart LR`. GitHub will show a syntax error instead of the diagram.
2. **`hero.svg` is invalid XML.** It contains `&nbsp;`, which is not a defined entity in XML. Browsers and GitHub will refuse to render the file, so the image on line 3 shows as broken. Use `&#160;` or a plain space.
3. **Dead anchors (lines 9, 15).** The Usage heading is `## ⚡ Usage`, so GitHub's slug is not `usage`. The emoji is dropped and a leading hyphen remains, which is why `#-usage` happens to work. That is fragile, and it is inconsistent with `#install`. The cleaner fix is to remove the emoji from the heading and link to `#usage`.
4. **Wrong anchor for Licence (line 17).** The link text and heading say "Licence" (UK spelling), but the link target is `#license`. The anchor for `## Licence` is `#licence`, so this link goes nowhere.

**Content and consistency**

5. **Redundant "Quick start" (lines 51-55).** It repeats Install and Usage in one command. It is also placed after Benchmarks, which is late for something people need first. Either merge it into Install and Usage or move it above them. It is missing from the Contents list either way.
6. **Incomplete Contents (lines 12-17).** It omits Features and Quick start. It also sits between the badges and the one-line description, which splits the title from the pitch.
7. **Duplicated claim with different meaning (lines 19, 44).** Line 19 says Driftwood "syncs a folder of Markdown notes ... in 340 ms", with no size given. Line 44 says a full rebuild of 2,000 notes takes 340 ms. "Syncs" and "rebuild" are different operations, and the first claim has no workload. State one claim, with its conditions.
8. **Unsupported benchmark.** The benchmark chart is a bare bar with a "rebuild, ms" label. It has no axis, no comparison and no hardware or method. Nobody can reproduce or interpret the 340 ms figure.

**Images and accessibility**

9. **Missing alt text (line 42).** `<img src="assets/bench-light.svg" />` has no `alt`. The decorative banner on line 1 has `alt=""`, which is fine, but the chart carries information and needs a description.
10. **Light-only chart, unconfirmed theme handling.** The filename `bench-light.svg` suggests a light variant. The README advertises Dark mode but does not use `<picture>` with `prefers-color-scheme` to serve a dark variant. A dark-theme reader may see a poorly visible chart. The SVG's rect also has no explicit fill, so it renders black by default and would vanish on a dark background.
11. **Redundant, externally dependent banner (lines 1-3).** The Vercel capsule-render banner and `hero.svg` are stacked, so the page has two hero images. The first depends on a third-party service, and the capsule has no text or alt beyond the empty one. The `# Driftwood` heading then repeats the name a third time. Pick one hero and drop the other. Also, the badge row (lines 7-10) only duplicates the Contents list and uses heavy for-the-badge shields.

**Minor**

- Mixed spelling: "Licence" (UK) in the heading versus `LICENSE` file and `#license` anchor (US). Pick one.
- `[LICENSE](LICENSE)` could not be checked, because only `README.md` and `assets/` were provided. Confirm the file exists in the repo.
- `brew install driftwood` assumes a Homebrew formula or tap exists. Confirm it is published, or give the tap name.
- Features are bare fragments with no explanation, for example what "Wiki links" does or how search works offline.
