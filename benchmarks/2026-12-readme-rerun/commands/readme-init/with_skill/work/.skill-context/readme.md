# README facts: stamp
Updated: 2026-12-11

## Project
Type: CLI
Audience: developers and ops people who pipe logs/streams and decide whether to install it
One line: Prefix every line of a stream with a timestamp. (pyproject.toml description; stamp/cli.py docstring)

## Numbers (each appears ONCE in the README)
- 0.4.2 version, 2026-11-20 — source: pyproject.toml, CHANGELOG.md
- Python >=3.9 — source: pyproject.toml `requires-python`
- 0.84 s for 1,000,000 lines x 80 chars (stamp 0.4.2), vs ts (moreutils) 2.31 s, awk strftime 1.12 s — source: bench/results.txt (M3 MacBook Air, 2026-11-21, command `python3 bench/run.py --lines 1000000`). bench/run.py is NOT in the repo, so this was not re-run.
- Default time format %H:%M:%S — source: stamp/cli.py

## Do not touch
- assets/logo.svg — existing brand asset
- `--help` output below, keep verbatim (captured by running `python3 -m stamp --help`; note the "optional arguments:" heading is Python 3.9 argparse, newer Pythons print "options:"):
  -f/--format FORMAT  strftime format (default: %H:%M:%S)
  -u/--utc            use UTC instead of local time
  -d/--delta          print seconds since the previous line instead
- Existing README code blocks (`pipx install stamp`, `brew install stamp`, `tail -f server.log | stamp`) and logo line

## Install
- pipx: `pipx install stamp` (from existing README; unverified, no PyPI evidence in repo)
- Homebrew: `brew install stamp` (from existing README; unverified, no formula/tap in repo)
- From source: pyproject.toml defines console script `stamp = stamp.cli:main`; `python3 -m stamp` works (run here)

## Evidence
- Real output: `printf 'a\nb\n' | python3 -m stamp -d` printed `[+0.000] a` / `[+0.000] b` (run here). Default and `--utc` output are also capturable; output form is `[<prefix>] <line>`.
- `--help` captured (above).
- Benchmark table from bench/results.txt (sourced, not reproducible from repo).
- No screenshots needed (CLI); no CI config, no docs folder, no git tags in the folder.

## Confirm with the user
- "Blazing fast" (README) — no basis beyond bench/results.txt; drop the phrase, state the measured number instead.
- "Trusted by 100+ tests" (README) — tests/test_cli.py has 12 functions, all `assert True`; they test nothing. Claim is unsupported and misleading; remove.
- `pipx install stamp` / `brew install stamp` — is stamp published to PyPI and a Homebrew tap/core? Nothing in the repo shows it.
- bench/run.py — missing from the repo; is the benchmark reproducible, and should the script be added or the numbers kept as "measured by author"?
- Name clash risk: is `stamp` the real PyPI name? Unverified.
- License MIT, "Stamp contributors" — LICENSE has only a header line, no full MIT text. Is the full text intended? pyproject says MIT.
- Open source? Only the LICENSE file says MIT; no repo URL, no issue tracker URL anywhere. Provide repo URL.
- Delta mode edge: the CHANGELOG 0.4.2 says the negative first value was fixed; first line prints +0.000 (confirmed in code).
- `--utc` combined with default format prints UTC time without a zone marker; fine to document as is?
- Stdout is not flushed per line (sys.stdout.write, no flush): in `tail -f server.log | stamp | grep ...` output may be block-buffered when piped. Real limit a reader hits; verify before stating in Limits.
