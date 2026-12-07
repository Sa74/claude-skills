"""tidyup: move files older than N days into archive/YYYY-MM folders."""
import argparse
import shutil
import time
from pathlib import Path


def main(argv=None):
    p = argparse.ArgumentParser(prog="tidyup")
    p.add_argument("folder", nargs="?", default=str(Path.home() / "Downloads"))
    p.add_argument("--days", type=int, default=30, help="age in days before a file is archived (default 30)")
    p.add_argument("--dry-run", action="store_true", help="print what would move, move nothing")
    p.add_argument("--keep", action="append", default=[], help="glob to never move; repeatable")
    args = p.parse_args(argv)
    root = Path(args.folder).expanduser()
    cutoff = time.time() - args.days * 86400
    moved = 0
    for f in root.iterdir():
        if not f.is_file() or any(f.match(g) for g in args.keep):
            continue
        if f.stat().st_mtime < cutoff:
            month = time.strftime("%Y-%m", time.localtime(f.stat().st_mtime))
            dest = root / "archive" / month
            if args.dry_run:
                print(f"would move {f.name} -> archive/{month}/")
            else:
                dest.mkdir(parents=True, exist_ok=True)
                shutil.move(str(f), dest / f.name)
            moved += 1
    print(f"{moved} file(s) {'to move' if args.dry_run else 'moved'}")
