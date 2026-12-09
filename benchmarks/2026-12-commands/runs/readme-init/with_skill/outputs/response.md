I wrote the fact sheet to `work/.skill-context/readme.md`, with a copy at `outputs/readme-facts.md`. I read every file in `work/` once and ran the CLI here (`python3 -m stamp`, Python 3.9.6) to capture its real `--help` and output. I did not change the existing README.

**What's verified**
- stamp is a Python CLI: "Prefix every line of a stream with a timestamp." Version 0.4.2 (pyproject.toml and CHANGELOG.md), needs Python >=3.9, MIT licence.
- It has three options: `-f/--format` (default `%H:%M:%S`), `-u/--utc` and `-d/--delta`. The `--help` text and sample output are in the fact sheet, word for word.
- Do not touch: `assets/logo.svg` and the `tail -f server.log | stamp` example.

**Two claims in the current README are wrong or unsupported**
- **"Trusted by 100+ tests"** is false. `tests/test_cli.py` has 12 tests, and every one of them is `assert True`, so they test nothing.
- **"Blazing fast"** rests on a single run in `bench/results.txt` (0.84 s, against 2.31 s for `ts` and 1.12 s for awk, on an M3 Air). The script that file names, `bench/run.py`, isn't in the repo, so nobody can repeat the result. I didn't re-run it either.

**Questions (each has a proposed answer, so you can just say yes)**
1. **`pipx install stamp`: is it on PyPI under that name?** Proposed: unless you confirm it, the README uses `pipx install git+<repo-url>` or `pip install .` from source.
2. **`brew install stamp`: is there a formula or tap?** There's nothing in the repo. Proposed: drop it until a tap exists.
3. **Benchmark: will you commit `bench/run.py` and the exact `ts`/awk commands?** Proposed: if yes, keep the three-row table with its machine and date. If not, remove "blazing fast" and the table.
4. **Tests: remove the "100+ tests" line?** Proposed: yes. Mention tests only once they actually check the CLI.
5. **Audience and status: is it for developers who tail logs and want a lighter `ts`, and is the repo public and open to contributions?** Proposed: yes to both. I'd add a short "Contributing" line under the MIT licence.

**Next step**
A README already exists, so the next command is `/readme critique work/README.md`. Once you've answered the questions above, use `/readme write work/` instead to rebuild it.
