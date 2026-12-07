#!/usr/bin/env python3
"""Cost gate: a run with the skill may use at most 10% more tokens and 10% more
time than the run without it on the same task. Reads timing.json in each run.

Usage: RUNS=<runs folder> python3 cost.py [task ...]
"""
import json
import os
import sys

B = os.path.dirname(os.path.abspath(__file__))
IT = os.environ.get("RUNS") or os.path.join(B, os.environ.get("ITER", "iteration-1"))
LIMIT = 1.10


def timing(task, cfg):
    try:
        t = json.load(open(f"{IT}/{task}/{cfg}/timing.json"))
        return t["total_tokens"], t["duration_ms"] / 1000
    except (OSError, KeyError, ValueError):
        return None


def main():
    tasks = sys.argv[1:] or sorted(d for d in os.listdir(IT) if os.path.isdir(f"{IT}/{d}"))
    over, rows = 0, []
    for task in tasks:
        w, wo = timing(task, "with_skill"), timing(task, "without_skill")
        if not w or not wo:
            rows.append(f"{task:20} missing timing")
            continue
        tok, sec = w[0] / wo[0], w[1] / wo[1]
        ok = tok <= LIMIT and sec <= LIMIT
        over += not ok
        rows.append(f"{task:20} tokens {w[0]:>7,} vs {wo[0]:>7,} ({tok - 1:+.0%})  time {w[1]:>5.0f}s vs {wo[1]:>5.0f}s ({sec - 1:+.0%})  {'pass' if ok else 'OVER'}")
    print("\n".join(rows))
    print(f"\nCost gate (with skill <= +{LIMIT - 1:.0%} tokens and time): {len(tasks) - over} of {len(tasks)} pass")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
