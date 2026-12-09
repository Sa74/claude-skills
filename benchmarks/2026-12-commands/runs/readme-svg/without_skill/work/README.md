# stamp

Prefix every line of a stream with a timestamp.

```bash
pipx install stamp
tail -f server.log | stamp
```

## Speed

stamp is faster than the usual alternatives. See `bench/results.txt`.

![Time to timestamp 1,000,000 lines, lower is better: stamp 0.4.2 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s](assets/benchmark.svg)
