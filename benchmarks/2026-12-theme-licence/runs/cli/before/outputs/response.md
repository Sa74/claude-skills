I rebuilt `work/README.md` in place. `scripts/audit.py` reports 0 findings. I rendered the two new images in headless Chrome and looked at them. I did not render the full README page at desktop and phone width.

**What it shows now**
- **First screen:** the logo, a one-line description and a flat badge row (Python 3.9+, version 0.4.2, MIT). Under them is a terminal image of stamp running on piped lines, in default, `--delta` and `--utc -f` modes.
- **Features:** cards for clock time, UTC and delta mode. The `--help` text is folded.
- **Performance:** a bar chart drawn from `bench/results.txt`. The wording "stamp is fast" is gone.
- **Tests and Limits:** a one-line result for tests, then a short table of limits.
- **Removed:** the repeated install blocks, the repeated licence and version lines, and the filler prose. The install command, usage text, options, benchmark numbers, changelog and contributing note are all kept.

**Where the facts came from**
- The terminal image uses output from my own runs of `python3 -m stamp`. The `--delta` values are the measured output with sleeps of 0.5 s and 1.2 s. The clock times are from my run.
- Version, Python requirement and licence come from `pyproject.toml` and `LICENSE`.
- The benchmark numbers (0.84 s, 1.12 s, 2.31 s) come from `bench/results.txt`.

**Not verified**
- **Benchmark:** `bench/run.py`, the script the results file names, is not in the repo, so I could not reproduce it. `ts` is not installed here either. The README says so.
- **Tests:** pytest is not installed, so I did not run the tests. The 12 tests in `tests/test_cli.py` each only `assert True`, so they test nothing. The README says this.
- **Install:** I did not check that `pipx install stamp` works, because no package index was reachable. I kept the command as the original had it.
- **Buffering:** `stamp` does not flush after each line, so when its output is piped on, lines can arrive in batches. I read this in the code and listed it under Limits.

**Needs you**
- Add `bench/run.py`, or tell me where it lives, so the benchmark can be repeated.
- Replace the placeholder tests with real ones, or tell me if I should write them.
- Confirm whether `stamp` is published on PyPI. If it isn't, the install line needs changing.

**New files**
- `work/docs/images/stamp-demo.svg`
- `work/docs/images/benchmark.svg`

I left `assets/logo.svg` untouched.
