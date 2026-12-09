Polished `work/README.md` in place. I removed one claim that has no source and I need you to confirm it (question 1 below).

```
Audit: clean (it found 2 errors; both are fixed).
Fixed:
  - Broken image: assets/demo.png does not exist. I replaced it with real output
    from `stamp --delta`, captured by running stamp/cli.py on three lines.
  - Broken anchor: #instalation → #installation.
  - Version: 0.4.1 → 0.4.2 (pyproject.toml and CHANGELOG.md both say 0.4.2).
  - Licence: Apache-2.0 → MIT (LICENSE and pyproject.toml both say MIT).
  - Removed "Used by 5,000 developers". Nothing in the repo backs this number.
  - Benchmark line now names the machine from bench/results.txt (M3 MacBook Air).
Left for you:
  1. "Used by 5,000 developers": where does this number come from? I'll add it
     back with its source if you have one (PyPI download stats, for example).
  2. `pipx install stamp`: is this package published on PyPI under the name
     `stamp`? Nothing in the repo shows that it is. If it isn't, the install
     line won't work.
  3. bench/results.txt says it came from `python3 bench/run.py`, but that
     script isn't in the repo. Nobody can reproduce the 0.84 s figure until
     it's added. I kept the number because it does have a source file.
  4. Optional: if you want an image back at the top, record a real terminal
     capture at assets/demo.png. The text output does the same job for now.
Rendered: not rendered. There is no GFM renderer here and no network access,
  so I checked light and dark by reading the file instead. The README now
  has no images; the existing assets/logo.svg was not used and was not changed.
```

Not verified: I did not run the benchmark, and I did not run the tests.
Also, tests/test_cli.py has 12 tests that are all `assert True`, so they
check nothing. The README makes no claim about tests, so I changed nothing
there.

I left the bench comparison against `ts` and `awk` out of the README. If you
want it in, it's measured and has a source, but question 3 applies.
