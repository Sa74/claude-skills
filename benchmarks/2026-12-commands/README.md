# Per-command benchmark, December 2026

One task per command. Each runs twice in a fresh agent: once with the skill and the command (`/break pitch …`), once with the same request in plain words and no skill. `tasks.json` holds both messages, `inputs/` the files each task starts from, `runs/` every output with its grading and timing.

```bash
python3 grade.py              # grades runs/
python3 grade.py break-style  # one task
```

Graders were written before the runs. Fixes made after the first grading are commented in `grade.py` with their date and applied to both configurations.

So far: `break` (diagnose, pitch, escalate, style, check; `build` is graded separately on the movie site) and `apple` (init, structure, test, modernize, audit, harden, ship; review, build and shape are in `../2026-12`) `l10n` (init, glossary check, glossary add, audit) and `readme` (init, svg, distill, bolder, polish). The apple graders run `swift`, so they need Xcode or a Swift toolchain.
