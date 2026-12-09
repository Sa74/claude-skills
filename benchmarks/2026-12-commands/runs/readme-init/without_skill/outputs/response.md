I read every file in `work/` and ran the CLI locally (`python3 -m stamp`, with `-d`, `-u -f`, and `--help`). Below are the facts the README can use, the claims in the current README that don't hold up, and the questions I need you to answer before I draft anything.

## Facts and where each comes from

| Fact | Value | Source |
|---|---|---|
| Name | `stamp` | `pyproject.toml` `[project] name` |
| Version | 0.4.2 (released 2026-11-20) | `pyproject.toml`, `CHANGELOG.md` |
| One-line description | "Prefix every line of a stream with a timestamp." | `pyproject.toml`, `stamp/cli.py` argparse description |
| Python | 3.9 or newer | `pyproject.toml` `requires-python = ">=3.9"` |
| Runtime dependencies | None. Standard library only (`argparse`, `sys`, `datetime`) | `stamp/cli.py`, no `dependencies` in `pyproject.toml` |
| Entry points | `stamp` console script (`stamp.cli:main`). `python -m stamp` also works | `pyproject.toml` `[project.scripts]`, `stamp/__main__.py` (I ran it) |
| Licence | MIT, "Copyright (c) 2026 Stamp contributors" | `LICENSE`, `pyproject.toml` |
| Flags | `-f/--format` (strftime, default `%H:%M:%S`), `-u/--utc`, `-d/--delta` (seconds since the previous line) | `stamp/cli.py`, confirmed with `--help` |
| Output shape | `[06:33:24] line`. Delta mode prints `[+0.000] line`, with 3 decimal places and 0.000 on the first line | `stamp/cli.py`, confirmed by running it |
| Release history | 0.1.0 2026-03-02 first release · 0.3.0 2026-06-30 `--utc` · 0.4.0 2026-09-14 `--delta` · 0.4.2 2026-11-20 fixed a negative first value in `--delta` | `CHANGELOG.md` |
| Benchmark | 1,000,000 lines of 80 chars piped from a file, M3 MacBook Air, 2026-11-21: stamp 0.4.2 **0.84 s**, `ts` (moreutils) **2.31 s**, awk strftime **1.12 s** | `bench/results.txt` |
| Derived from the benchmark | About 2.75x faster than `ts` (2.31 / 0.84) and about 1.33x faster than awk (1.12 / 0.84) | my arithmetic on `bench/results.txt` |
| Test count | **12** tests (`test_case_0` to `test_case_11`) | `tests/test_cli.py` |

## Problems with the current README's claims

1. **"Trusted by 100+ tests" is false.** There are 12 tests, and every one is `assert True`. None of them imports or exercises `stamp`. The README shouldn't cite a test count at all until real tests exist. (I couldn't run pytest because it isn't installed here, but you can see this just by reading the file.)
2. **"Blazing fast" has no reproducible source.** `bench/results.txt` says the numbers came from `python3 bench/run.py --lines 1000000`, but `bench/run.py` isn't in the repo. The file also records one run on one machine, with no repeat count or variance and no versions for `ts` or awk. I can quote the figures with their conditions attached, but I won't call it "blazing fast" unless you're comfortable with that.
3. **The install commands aren't backed by anything in the repo.**
   - `pipx install stamp`: there's no publishing config or CI, and nothing in the repo shows that `stamp` on PyPI is this project. It's a short, generic name that may belong to someone else. I can't check without network access.
   - `brew install stamp`: there's no formula, no tap, and no mention of Homebrew anywhere else in the repo.
   - What I can verify: installing from a local checkout (`pipx install .` / `pip install .`) and `python -m stamp` from the source tree. One caveat: `pyproject.toml` has no `[build-system]` table, so pip falls back to legacy setuptools behaviour. It works, but it's worth adding.
4. **"Any stream" glosses over a buffering issue.** `cli.py` never flushes stdout. When `stamp` writes to a terminal, each line appears immediately. When it writes into another pipe (for example `tail -f log | stamp | grep x`), output is block-buffered and arrives in bursts. The timestamp still shows when stamp *read* the line, so the stamps are accurate, but a user watching live output will see lines arrive late. The README's own example (`tail -f server.log | stamp`) writes to a terminal, so it is fine.
5. **Smaller details the README should get right:**
   - `--format` is ignored in `--delta` mode.
   - The default format has no date and no sub-second precision.
   - `--utc` doesn't add a "Z" or offset by itself. You have to put it in the format.

## What I plan to leave alone unless you say otherwise

- `assets/logo.svg` and the centred logo header (64 px). I'll keep them as they are.
- `LICENSE`, `CHANGELOG.md`, `pyproject.toml`, the code and the tests. A README task shouldn't edit any of these. That includes not "fixing" the test count by touching the tests.
- The numbers in `bench/results.txt`. I'll quote them exactly as recorded, with the machine, date and input size next to them, and I won't round them or restate them as rates.
- The example `tail -f server.log | stamp`. It's accurate, so it stays.

Separately, outside the README: `LICENSE` contains only the title and copyright line. The MIT permission and warranty text is missing, so the licence is incomplete as written. I haven't touched it. Tell me if you want it fixed separately.

## Questions for you

1. **Install methods:** Is `stamp` on PyPI actually yours (published under that exact name)? Is there a Homebrew formula or tap, and if so, what's the exact command? If neither exists yet, should the README show only install-from-source (with the repo URL), or list them as "coming soon"? I'd rather show only what works today.
2. **Benchmark:** Where is `bench/run.py`? Can you add it so the numbers are reproducible? Until it exists, do you want the benchmark in the README at all, or only with its conditions stated as I described?
3. **Tagline:** Can I drop "Blazing fast" and "Trusted by 100+ tests"? My suggestion is to lead with the description from `pyproject.toml` and let the measured comparison with `ts` speak for itself.
4. **Missing basics:** What's the repository URL, and who should be credited (a person, or "Stamp contributors" as in `LICENSE`)? Is there a contributing or issues policy to link to?
5. **Buffering:** Should the README document the pipe-buffering behaviour as a known limitation, or do you plan to add a flush (or a `--line-buffered` flag) first, so the README describes the fixed behaviour?

I'll hold off on drafting until you answer these, starting with question 1. The install section and the tagline both depend on it.
