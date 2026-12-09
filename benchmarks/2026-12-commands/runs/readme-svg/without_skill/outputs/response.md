I made the chart and added it to the README, under the Speed section.

**Changed files**
- `work/assets/benchmark.svg` (new): a horizontal bar chart. It's titled "Time to timestamp 1,000,000 lines (lower is better)". Bars run fastest first: stamp 0.4.2 at 0.84 s, awk strftime at 1.12 s, ts (moreutils) at 2.31 s. The stamp bar is drawn in the logo's blue and the other two in grey. A subtitle gives the test conditions: 80-character lines, piped from a file, M3 MacBook Air, 2026-11-21. The command from `results.txt` is printed as a footnote.
- `work/README.md`: one new line after the existing Speed sentence, with alt text that lists all three timings:
  `![Time to timestamp 1,000,000 lines, lower is better: stamp 0.4.2 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s](assets/benchmark.svg)`

**How it was made**
- The SVG is written by hand with no scripts or external fonts, so it shows up as a plain `<img>` on GitHub. Bar lengths use one shared scale starting at zero (440 px = 2.31 s).
- It switches to dark colours on its own through `prefers-color-scheme`. It also has a `<title>` and `<desc>` for screen readers.
- The XML is valid (checked with xmllint). I viewed it with Quick Look in light mode only. I haven't checked the dark-mode colours on GitHub itself.

**Things to know**
- The command in the results file, `bench/run.py`, isn't in the repo. Only `bench/results.txt` is. Anyone trying to reproduce the numbers can't run it. Either commit the script or remove the footnote from the SVG.
- The numbers are typed into the SVG by hand. If you re-run the benchmark, you'll need to edit the chart yourself.
