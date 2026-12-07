I found 14 problems in work/README.md and its assets. Line numbers refer to README.md.

**Broken or wrong**

1. **Broken Mermaid diagram (lines 46-49).** `graphs LR` is not valid syntax. It must be `graph LR` or `flowchart LR`, so GitHub shows a render error instead of the diagram.
2. **Broken table-of-contents link (lines 17, 57).** `[Licence](#license)` points to `#license`, but the heading is "Licence", whose anchor is `#licence`. The link goes nowhere. Make the spelling match.
3. **Broken Usage anchors (lines 9, 15, 34).** The heading `## ⚡ Usage` produces an anchor that starts with a dash (`#-usage`). That is fragile, and it depends on how the emoji is handled. The Install links use `#install`, so the two are inconsistent. Drop the emoji from the heading and link to `#usage`.
4. **Missing LICENSE file (line 59).** `[LICENSE](LICENSE)` links to a file that is not in the folder (only README.md and assets/ exist). It will 404.
5. **Invalid hero.svg (`assets/hero.svg`).** It uses `&nbsp;`, which is not a defined XML entity, so the SVG fails to parse and the hero image shows broken. Use a plain space or `&#160;`.
6. **Ambiguous benchmark claim (lines 19, 44).** Line 19 says Driftwood "syncs" a folder in 340 ms, with no note count. Line 44 gives 340 ms for a full rebuild of 2,000 notes. Syncing and a full rebuild are different operations, and the first claim has no stated conditions (note count, hardware, how it was measured). The benchmark SVG is a bar of width 340 with no axis or unit, so it does not back up the figure.

**Accessibility and rendering**

7. **Missing alt text (line 42).** The benchmark `<img>` has no `alt`. Screen readers get nothing, and the chart's information is lost if the image fails to load.
8. **Weak alt text (line 3).** `alt="Driftwood"` just repeats the title, and the H1 right below it says the same thing.
9. **Empty alt on the banner (line 1).** `alt=""` is fine if the image is decorative, but see item 10.
10. **Third-party banner (line 1).** The capsule-render.vercel.app image depends on an external service. It breaks if the service is down or blocked, and it leaks the visitor's request to a third party. It also renders as a second banner stacked above the local hero image on line 3. The README has two heroes and an H1 repeating the name three times.
11. **Light-only benchmark chart.** It is named `bench-light.svg`, with no dark variant or `<picture>` element, and the SVG has no fill or background set. On GitHub dark mode the black default fill on a transparent background will be unreadable or invisible. The README also advertises "Dark mode" as a feature.
12. **Badge buttons for navigation (lines 7-10).** They are image-only links to anchors with alt text only, and they duplicate the Contents list directly below. For a README this short, the badges and the Contents list are redundant.

**Structure and content**

13. **Wrong order and redundancy (lines 12-19, 51-55).** The Contents list comes before the one-line description, so the reader hits navigation before learning what the project is. "Quick start" (line 51) comes after Benchmarks and repeats the Install and Usage commands in one line. It is missing from Contents. It should be merged into Install/Usage or moved up. The Features list is also missing from Contents.
14. **Inconsistent spelling.** The README uses "Licence" (British) for the heading but `#license` (American) for the anchor, and the install and usage steps do not say what output to expect. "Driftwood" is installed with `brew install driftwood` with no tap given. If it is not in homebrew-core, the command fails. Please confirm the formula exists.

**Suggested fix order:** items 1, 2, 4 and 5 are hard breakages and come first. Next are items 3, 7 and 11, which affect navigation and accessibility. The rest are polish.
