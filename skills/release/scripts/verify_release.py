#!/usr/bin/env python3
"""verify_release.py: check a published release in one call.

    verify_release.py [tag] [--repo <path>]

Default tag: the newest release. Checks, from .release-orchestrator.json:
the release exists and is not a draft; every asset has a non-zero size (and
the public releases repo has the same assets, if publish.releasesRepo is set);
the published notes match the block in the notes file; the update feed
(publish.appcastURL) lists the version. A feed miss is retried once after 60 s,
but only when the release was published in the last 15 minutes: only then is
it likely to be cache lag.

Prints JSON with "ok": true/false and one entry per check. Exit 0 if all pass,
1 if any fail, 2 on a usage error.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import re
import subprocess
import sys
import time
import urllib.request

CONFIG_NAME = ".release-orchestrator.json"


def gh_json(*args):
    p = subprocess.run(["gh", *args], capture_output=True, text=True)
    if p.returncode != 0:
        return None
    try:
        return json.loads(p.stdout)
    except json.JSONDecodeError:
        return None


def norm(text):
    return [re.sub(r"\s+", " ", l).strip() for l in (text or "").splitlines() if l.strip()]


def block(notes_text, tag):
    m = re.search(rf"(?ms)^## {re.escape(tag)}\s*\n(.*?)(?=^## |\Z)", notes_text)
    return m.group(1) if m else None


def fetch(url):
    sep = "&" if "?" in url else "?"
    target = url if url.startswith("file:") else f"{url}{sep}cb={random.randint(1, 10**9)}"
    req = urllib.request.Request(target, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("tag", nargs="?")
    ap.add_argument("--repo", default=".")
    a = ap.parse_args()
    root = subprocess.run(["git", "-C", a.repo, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or a.repo
    cfg_path = os.path.join(root, CONFIG_NAME)
    if not os.path.isfile(cfg_path):
        print(json.dumps({"ok": False, "error": f"no {CONFIG_NAME}; run setup"}))
        return 2
    cfg = json.load(open(cfg_path))
    repo = cfg.get("repo")
    tag = a.tag
    if not tag:
        rels = gh_json("release", "list", "--repo", repo, "--json", "tagName,isDraft,publishedAt", "-L", "5") or []
        pub = [r for r in rels if not r.get("isDraft")]
        tag = pub[0]["tagName"] if pub else subprocess.run(["git", "-C", root, "describe", "--tags", "--abbrev=0"], capture_output=True, text=True).stdout.strip()
    checks = []
    rel = gh_json("release", "view", tag, "--repo", repo, "--json", "tagName,isDraft,publishedAt,body,assets,url")
    if not rel:
        print(json.dumps({"ok": False, "tag": tag, "checks": [{"check": "release exists", "ok": False, "detail": "gh release view failed"}]}, indent=1))
        return 1
    checks.append({"check": "published, not a draft", "ok": not rel.get("isDraft"), "detail": rel.get("publishedAt") or "draft"})
    assets = rel.get("assets") or []
    empty = [x["name"] for x in assets if not x.get("size")]
    checks.append({"check": "assets attached, none empty", "ok": bool(assets) and not empty,
                   "detail": ", ".join(f"{x['name']} ({x.get('size', 0):,} bytes)" for x in assets) or "no assets",
                   "empty": empty})
    pub_repo = (cfg.get("publish") or {}).get("releasesRepo")
    if pub_repo:
        prel = gh_json("release", "view", tag, "--repo", pub_repo, "--json", "assets") or {}
        names = sorted(x["name"] for x in prel.get("assets") or [])
        checks.append({"check": f"same assets in {pub_repo}", "ok": names == sorted(x["name"] for x in assets), "detail": ", ".join(names) or "none"})
    notes_file = (cfg.get("notes") or {}).get("file")
    if notes_file and os.path.isfile(os.path.join(root, notes_file)):
        want = block(open(os.path.join(root, notes_file), encoding="utf-8").read(), tag)
        if want is None:
            checks.append({"check": "notes match the notes file", "ok": False, "detail": f"no ## {tag} block in {notes_file}"})
        else:
            w, g = norm(want), norm(rel.get("body"))
            missing = [l for l in w if l not in g]
            extra = [l for l in g if l not in w]
            checks.append({"check": "notes match the notes file", "ok": not missing and not extra,
                           "missingFromRelease": missing, "notInNotesFile": extra})
    feed = (cfg.get("publish") or {}).get("appcastURL")
    if feed:
        version = re.sub(r"^\D+", "", tag)
        published = rel.get("publishedAt")
        recent = False
        if published:
            when = dt.datetime.fromisoformat(published.replace("Z", "+00:00"))
            recent = (dt.datetime.now(dt.timezone.utc) - when).total_seconds() < 900
        tries, found, err = (2 if recent else 1), False, None
        for i in range(tries):
            try:
                found = re.search(rf"[>\"]{re.escape(version)}[<\"]", fetch(feed)) is not None
                err = None
            except Exception as e:  # network errors are a result, not a crash
                err = str(e)
            if found or i == tries - 1:
                break
            time.sleep(60)
        checks.append({"check": f"update feed lists {version}", "ok": found,
                       "detail": err or ("listed" if found else f"not listed ({'retried once' if tries == 2 else 'release is older than 15 minutes, so not cache lag'})")})
    ok = all(c["ok"] for c in checks)
    print(json.dumps({"ok": ok, "tag": tag, "url": rel.get("url"), "checks": checks}, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
