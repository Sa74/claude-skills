# stamp

Prefix every line of a stream with a timestamp.

```bash
pipx install stamp
tail -f server.log | stamp
```

## Speed

<img src="assets/bench.svg" width="640" alt="Bar chart, time to timestamp 1,000,000 lines of 80 characters piped from a file on an M3 MacBook Air: stamp 0.4.2 0.84 s, awk strftime 1.12 s, ts (moreutils) 2.31 s. Lower is better.">

stamp was the fastest of the three tools measured. Raw numbers and the command: [`bench/results.txt`](bench/results.txt).
