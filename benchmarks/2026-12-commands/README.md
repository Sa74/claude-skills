# Per-command benchmark, December 2026

One task per command. Each runs twice in a fresh agent: once with the skill and the command (`/break pitch …`), once with the same request in plain words and no skill. `tasks.json` holds both messages, `inputs/` the files each task starts from, `runs/` every output with its grading and timing.

```bash
python3 grade.py              # grades runs/
python3 grade.py break-style  # one task
```

Graders were written before the runs. Fixes made after the first grading are commented in `grade.py` with their date and applied to both configurations.

So far: `break` (diagnose, pitch, escalate, style, check, and `build` on three subjects: the movie app, a support team's Q3 recap and a made-up bee study) and `apple` (init, structure, test, modernize, audit, harden, ship; review, build and shape are in `../2026-12`) `l10n` (init, glossary check, glossary add, audit) and `readme` (init, svg, distill, bolder, polish). The apple graders run `swift`, so they need Xcode or a Swift toolchain.

## break, run again on 9 December

The first break pages passed their checks and still looked like templates: a phone mockup, rows of beige boxes, and a movie site with no posters although the repo's test data has 120 poster paths. The skill was changed, then every break task was run again with and without it. The app has no product name of its own, so break-app was given one, Ringside, and asked to credit TMDB, its data source:

- `scripts/shot.py` renders the page in a headless browser, and the run must look at the screenshot before it ships.
- Before any concept, the run finds the subject's key image (a poster, a face, a product screen) and searches every file the source comes with for it.
- `scripts/audit.py` fails three or more sibling boxes of the same shape, more than one rebuilt product region, and an invented number; it reads a whole source folder.
- A concept whose one-line retelling only describes the subject ("the site is the app") is dropped.

That round's movie page put two posters head to head. The app has no such feature, and the page's words said less than the plain page's. So the skill was changed again, and the app, recap and study tasks (and the lean About page) were run once more:

- Every page must give, in its first ten seconds, both something fresh built from the subject's key image and a true sense of what the subject does for the visitor. A layout that implies a feature or result the subject lacks fails.
- Words are held to the same bar as visuals: the text alone must say what the subject is and what it does for the reader at least as well as the plain page.
- `grade.py` gained three checks on break-app for both configurations: the words name trending, search and trailers; no developer terms; the TMDB credit is present.

| Task | With | Without |
|---|---|---|
| break-diagnose | 6/6 | 5/6 |
| break-pitch | 8/8 | 6/8 |
| break-escalate | 8/8 | 3/8 |
| break-style | 6/8 | 4/8 |
| break-check | 8/8 | 8/8 |
| break-app | 12/12 | 8/12 |
| break-recap | 7/8 | 7/8 |
| break-study | 7/8 | 4/8 |

What the skill still misses: the flipbook shows "34" without saying what it means and does not ask whether the style is right; the recap puts its lower figures in stacked boxes; the bee page shows its homing rates only after you release the bees. Both recap pages fail "invents no numbers" on a "100" the grader misreads (a CSS value, and "18 of every 100"). Copy was compared by reading: the plain recap and About pages each have the single best line of their pair. With the skill a task took about 92k tokens and 89 s on average, without it about 76k and 34 s. Two grader fixes, applied to both configurations: `<p` no longer matches SVG `<path>`, and short labels in scripts (`~11,000`, `Age 34`) count as page text.

**Grader fix, 12 December (`readme-svg`, both configurations).** The light-and-dark check accepted only a theme switch (`prefers-color-scheme`, `currentColor` or a `<picture>` pair). A chart in one mid-grey that reads on both GitHub backgrounds failed it. It now also passes fixed colours when every text colour reaches 3:1 contrast on both `#ffffff` and `#0d1117`. Re-graded: `svg` with the skill 6/7 to 7/7 (lowest text contrast 4.2:1); without it 7/7, unchanged. The light-only first-round chart (`with_skill-v1`) still fails it, at 1.1:1.

**Second grader fix, 12 December (`readme-svg`, both configurations).** After the readme skill's theme rule, a theme switch no longer passes: a `<picture>` dark source or `prefers-color-scheme` inside the SVG follows the reader's system, not their GitHub theme, and breaks when the two differ. The check now uses the readme audit's own test (`readme-theme-contrast`): an opaque background, or every colour at 3:1 on both backgrounds. Re-graded: with the skill 7/7, unchanged; without it 7/7 to 6/7 (it switches with `prefers-color-scheme`).
