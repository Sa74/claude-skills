#!/usr/bin/env python3
"""wait_release.py: wait, in one call, until a pushed tag's release build has assets or has failed.

    wait_release.py <tag> [--repo <path>] [--interval 30] [--timeout <minutes>]

Reads repo and build.workflow (and build.timeoutMinutes) from
.release-orchestrator.json. Polls the GitHub release and the workflow run for
the tag. On a failed run it reads the failed jobs' log and matches it against
the config's knownFailures, so the caller knows what to do without reading the
log itself. Prints one JSON object:

  {"state": "ready", "assets": [...]}                                     exit 0
  {"state": "failed", "run": 123, "known": {...} or null, "logTail": "..."} exit 1
  {"state": "timeout", ...}                                               exit 3

A knownFailures entry: {"name": "...", "match": "<regex over the failed log>",
"action": "rerun-failed" | "rerun" | "fix-and-retag" | "stop", "note": "..."}.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time

CONFIG_NAME = ".release-orchestrator.json"


def gh(*args):
    p = subprocess.run(["gh", *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def gh_json(*args):
    code, out, _ = gh(*args)
    if code != 0:
        return None
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return None


def find_run(repo, workflow, tag):
    runs = gh_json("run", "list", "--repo", repo, "--workflow", workflow, "-L", "10",
                   "--json", "databaseId,status,conclusion,headBranch,event") or []
    for r in runs:
        if r.get("headBranch") == tag:
            return r
    return None


def classify(log, known):
    for k in known:
        try:
            if re.search(k.get("match", "$^"), log, re.I | re.M):
                return k
        except re.error:
            continue
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("tag")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--interval", type=int, default=30, help="seconds between polls")
    ap.add_argument("--timeout", type=int, help="minutes; default build.timeoutMinutes or 45")
    a = ap.parse_args()
    root = subprocess.run(["git", "-C", a.repo, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or a.repo
    cfg_path = os.path.join(root, CONFIG_NAME)
    if not os.path.isfile(cfg_path):
        print(json.dumps({"state": "error", "error": f"no {CONFIG_NAME}; run setup"}))
        return 2
    cfg = json.load(open(cfg_path))
    repo = cfg.get("repo")
    workflow = (cfg.get("build") or {}).get("workflow")
    timeout = a.timeout or (cfg.get("build") or {}).get("timeoutMinutes") or 45
    known = cfg.get("knownFailures") or []
    deadline = time.time() + timeout * 60
    polls = 0
    while True:
        polls += 1
        rel = gh_json("release", "view", a.tag, "--repo", repo, "--json", "assets,isDraft,url") or {}
        assets = rel.get("assets") or []
        if assets:
            print(json.dumps({"state": "ready", "tag": a.tag, "draft": rel.get("isDraft"), "url": rel.get("url"),
                              "assets": [{"name": x.get("name"), "size": x.get("size"), "url": x.get("url")} for x in assets],
                              "polls": polls}, indent=1))
            return 0
        run = find_run(repo, workflow, a.tag) if workflow else None
        if run and run.get("status") == "completed" and run.get("conclusion") not in ("success", None):
            rid = str(run["databaseId"])
            log = gh("run", "view", rid, "--repo", repo, "--log-failed")[1]
            tail = "\n".join(log.strip().splitlines()[-25:])
            hit = classify(log, known)
            print(json.dumps({"state": "failed", "tag": a.tag, "run": run["databaseId"], "conclusion": run.get("conclusion"),
                              "known": hit, "logTail": tail, "polls": polls}, indent=1))
            return 1
        if not workflow and not run:
            print(json.dumps({"state": "no-build", "tag": a.tag, "note": "build.workflow is empty: create the release from the notes"}))
            return 0
        if time.time() >= deadline:
            print(json.dumps({"state": "timeout", "tag": a.tag, "minutes": timeout, "run": run, "polls": polls}, indent=1))
            return 3
        time.sleep(a.interval)


if __name__ == "__main__":
    sys.exit(main())
