I added a bar chart of the benchmark to `work/README.md`, under "Speed".

**Files**
- `work/assets/bench.svg` (new). `assets/logo.svg` is untouched.
- `work/README.md`: one image line added below the existing Speed sentence. Nothing else changed.

**Embed**
```markdown
![Bar chart: timestamping 1,000,000 lines took 0.84 s with stamp 0.4.2, 1.12 s with awk strftime and 2.31 s with ts (moreutils), on an M3 MacBook Air](assets/bench.svg)
```

**What it shows:** three horizontal bars sorted fastest first: stamp 0.4.2 at 0.84 s (blue), awk strftime at 1.12 s and ts (moreutils) at 2.31 s (grey). Bar lengths are to scale and start at zero. A footer gives the setup (80-character lines piped from a file, M3 MacBook Air, 2026-11-21) and the source file. It uses the system font, a mid-grey text colour that reads on both GitHub themes, and the logo's blue for stamp. It doesn't move.

source: `work/bench/results.txt`, xmllint ok, rendered light and dark (headless Chrome on `#ffffff` and `#0d1117`; every label is readable and nothing is clipped or overlapping). `scripts/audit.py README.md`: 0 findings.

**Not verified**
- I didn't re-run the benchmark. The numbers are copied from `results.txt` as written.
- `results.txt` says it was made with `python3 bench/run.py --lines 1000000`, but `bench/run.py` isn't in the repo. Nobody can reproduce the numbers until that script is committed.

**Needs you**
- Commit `bench/run.py`, or change the command line in `results.txt` to match what you actually ran.
- The sentence "faster than the usual alternatives" is broader than what was measured: one machine, two other tools. I left your wording alone because this command only adds the chart. Something like "faster than ts and awk strftime on the benchmark below" would match the data. Say if you want it changed.
