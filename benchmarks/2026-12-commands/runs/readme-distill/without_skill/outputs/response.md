The shorter README is at `outputs/README.md`. It went from 72 lines and 337 words to 42 lines and 151 words, and `work/README.md` is untouched.

**What I cut (all repeats or filler):**
- The install command appeared three times, under Installation, Getting started and Installing again. It now appears once, with a line saying the same command reinstalls.
- Version, Python requirement and licence were each stated twice, in "Why stamp?" and "Licence". They're now one line under the title.
- "Options explained" just repeated the `--help` output. The only new fact in it was that `--delta` helps find slow steps, and I kept that as one line.
- Phrases like "stamp is simple", "stamp is fast" and "That means stamp is fast", and the long thank-you in Contributing.

**Facts kept:** what it does and why (many log formats have no timestamps), version 0.4.2, Python 3.9+, MIT, `pipx install stamp`, the `tail -f server.log | stamp` example, the full usage block with the `%H:%M:%S` default, `--delta` for slow steps, the benchmark (1,000,000 lines: 0.84 s vs 2.31 s for moreutils `ts`), and how to contribute (open an issue or a pull request).

I checked these against `pyproject.toml`, `stamp/cli.py` and `bench/results.txt`, and they all match. I didn't add anything new, such as the benchmark machine or the awk result from `bench/results.txt`. If you want the benchmark to carry more weight, those would be worth adding.
