#!/usr/bin/env python3
"""corrections.py: remember how the user rewrote drafted notes, so the next draft starts there.

    corrections.py add <before-file> <after-file> [--repo <path>]   save one rewrite (keeps the last 8)
    corrections.py show [--repo <path>]                             print the saved rewrites

Each entry goes to notes.corrections in .release-orchestrator.json as
{"date", "before", "after"}. Save one whenever the user edits a draft at the
approval gate. gather.py hands the last five to the next draft, and audit.py
uses the "after" bullets as the length bar.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys

CONFIG_NAME = ".release-orchestrator.json"
KEEP = 8


def config_path(repo):
    root = subprocess.run(["git", "-C", repo, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or repo
    return os.path.join(root, CONFIG_NAME)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("action", choices=["add", "show"])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--repo", default=".")
    a = ap.parse_args()
    path = config_path(a.repo)
    if not os.path.isfile(path):
        print(f"no {CONFIG_NAME}; run setup first", file=sys.stderr)
        return 2
    cfg = json.load(open(path))
    notes = cfg.setdefault("notes", {})
    saved = notes.setdefault("corrections", [])
    if a.action == "show":
        print(json.dumps(saved, indent=1, ensure_ascii=False))
        return 0
    if len(a.files) != 2:
        print("add needs <before-file> <after-file>", file=sys.stderr)
        return 2
    before, after = (open(f, encoding="utf-8").read().strip() for f in a.files)
    if before == after:
        print("before and after are the same; nothing saved")
        return 0
    saved.append({"date": dt.date.today().isoformat(), "before": before, "after": after})
    notes["corrections"] = saved[-KEEP:]
    with open(path, "w") as fh:
        json.dump(cfg, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"saved; {len(notes['corrections'])} correction(s) kept in {CONFIG_NAME}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
