I rewrote the README with the evidence the project actually has, and cut the claims it can't back up. It's at `outputs/README.md`. `work/README.md` is unchanged.

**What changed**

- **Real output up front.** Each example shows what stamp actually printed when I ran it on sample lines: the plain clock, `--delta` and `--utc --format`. A reader sees `[06:33:18] GET /health 200` before reading any prose.
- **"Blazing fast" is now a number.** It's a table built from `bench/results.txt`: stamp 0.84 s, awk 1.12 s, `ts` 2.31 s for 1M lines on an M3 Air. The README links to the raw file.
- **"Works everywhere" is now specific.** It says Python 3.9+ (from `pyproject.toml`), standard library only, and that any command writing to stdin works.
- **Options table** taken from `cli.py`, including the short flags `-f`, `-u` and `-d`, which the old README left out.
- **Release history:** four releases since March 2026, from `CHANGELOG.md`.
- **One honest note:** the timestamp is when stamp reads the line, not when the source wrote it.

**What I removed and why**

- **"Used by thousands of teams."** Nothing in the repo supports it. If you have real numbers (PyPI downloads, GitHub stars, named users), send them and I'll add them. Otherwise leave it out.
- **"Simplest, most beautiful."** It's pure opinion. The output sample now shows it instead.

**Problems you should fix before leaning on this evidence**

1. **The benchmark can't be reproduced.** `bench/results.txt` says `python3 bench/run.py`, but `bench/run.py` isn't in the repo. Anyone who checks will find the speed claim unsupported. Either commit the script or drop the command line from the results file. I kept the numbers because you recorded them, but I couldn't re-run them.
2. **The tests are placeholders.** All 12 tests in `tests/test_cli.py` are `assert True`. That's why I didn't add a tests or coverage badge: it would be false evidence.
3. **Output buffering.** `cli.py` writes with `sys.stdout.write` and never flushes. When stamp's output goes into another pipe or a file (`... | stamp | grep x`), Python buffers it in blocks, so lines can show up late. That hurts the `tail -f` use case the README leads with. I didn't change the code; the fix is `flush=True` / `sys.stdout.flush()` per line, or a `--line-buffered` flag. Measure it against the benchmark first.

The README points to `assets/logo.svg`, `bench/results.txt` and `CHANGELOG.md` by relative path, so it's written to replace `work/README.md` at the repo root.
