#!/usr/bin/env python3
"""Screenshot a local HTML page with a headless Chromium-family browser, so you can look at it.

Usage:
  python3 scripts/shot.py page.html                 # first screen, 1440x900 -> page.first.png
  python3 scripts/shot.py page.html --full          # also a tall capture -> page.full.png
  python3 scripts/shot.py page.html --dark          # also the first screen in dark mode -> page.dark.png
  python3 scripts/shot.py page.html --width 390     # a phone-width first screen

Finds Chrome, Chromium, Edge or Brave on macOS, Linux or Windows; set BROWSER_BIN to use another.
Prints the PNG paths. Exit 3 means no browser was found: say in your delivery note that the page
was not looked at, rather than claiming it was.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
ON_PATH = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser"]


def find_browser() -> str | None:
    env = os.environ.get("BROWSER_BIN")
    if env and Path(env).exists():
        return env
    for c in CANDIDATES:
        if Path(c).exists():
            return c
    for name in ON_PATH:
        found = shutil.which(name)
        if found:
            return found
    return None


def capture(browser: str, url: str, out: Path, width: int, height: int, dark: bool) -> bool:
    """One try at 20 s, then one retry with less time for slow network images."""
    for budget, limit in ((3000, 20), (1000, 20)):
        if _capture_once(browser, url, out, width, height, dark, budget, limit):
            return True
    return False


def _capture_once(browser, url, out, width, height, dark, budget, limit) -> bool:
    out.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as profile:
        cmd = [
            browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            "--no-default-browser-check", f"--user-data-dir={profile}",
            f"--window-size={width},{height}", f"--virtual-time-budget={budget}",
            f"--screenshot={out}",
        ]
        if dark:
            cmd += ["--force-dark-mode", "--blink-settings=preferredColorScheme=0"]
        cmd.append(url)
        try:
            subprocess.run(cmd, capture_output=True, timeout=limit, check=False)
        except subprocess.TimeoutExpired:
            return False
        except OSError as exc:
            print(f"capture failed: {exc}", file=sys.stderr)
            return False
    return out.exists() and out.stat().st_size > 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--full", action="store_true", help="also capture a 5000px-tall image of the whole page")
    ap.add_argument("--dark", action="store_true", help="also capture the first screen in dark mode")
    ap.add_argument("--out", help="folder for the PNGs (default: beside the page)")
    args = ap.parse_args(argv)

    page = Path(args.page).resolve()
    if not page.exists():
        print(f"no such file: {page}", file=sys.stderr)
        return 1
    browser = find_browser()
    if browser is None:
        print("no headless browser found (set BROWSER_BIN); the page was not looked at", file=sys.stderr)
        return 3
    folder = Path(args.out).resolve() if args.out else page.parent
    folder.mkdir(parents=True, exist_ok=True)
    url = page.as_uri()
    jobs = [("first", args.height, False)]
    if args.full:
        jobs.append(("full", 5000, False))
    if args.dark:
        jobs.append(("dark", args.height, True))
    ok = True
    for name, height, dark in jobs:
        out = folder / f"{page.stem}.{name}.png"
        if capture(browser, url, out, args.width, height, dark):
            print(out)
        else:
            print(f"capture failed: {out}", file=sys.stderr)
            ok = False
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
