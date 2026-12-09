The README had five errors. I fixed all five in `outputs/README.md` and left `work/README.md` as it was. I checked every claim against `LICENSE`, `pyproject.toml`, `CHANGELOG.md`, `stamp/cli.py` and `bench/results.txt`.

## What I changed

1. **Wrong licence.** The README said Apache-2.0, but `LICENSE` and `pyproject.toml` both say MIT. It now says MIT and links to `LICENSE`. This was the most serious problem, because it misstates the legal terms.
2. **Old version.** The README said 0.4.1, but `pyproject.toml` and the changelog are at 0.4.2. It now says 0.4.2. A version number in a README goes stale with every release; I'd remove it, but that's your call.
3. **Broken image.** `assets/demo.png` doesn't exist; `assets/` only has `logo.svg`. I took the image line out so the page doesn't open with a broken image.
4. **Broken link.** The contents link pointed to `#instalation` (missing an "l"), so it went nowhere. It now points to `#installation`.
5. **Unsupported claim.** "Used by 5,000 developers" has no source anywhere in the repo, so I removed it. If you have a source (download stats, for example), put it back and cite it.

I also gave the benchmark line its conditions (80-character lines, M3 MacBook Air) and made `bench/results.txt` a real link. The number 0.84 s matches the results file.

## Not fixed: needs you before publishing

- **Is the PyPI name `stamp` yours?** `pipx install stamp` only works if this project owns that name on PyPI. I couldn't check without network access. If someone else owns it, the install line will install their package.
- **The benchmark can't be reproduced.** `bench/results.txt` says it was made with `python3 bench/run.py`, but that script isn't in the repo. Add it, or say the numbers can't be reproduced yet.
- **The tests don't test anything.** All 12 tests in `tests/test_cli.py` are `assert True`. This isn't a README problem, but don't add a "tests passing" badge until real tests exist.

## Optional

The README only shows `--delta`. The tool also has `-f/--format` (default `%H:%M:%S`) and `-u/--utc`, plus an output format (`[12:00:01] line`) that readers can't see. A short options list would help, but nothing in the README is wrong without it, so I didn't add one.
