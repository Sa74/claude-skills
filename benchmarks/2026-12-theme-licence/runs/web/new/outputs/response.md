I rebuilt `work/README.md` in place. It now opens with the real CLI output as a picture, and the audit script reports no errors.

**What it shows**
- **Top of the page:** the title, a one-line description, a row of fact badges (Node 18+, JavaScript ESM, 0 dependencies, WCAG 2.1) and a terminal-style image of five colour pairs with their ratio, level and result.
- **Hero numbers:** I ran the CLI for those five pairs and drew the image from the values it printed.
- **Sections:** Features (four cards), Install, Usage, a Levels scale chart, Tests, Limits and Licence.
- **Levels:** the old threshold table is kept, folded under the chart.
- **Kept from the old README:** every code block, the exit-code note and the large-text rule.

**Where the facts came from**
- The ratios, levels and exit codes 0, 1 and 2 come from running `src/cli.js`.
- Node 18+ and the author come from `package.json`.
- The vendor credit comes from the header of `src/vendor/luminance.js`.
- Tests: I ran `node --test` on Node 25.6.1 and 3 of 3 passed.
- The Limits rows come from the code and runs: no input validation (`NaN:1  fail`, exit 2), hex only, and an 8-digit hex read as its first six digits.

**What changed**
- **New files:** `assets/hero-cli.svg`, `assets/levels-scale.svg` and `assets/logo-card.svg`.
- **Logo swap:** the old logo files both vanished on one GitHub theme (1.0:1 contrast), so the README now uses `logo-card.svg`, which has its own opaque background. `logo-light.svg` and `logo-dark.svg` are untouched on disk but no longer referenced. Say if you want them back.
- **`<picture>` removed:** the dark/light `<picture>` wrapper is gone because it follows the system theme, not GitHub's.

**How I checked it**
There was no Markdown renderer offline, so I rendered the README with a small converter and screenshotted it in headless Chrome at about 900 px and at phone width. After the first look I redrew both images narrower (560 px) so the text stays readable on a phone. The converter is not GitHub's renderer, so exact spacing may differ slightly.

**Not verified**
- I did not confirm that `contrastkit` is published on npm. The README says it is installable from npm because the old README used `npm install contrastkit`.
- The CLI has no tests, and the README says so.

**Needs you**
- **Licence:** the repo has no LICENSE file and `package.json` has no `license` field. The Licence section says reuse terms are not stated and credits the vendored code (Google, Apache 2.0). Please choose a licence: MIT is the lightest, and Apache 2.0 fits better because you vendor Apache code. I did not create one.
- **Creator line:** "Created by Mira Okafor", linked to `mira.example.org`, is taken from `package.json`. Confirm it, since the URL looks like a placeholder.
