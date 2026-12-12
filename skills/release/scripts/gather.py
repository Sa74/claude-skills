#!/usr/bin/env python3
"""gather.py: everything a release step needs to know, in one JSON blob.

    gather.py [--repo <path>] [--no-fetch]     the release state, for notes, bump and ship
    gather.py --detect [--repo <path>]         proposed answers for the setup interview

Release state: branch and sync, last tag, current version (from the config's
version.read), every commit since the tag sorted into breaking / feature / fix /
internal (reverted pairs removed), merged PRs when gh works, the recommended
bump, the previous notes block, saved note corrections and known failures.

Needs git and python3. Uses gh when it is available; a gh failure is reported
in "warnings", never fatal. Prints JSON to stdout. Exit 2 on a usage error.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys

CONFIG_NAME = ".release-orchestrator.json"
SEP = "\x1e"
FIELD = "\x1f"
BREAKING = re.compile(r"^\w+(\([^)]*\))?!:|BREAKING[ -]CHANGE:", re.M)
KINDS = {
    "feat": "feature", "feature": "feature", "fix": "fix", "perf": "fix",
    "refactor": "internal", "chore": "internal", "ci": "internal", "test": "internal",
    "tests": "internal", "docs": "internal", "build": "internal", "style": "internal",
}


def sh(args, cwd, check=False):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"{' '.join(args)}: {p.stderr.strip()}")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def git(repo, *args):
    return sh(["git", *args], repo)[1]


def load_config(root):
    path = os.path.join(root, CONFIG_NAME)
    if not os.path.isfile(path):
        return None, path
    try:
        return json.load(open(path)), path
    except json.JSONDecodeError as e:
        return {"_error": f"{CONFIG_NAME} is not valid JSON: {e}"}, path


def classify(subject, body):
    if BREAKING.search(subject + "\n" + body):
        return "breaking"
    m = re.match(r"^(\w+)(\([^)]*\))?:", subject)
    if m:
        return KINDS.get(m.group(1).lower(), "internal")
    if re.match(r"^(Add|Allow|Support|Show|New)\b", subject):
        return "feature"
    if re.match(r"^(Fix|Repair|Prevent|Stop|Correct)\b", subject):
        return "fix"
    return "internal"


def commits_since(repo, tag):
    rng = f"{tag}..HEAD" if tag else "HEAD"
    out = git(repo, "log", rng, "--no-merges", f"--format=%h{FIELD}%s{FIELD}%b{SEP}")
    rows = []
    for chunk in out.split(SEP):
        chunk = chunk.strip("\n")
        if not chunk.strip():
            continue
        sha, subject, body = (chunk.split(FIELD) + ["", ""])[:3]
        rows.append({"sha": sha.strip(), "subject": subject.strip(), "body": body.strip()})
    rows.reverse()
    # A revert and the commit it reverts cancel out: neither ships.
    reverted, keep = [], []
    for r in rows:
        m = re.match(r'^Revert "(.+)"$', r["subject"])
        if m:
            target = m.group(1)
            hit = next((k for k in keep if k["subject"] == target), None)
            if hit:
                keep.remove(hit)
                reverted.append(target)
                continue
        keep.append(r)
    for r in keep:
        r["kind"] = classify(r["subject"], r["body"])
        if r["kind"] == "internal":
            hint = user_facing_hint(repo, r["sha"])
            if hint:
                r["userFacing"] = hint
    return keep, reverted


# Settings whose change users feel even when the commit is labelled chore or build:
# the minimum OS or runtime the app needs.
MINIMUM_KEYS = re.compile(
    r"^[+-].*(MACOSX_DEPLOYMENT_TARGET|IPHONEOS_DEPLOYMENT_TARGET|WATCHOS_DEPLOYMENT_TARGET|TVOS_DEPLOYMENT_TARGET|"
    r"XROS_DEPLOYMENT_TARGET|LSMinimumSystemVersion|MinimumOSVersion|\.macOS\(|\.iOS\(|python_requires|"
    r"requires-python|rust-version|\"engines\"|minSdk|targetSdk)", re.M)


def user_facing_hint(repo, sha):
    diff = git(repo, "show", "--format=", "--unified=0", sha)
    m = MINIMUM_KEYS.search(diff)
    if not m:
        return None
    lines = [l for l in diff.splitlines() if MINIMUM_KEYS.match(l)][:2]
    return "changes a minimum OS or runtime: " + " / ".join(l.strip() for l in lines)


def recommend(version, commits):
    nums = re.findall(r"\d+", version or "")
    if len(nums) < 3:
        return {"level": None, "next": None, "reason": f"could not read a M.m.p version from {version!r}"}
    M, m, p = (int(x) for x in nums[:3])
    kinds = {c["kind"] for c in commits}
    if "breaking" in kinds:
        if M == 0:
            return {"level": "minor", "next": f"0.{m + 1}.0", "reason": "a breaking change while the version is 0.x usually stays minor"}
        return {"level": "major", "next": f"{M + 1}.0.0", "reason": "a commit is marked breaking; the user may still choose lower"}
    if "feature" in kinds:
        return {"level": "minor", "next": f"{M}.{m + 1}.0", "reason": "at least one user-facing feature"}
    if "fix" in kinds:
        return {"level": "patch", "next": f"{M}.{m}.{p + 1}", "reason": "fixes only"}
    return {"level": None, "next": None, "reason": "no user-facing commits since the last tag"}


def last_block(notes_path):
    text = open(notes_path, encoding="utf-8").read() if notes_path and os.path.isfile(notes_path) else ""
    m = re.search(r"(?ms)^## (\S+)\s*\n(.*?)(?=^## |\Z)", text)
    return {"tag": m.group(1), "text": m.group(2).strip()} if m else None


def gh_json(args, repo):
    if not shutil.which("gh"):
        return None, "gh not installed"
    code, out, err = sh(["gh", *args], repo)
    if code != 0:
        return None, err or f"gh exited {code}"
    try:
        return json.loads(out or "null"), None
    except json.JSONDecodeError:
        return None, "gh returned non-JSON"


def state(repo, fetch):
    warnings = []
    code, root, err = sh(["git", "rev-parse", "--show-toplevel"], repo)
    if code != 0:
        print(json.dumps({"error": "not inside a git repository"}))
        sys.exit(2)
    cfg, cfg_path = load_config(root)
    if cfg is None:
        return {"root": root, "config": None, "next": "run setup: no " + CONFIG_NAME}
    if "_error" in cfg:
        return {"root": root, "config": None, "error": cfg["_error"]}
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD")
    rel_branch = cfg.get("releaseBranch", "main")
    if fetch:
        c, _, e = sh(["git", "fetch", "-q", "origin", rel_branch, "--tags"], root)
        if c != 0:
            warnings.append(f"git fetch failed: {e}")
    local = git(root, "rev-parse", "HEAD")
    remote = git(root, "rev-parse", f"origin/{rel_branch}")
    dirty = [l for l in git(root, "status", "--porcelain").splitlines() if l.strip()]
    tag = git(root, "describe", "--tags", "--abbrev=0") or None
    vread = (cfg.get("version") or {}).get("read")
    version = sh(["bash", "-c", vread], root)[1] if vread else None
    commits, reverted = commits_since(root, tag)
    since = git(root, "log", "-1", "--format=%cI", tag).split("T")[0] if tag else None
    prs = None
    if cfg.get("repo") and since:
        prs, e = gh_json(["pr", "list", "--repo", cfg["repo"], "--base", rel_branch, "--state", "merged",
                          "--search", f"merged:>={since}", "--json", "number,title,body,labels", "-L", "50"], root)
        if e:
            warnings.append(f"merged PRs unavailable: {e}")
    notes = cfg.get("notes") or {}
    notes_path = os.path.join(root, notes["file"]) if notes.get("file") else None
    rec = recommend(version, commits)
    prefix = cfg.get("tagPrefix", "v")
    counts = {k: sum(c["kind"] == k for c in commits) for k in ("breaking", "feature", "fix", "internal")}
    return {
        "root": root,
        "config": os.path.relpath(cfg_path, root),
        "branch": branch,
        "releaseBranch": rel_branch,
        "onReleaseBranch": branch == rel_branch,
        "clean": not dirty,
        "dirty": dirty[:20],
        "synced": bool(remote) and local == remote,
        "lastTag": tag,
        "version": version,
        "commits": commits,
        "reverted": reverted,
        "counts": counts,
        "mergedPRs": prs,
        "recommend": dict(rec, tag=f"{prefix}{rec['next']}" if rec["next"] else None),
        "notes": {"file": notes.get("file"), "tone": notes.get("tone", "plain"),
                  "lastBlock": last_block(notes_path), "corrections": (notes.get("corrections") or [])[-5:]},
        "knownFailures": cfg.get("knownFailures") or [],
        "warnings": warnings,
    }


def detect(repo):
    code, root, _ = sh(["git", "rev-parse", "--show-toplevel"], repo)
    if code != 0:
        print(json.dumps({"error": "not inside a git repository"}))
        sys.exit(2)
    out = {"root": root}
    url = git(root, "remote", "get-url", "origin")
    m = re.search(r"github\.com[:/]([^/]+/[^/.]+)", url)
    out["repo"] = m.group(1) if m else None
    out["defaultBranch"] = (git(root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD") or "").replace("origin/", "") or git(root, "rev-parse", "--abbrev-ref", "HEAD")
    tags = git(root, "tag", "--sort=-creatordate").splitlines()[:5]
    out["recentTags"] = tags
    out["tagPrefix"] = "v" if tags and tags[0].startswith("v") else ("" if tags else None)
    out["workflows"] = sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, ".github/workflows/*.y*ml")))
    out["releaseScripts"] = sorted(os.path.relpath(p, root) for p in glob.glob(os.path.join(root, "scripts/*"))
                                   if re.search(r"release|publish|appcast|notar", os.path.basename(p), re.I))
    out["notesFiles"] = sorted(f for f in os.listdir(root) if re.match(r"^(RELEASE_NOTES|CHANGELOG|HISTORY)", f, re.I))
    version = None
    for pbx in glob.glob(os.path.join(root, "*.xcodeproj/project.pbxproj")):
        mv = re.search(r"MARKETING_VERSION = ([^;]+);", open(pbx, encoding="utf-8", errors="replace").read())
        if mv:
            rel = os.path.relpath(pbx, root)
            version = {"value": mv.group(1), "read": f"grep -m1 'MARKETING_VERSION' {rel} | sed 's/.*= //; s/;.*//'"}
            break
    for name, read in (("package.json", "node -p \"require('./package.json').version\""),
                       ("Cargo.toml", "grep -m1 '^version' Cargo.toml | sed 's/.*\"\\(.*\\)\".*/\\1/'"),
                       ("VERSION", "cat VERSION")):
        if not version and os.path.isfile(os.path.join(root, name)):
            version = {"value": sh(["bash", "-c", read], root)[1], "read": read}
    out["version"] = version
    feeds = []
    for plist in glob.glob(os.path.join(root, "**/Info.plist"), recursive=True):
        if "/build/" in plist:
            continue
        txt = open(plist, encoding="utf-8", errors="replace").read()
        mf = re.search(r"<key>SUFeedURL</key>\s*<string>([^<]+)</string>", txt)
        if mf:
            feeds.append({"plist": os.path.relpath(plist, root), "appcastURL": mf.group(1)})
    out["updateFeeds"] = feeds
    secrets, e = (None, None)
    if shutil.which("gh"):
        c, s_out, s_err = sh(["gh", "secret", "list"] + (["--repo", out["repo"]] if out["repo"] else []), root)
        secrets = [l.split()[0] for l in s_out.splitlines() if l.strip()] if c == 0 else None
        e = None if c == 0 else (s_err or "gh secret list failed")
    out["secretNames"] = secrets
    if e:
        out["secretNamesError"] = e
    # Files that hold credentials: name them so nobody reads or repeats their values.
    out["credentialFiles"] = sorted(f for f in os.listdir(root) if re.match(r"^\.env|.*\.(p12|p8|pem|key)$", f))
    out["existingConfig"] = os.path.isfile(os.path.join(root, CONFIG_NAME))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--detect", action="store_true", help="proposed answers for the setup interview")
    ap.add_argument("--no-fetch", action="store_true", help="skip git fetch")
    a = ap.parse_args()
    print(json.dumps(detect(a.repo) if a.detect else state(a.repo, not a.no_fetch), indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
