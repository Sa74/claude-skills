# README facts: stamp
Updated: 2026-12-09

## Project
Type: CLI (Python, console script `stamp` -> `stamp.cli:main`)
Audience: developers and ops people who tail logs or pipe command output and want to decide in ten seconds whether `stamp` is a drop-in replacement for `ts` (moreutils) or an awk one-liner. (Proposed; confirm.)
One line: "Prefix every line of a stream with a timestamp." (pyproject.toml `description`, argparse description in stamp/cli.py)

## Numbers (each appears ONCE in the README)
- 0.4.2 current version — source: pyproject.toml `version`; CHANGELOG.md top entry (2026-11-20)
- Python >=3.9 required — source: pyproject.toml `requires-python`
- MIT licence — source: LICENSE, pyproject.toml `license`
- 3 options: `-f/--format` (default `%H:%M:%S`), `-u/--utc`, `-d/--delta` — source: stamp/cli.py, `python3 -m stamp --help`
- Release dates: 0.1.0 2026-03-02, 0.3.0 2026-06-30 (`--utc`), 0.4.0 2026-09-14 (`--delta`), 0.4.2 2026-11-20 (fix negative first `--delta` value) — source: CHANGELOG.md
- Benchmark, 1,000,000 lines x 80 chars piped from a file, M3 MacBook Air, 2026-11-21: stamp 0.4.2 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s — source: bench/results.txt. NOT re-run here; see Confirm (the script it names is missing).
- 12 tests in tests/test_cli.py — source: `grep -c '^def test_' tests/test_cli.py`. All 12 are `assert True` placeholders, so they test nothing. Not a number to publish.

## Do not touch
- assets/logo.svg (64x64 blue rounded square with "[t]") — brand asset; keep file and its `<img>` as is.
- `tail -f server.log | stamp` usage block in the current README — keep verbatim (verified against the CLI's behaviour).
- `--help` output below — keep verbatim if quoted.

```
usage: stamp [-h] [-f FORMAT] [-u] [-d]

Prefix every line of a stream with a timestamp.

optional arguments:
  -h, --help            show this help message and exit
  -f FORMAT, --format FORMAT
                        strftime format (default: %H:%M:%S)
  -u, --utc             use UTC instead of local time
  -d, --delta           print seconds since the previous line instead
```
(Captured with Python 3.9.6; Python 3.10+ prints "options:" instead of "optional arguments:".)

## Install
- pipx: `pipx install stamp` — listed in current README; PyPI publication not verified (no network, no publish config in repo). See Confirm.
- Homebrew: `brew install stamp` — listed in current README; no formula or tap anywhere in the repo. See Confirm.
- From source (verified to run here): `python3 -m stamp` from the repo root; `pip install .` would install the `stamp` script per `[project.scripts]` (not run: pyproject.toml has no `[build-system]` table, so pip falls back to the setuptools default).

## Evidence
- Real terminal output, captured 2026-12-09 from this repo (`python3 -m stamp`):
  ```
  $ printf 'GET /health 200\nGET /api/users 200\n' | stamp
  [06:33:23] GET /health 200
  [06:33:23] GET /api/users 200

  $ printf 'a\nb\n' | stamp -d
  [+0.000] a
  [+0.000] b

  $ printf 'a\n' | stamp -u -f '%Y-%m-%dT%H:%M:%SZ'
  [2026-12-09T05:33:23Z] a
  ```
  Re-capture with real delays (e.g. `(echo start; sleep 1; echo done) | stamp -d`) for a more telling `--delta` example.
- Benchmark table from bench/results.txt — usable only once the benchmark is reproducible (see Confirm).
- No screenshots or recordings exist; a CLI does not need one — real output in a code block is the evidence.
- No CI config in the repo, so no CI badge is available.

## Confirm with the user
- "Blazing fast" (current README) — only backed by one benchmark run whose script `bench/run.py` is not in the repo. Either commit the script or drop the speed claim.
- "Trusted by 100+ tests" (current README) — false: tests/test_cli.py has 12 tests and every one is `assert True`. Remove the claim.
- `pipx install stamp` — is the package actually published on PyPI under the name `stamp`? (The name may already belong to another project.)
- `brew install stamp` — is there a Homebrew formula or tap? Nothing in the repo shows one.
- Comparison against `ts (moreutils)` and `awk strftime` — were those versions and exact commands recorded? Needed if the table is published.
- Open source / contribution status — LICENSE says MIT with "Stamp contributors"; is the repo public and accepting contributions?
