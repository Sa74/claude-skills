# stamp

Prefix every line of a stream with a timestamp.

```bash
pipx install stamp
tail -f server.log | stamp
```

## Speed

stamp is faster than the usual alternatives. See `bench/results.txt`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bench-dark.svg">
  <img src="assets/bench-light.svg" alt="Bar chart: time to timestamp 1,000,000 lines of 80 characters. stamp 0.4.2 takes 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s.">
</picture>
