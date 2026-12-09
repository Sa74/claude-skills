I edited `work/README.md` in place and saved a copy at `outputs/README.md`. No new image assets. `scripts/audit.py README.md` finds 0 issues across its 12 rules.

The README now opens with the one-line description from `pyproject.toml`. Under that comes real stamp output, then your recorded benchmark, then install and usage.

**Changes**

- "The simplest, most beautiful way to timestamp your logs" → replaced with the `pyproject.toml` description, "Prefix every line of a stream with a timestamp." Under it is a real output block from running `stamp/cli.py` on sample log lines.
- "Blazing fast" / "much faster than the alternatives, so you never wait" → replaced with the table from `bench/results.txt` (0.84 s vs awk 1.12 s vs ts 2.31 s, 1M lines). It names the machine (M3 MacBook Air), the date and the command, and links the raw file.
- "used by thousands of teams" → cut. Nothing in the repo backs it up.
- "works everywhere" → narrowed to what is true: Python 3.9 or newer (`requires-python`), standard library only (`cli.py` imports only argparse, sys and datetime).
- "simple setup" → cut. The single `pipx install stamp` line shows it.
- "beautiful output" → replaced with real output blocks for the default mode, `--delta` and `--utc --format`.
- "works with any command that writes lines" → kept as "Works with any command that writes lines to stdout" (`cli.py` reads stdin line by line).
- "Options: `--format`, `--utc`, `--delta`" → replaced with a table of all three flags, using the short forms and help text from `stamp --help`. No facts lost.
- Added a License line (MIT, from `LICENSE` and `pyproject.toml`).

**What was not verified**

- I did not re-run the benchmark. `bench/run.py`, the command named in `results.txt`, is not in the repo. The numbers are shown as recorded, with their machine.
- The `$ tail -f server.log | stamp` lines in the examples show how you would use it. The output under them came from piping sample lines into `python3 -m stamp` (Python 3.9.6, M1 Pro). The README says this.
- I did not check that `stamp` is on PyPI under that name. The `pipx install stamp` line is kept from your original.
- No test results are cited. All 12 tests in `tests/test_cli.py` are `assert True` placeholders, so they prove nothing.

**Needs you**

- Commit `bench/run.py`, or change the command in `bench/results.txt`, so readers can reproduce the benchmark.
- Optional: stamp's stdout is block-buffered when it is piped onward (for example `... | stamp | grep x`), so output can arrive late. You may want to flush per line in `cli.py`. I did not change any code.
