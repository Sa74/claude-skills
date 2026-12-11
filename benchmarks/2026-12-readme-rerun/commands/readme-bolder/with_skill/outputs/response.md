I rewrote `work/README.md` so it shows stamp running instead of describing it. `scripts/audit.py` reports 0 findings. I did not run the benchmark or the tests.

**Changes**
- "The simplest, most beautiful way to timestamp your logs" → cut. The one-line description is now the one in `pyproject.toml`: "Prefix every line of a stream with a timestamp."
- "Blazing fast, works everywhere" → cut. The README now shows the recorded benchmark (M3 MacBook Air, 2026-11-21, command `python3 bench/run.py --lines 1000000`) as a table: stamp 0.84 s, awk 1.12 s, ts 2.31 s. It links `bench/results.txt`. "Works everywhere" became "Requires Python 3.9 or newer" (from `pyproject.toml`).
- "Used by thousands of teams" → cut. Nothing in the repo supports it.
- "Simple setup" → cut. The install block is kept as it was.
- "Beautiful output" → real output blocks I captured by running `python3 -m stamp`, placed right under the description. They show default, `--delta`, and `--utc` with `--format`. Timestamps are from that run.
- "Much faster than the alternatives" → replaced by the measured table above, which shows it against `ts` and `awk` only.
- "Works with any command that writes lines" → kept. The code reads stdin line by line.
- "Options: `--format`, `--utc`, `--delta`" → an options table with short flags and effects, taken from `cli.py`.
- Added a row of three flat badges (MIT, Python 3.9+, version 0.4.2), all from `pyproject.toml`.
- Added a Limits section and a License line.
  - Limits says `bench/run.py` is not in the repo, so the speed table cannot be reproduced from a clone.
  - Limits also says the 12 tests only `assert True`.
  - The License line points to the existing `LICENSE`.

**Not verified**
- The benchmark numbers are copied from `bench/results.txt`. `bench/run.py` doesn't exist, so I couldn't re-run them.
- The tests were not run. They assert nothing.
- `pipx install stamp` was not tried, since I had no network. Your README already had that line.
- I ran the captures on Python 3.9.6.

**Needs you**
- Add `bench/run.py`, or drop the speed table.
- Replace the placeholder tests with real ones. Until then I can't say the tests prove anything.
- Say whether "thousands of teams" has a source. If it does, the line can go back in with the source.
