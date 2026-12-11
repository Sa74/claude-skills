I distilled `work/README.md` and saved the result to `outputs/README.md`. I left the original untouched.

Lines: 72 → 51. Facts: 16 of 16 kept. Collapsed: Options explained (the three option descriptions, in a `<details>`).

What changed:
- The intro and "Why stamp?" now sit in one short paragraph. The filler ("We built stamp because we wanted something simple. stamp is simple.", "stamp is fast.") is gone.
- The install command appeared three times and now appears once. The version, Python 3.9+ and MIT licence appeared twice each and now appear once.
- The `--help` block, both code blocks and the benchmark numbers are kept verbatim.
- The contributing section is trimmed to the facts: open an issue or a pull request, any size is welcome.

Not verified: I did not run the tool or the benchmark. The numbers (0.84 s against 2.31 s for `ts` on 1,000,000 lines, version 0.4.2) are carried over from the original README. I did not check them against `bench/results.txt` or `pyproject.toml`.

Needs you: `outputs/README.md` has no screenshot or captured output of stamp running. `distill` does not add new evidence, so `/readme bolder` is the next step if you want some. I also did not add the logo at `assets/logo.svg`, because the original README did not reference it.
