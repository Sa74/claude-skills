I wrote the fact sheet to `work/.skill-context/readme.md`. I did not touch the README, the logo or any code.

**What it holds**
- Project: a CLI that prefixes every line of a stream with a timestamp, version 0.4.2, Python 3.9 or newer, MIT.
- Numbers, each with its source: the benchmark in `bench/results.txt` (stamp 0.84 s, ts 2.31 s, awk 1.12 s for 1,000,000 lines on an M3 MacBook Air).
- Do not touch: `assets/logo.svg`, the `--help` output (I captured it by running `python3 -m stamp --help`) and the README's existing code blocks.
- Evidence I ran: `--help`, and `printf 'a\nb\n' | python3 -m stamp -d`, which printed `[+0.000] a` and `[+0.000] b`.

**Problems in the current README**
- "Trusted by 100+ tests" is false in substance. `tests/test_cli.py` has 12 functions and every one is `assert True`.
- "Blazing fast" has no support beyond one benchmark file. I'd replace it with the measured number.
- `pipx install stamp` and `brew install stamp` have no evidence in the repo.
- `bench/run.py` is missing, so the benchmark cannot be reproduced. I did not re-run it.

**Questions (my proposed answer in brackets)**
1. Is `stamp` published on PyPI and in Homebrew (core or a tap)? [Keep pipx if yes. Drop the brew line unless you give me the tap.]
2. What is the repo URL, and is the project open source? [Yes, MIT, since the LICENSE file says so. I need the URL for the badges and the clone steps.]
3. Do you want the benchmark in the README, and should `bench/run.py` be added to the repo? [Show it labelled "measured by the author on an M3 MacBook Air, 2026-11-21". Add the script or drop the claim before publishing.]
4. Should the placeholder tests be replaced with real ones, or just not mentioned? [Don't mention them. Report the gap to you.]
5. Is the full MIT text meant to be in `LICENSE`? It has only the header line. [Yes, add it.]

**Not verified**
- The install commands.
- The benchmark numbers.
- Whether output is block-buffered when stamp sits in the middle of a pipe, since the code doesn't flush per line. If it is, that belongs in Limits.
- Tests were not run. They assert nothing.

Next step: answer the questions above, then run `/readme write` (a README exists, so `write` rebuilds it).
