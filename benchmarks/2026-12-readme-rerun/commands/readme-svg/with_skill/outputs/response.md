Added a bar chart of the benchmark to `work/README.md`, under the "Speed" section.

**Files**
- `work/assets/bench-light.svg` and `work/assets/bench-dark.svg` (the README embeds them with `<picture>`)
- Copies of both in `outputs/`

**Embed snippet** (appended to the README after the Speed paragraph)
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bench-dark.svg">
  <img src="assets/bench-light.svg" alt="Bar chart: time to timestamp 1,000,000 lines of 80 characters. stamp 0.4.2 takes 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s.">
</picture>
```

source: `work/bench/results.txt` (0.84 s, 1.12 s, 2.31 s; 1,000,000 lines of 80 characters, M3 MacBook Air, 2026-11-21), xmllint ok, rendered light and dark.

**Not verified**
- I did not re-run the benchmark. The command in `results.txt` (`python3 bench/run.py --lines 1000000`) points to a file that is not in the repo, so nobody who clones it can reproduce the numbers. Add `bench/run.py`, or the chart rests on a single unreproducible run.
- The existing sentence "stamp is faster than the usual alternatives" is left as written. The data covers only `ts` and `awk strftime` on one machine, so "the usual alternatives" is broader than the evidence. Consider "faster than `ts` and `awk strftime` in our benchmark".

**Needs you**
- Decide on the two points above.
