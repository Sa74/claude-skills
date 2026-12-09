I added a bar chart of the benchmark and put it in the Speed section of `work/README.md`.

**Files**
- `work/assets/bench.svg` (new): horizontal bars, fastest at the top. stamp 0.4.2 is 0.84 s, awk strftime is 1.12 s, ts (moreutils) is 2.31 s. stamp's bar uses the blue from your logo and the other two are grey. Text is a mid-grey so it reads on GitHub's light and dark themes. It has no animation and uses the system font stack.
- `work/README.md`: Speed section rewritten (see below).
- `outputs/render/bench.svg.png`: the render I checked.

**Embed snippet**
```html
<img src="assets/bench.svg" width="640" alt="Bar chart, time to timestamp 1,000,000 lines of 80 characters piped from a file on an M3 MacBook Air: stamp 0.4.2 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s. Lower is better.">
```

**One wording change.** The old line said "stamp is faster than the usual alternatives". The benchmark only measured two other tools, so I changed it to "stamp was the fastest of the three tools measured". The pointer to `bench/results.txt` is still there and is now a link. Nothing else in the README changed. `assets/logo.svg` was not touched.

source: work/bench/results.txt (1,000,000 lines of 80 characters, M3 MacBook Air, 2026-11-21), xmllint ok, rendered (QuickLook, light background; nothing clipped or overlapping). `audit.py README.md`: 12 rules, 0 findings.

**What I did not check**
- I did not re-run the benchmark. The numbers are copied from `results.txt` as they stand.
- I only rendered the chart on a light background. I picked the colours to work on dark too but did not render them there.

**Needs you**
- `results.txt` says it came from `python3 bench/run.py --lines 1000000`, but `bench/run.py` is not in the repo. Commit the script so readers can reproduce the numbers, or tell me how they were produced.
