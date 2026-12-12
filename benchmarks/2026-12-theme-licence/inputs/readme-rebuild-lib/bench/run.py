"""Time format_size and parse_size. Usage: python3 bench/run.py > bench/results.txt"""
import platform, sys, timeit
sys.path.insert(0, ".")
from bytesize import format_size, parse_size

cases = [("format_size(512)", "format 512 B"), ("format_size(1536)", "format 1.5 kB"), ("format_size(10**12, binary=True)", "format 931.3 GiB"),
         ("parse_size('300')", "parse '300'"), ("parse_size('1.5 kB')", "parse '1.5 kB'"), ("parse_size('2MiB')", "parse '2MiB'")]
print(f"# {platform.python_implementation()} {platform.python_version()} on {platform.machine()}, {platform.system()}; 200,000 calls each, best of 5")
print("case\tns per call")
for stmt, label in cases:
    t = min(timeit.repeat(stmt, globals=globals(), number=200_000, repeat=5))
    print(f"{label}\t{t / 200_000 * 1e9:.0f}")
