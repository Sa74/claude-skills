I rebuilt `work/README.md` in place (command: `write`).

**What it shows now**
- The first screen has the logo, a one-sentence description, and a flat fact-badge row (Node >=18, ES modules, 0 dependencies, WCAG 2.1). Below that is one new hero image, `work/docs/images/grey-ratios.svg`: five greys on white with their ratio and level.
- The values in the hero come from running the library's own `ratio()` and `level()`: 21.00 AAA, 7.00 AAA, 4.54 AA, 3.03 AA large, 2.32 fail.
- Features are now six cards in a two-column table: ratio, level, CLI, CI exit code, hex input, no dependencies.
- Install, Usage and Levels kept their original text and code blocks.
- I added Tests and Limits sections, and a License and credit section.

**Where the facts came from**
- API behaviour: `src/index.js`, `src/cli.js`, `src/vendor/luminance.js`.
- Node 18 and no dependencies: `package.json`.
- 3 tests, 3 passed: I ran `npm test`.
- The CLI output and exit codes (0 and 2) are from running it.
- `NaN:1  fail` for `red` is from running it.

**Checks**
- `audit.py` reports 0 findings.
- The hero SVG passes `xmllint`.
- I rendered the hero in headless Chrome at 880 px and looked at it. Text is readable and nothing is clipped. At phone width the hero scales down and its small labels get hard to read.
- I could not render the full README. No Markdown renderer is installed and the network was off, so the table cards and the fold behaviour are unchecked.
- I did not verify the npm publication or the package name on the registry.

**Left unchanged**
- The existing logo SVGs.
- The note that large text moves up one level.

**Needs you**
- **Licence:** the repo has no `LICENSE` file and no `license` field in `package.json`, so the README says no licence is stated. Tell me which licence to use.
- **Vendored code credit:** `src/vendor/luminance.js` is adapted from Google's material-color-utilities (Apache-2.0). I credited it in the README. You should check you ship the Apache licence text and notice with the package.
- **npm publish:** I say it is "published as the `contrastkit` npm package", because the old Install section implied it. Please confirm.
- **Input validation:** invalid colour input such as `red` gives `NaN:1  fail` and exit 2 instead of an error message. I listed this under Limits. It is probably worth fixing in the code.
