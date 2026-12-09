# stamp

Prefix every line of a stream with a timestamp.

```bash
pipx install stamp
tail -f server.log | stamp
```

## Speed

stamp is faster than the usual alternatives. See `bench/results.txt`.

![Bar chart: timestamping 1,000,000 lines took 0.84 s with stamp 0.4.2, 1.12 s with awk strftime and 2.31 s with ts (moreutils), on an M3 MacBook Air](assets/bench.svg)
