I read work/README.md and both SVGs in work/assets/. I found 12 problems, listed with the most serious first. I didn't change anything.

**Broken**

1. **Contents link `#license` points nowhere.** The heading is "Licence" (line 57), so its anchor is `#licence`. Fix the link or the heading spelling. Line 17 itself also says "Licence" in the link text but `#license` in the target.
2. **`assets/hero.svg` is invalid XML and won't render.** It uses `&nbsp;`, which is not a defined entity in SVG/XML, so the image shows as broken. Use a literal space or `&#160;`.
3. **The Mermaid block (lines 46-49) won't render.** `graphs LR` is a typo for `graph LR` or `flowchart LR`. GitHub will show a syntax error.
4. **`[LICENSE](LICENSE)` (line 59) links to a file that isn't in the folder I was given.** I only saw README.md and assets/. If LICENSE is missing from the repo, the link is dead.

**Accessibility and rendering**

5. **`assets/bench-light.svg` has no `alt` (line 42).** Screen readers get nothing. The chart is also a bare bar with the label "rebuild, ms", so it conveys little without a text equivalent.
6. **Dark mode is not handled for the chart.** The file name implies a light-only variant. The rect has no fill, so it renders black, and the text defaults to black. Both disappear on GitHub's dark theme. Use a `<picture>` with a dark variant, or give the SVG explicit colours that work on both. The README advertises "Dark mode" itself, so this stands out.
7. **The banner image (line 1) has an empty `alt=""`.** It's also a third-party service (capsule-render.vercel.app), so the page depends on an external host staying up. It renders "Driftwood" as a header that is then repeated by hero.svg (line 3) and the `# Driftwood` heading (line 5), which is three titles stacked.
8. **The hero SVG puts text inside an image.** That text isn't selectable or searchable. Its alt text only repeats the project name, so the tagline "notes to site" isn't available to screen readers.

**Content and structure**

9. **The 340 ms claim is inconsistent.** Line 19 says Driftwood syncs "a folder" in 340 ms. Line 44 says a full rebuild of 2,000 notes takes 340 ms. These are different workloads (sync vs. full rebuild, and unspecified size vs. 2,000 notes), so the headline claim is vague. No machine, version or method is given for the benchmark, and the chart is a single bar with no comparison. "Syncs" is also odd wording for a static-site builder; the usage is `build`.
10. **Install and Quick start duplicate each other.** Both run `brew install driftwood` (lines 31 and 54). Quick start comes after Benchmarks, far from Install. Merge them into one flow of install, then build. I can't tell whether `brew install driftwood` works without a tap, so confirm that.
11. **The Contents list is incomplete and misplaced.** It leaves out Features and Quick start, and it sits above the one-line description, so the first thing a reader sees after the title is navigation instead of what the project is. The nav badges at the top also duplicate it and cover only Install and Usage.
12. **Anchors are inconsistent.** `#-usage` is correct for the "⚡ Usage" heading, but only because of the emoji. It's fragile, since renaming the heading breaks it silently, and it's the only heading with an emoji. Drop the emoji or keep it consistent.

**Minor**

- Licence line gives only "MIT" with no copyright holder or year; this is fine if the LICENSE file has it.
- "Licence" is British spelling while the anchor and common convention use "License". Pick one, and apply it to the heading, the link and the anchor together.
