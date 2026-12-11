"""Prefix every line read from stdin with a timestamp."""
import argparse
import sys
from datetime import datetime, timezone


def main(argv=None):
    p = argparse.ArgumentParser(prog="stamp", description="Prefix every line of a stream with a timestamp.")
    p.add_argument("-f", "--format", default="%H:%M:%S", help="strftime format (default: %%H:%%M:%%S)")
    p.add_argument("-u", "--utc", action="store_true", help="use UTC instead of local time")
    p.add_argument("-d", "--delta", action="store_true", help="print seconds since the previous line instead")
    a = p.parse_args(argv)
    last = None
    for line in sys.stdin:
        now = datetime.now(timezone.utc) if a.utc else datetime.now()
        if a.delta:
            prefix = "+%.3f" % ((now - last).total_seconds() if last else 0.0)
            last = now
        else:
            prefix = now.strftime(a.format)
        sys.stdout.write(f"[{prefix}] {line}")
    return 0
