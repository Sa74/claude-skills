#!/usr/bin/env python3
"""audit.py: check drafted release notes before a person sees them.

    audit.py <draft.md> [--repo <path>] [--gather <gather.json>]
    audit.py <dir>                 a folder holding draft.md, and optionally RELEASE_NOTES.md,
                                   gather.json, .release-orchestrator.json and source files
    audit.py --list-rules [--json]

The draft is the block content only (### groups and bullets, no ## heading).
From the repo's .release-orchestrator.json it reads the notes file (its
authoring rules and past blocks), the tone and the saved corrections. From
gather.json (scripts/gather.py) it reads which commits are breaking or change a
minimum OS. Names the draft quotes are searched for in the source.

Output: one line per finding, then a summary. --json for machines, --github
for workflow annotations. Exit 0 = no errors, 2 = errors (or warnings with
--strict), 1 = usage error.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import statistics
import subprocess
import sys

RULES = {
    "release-heading": ("error", "The draft uses ## or #; a block takes ### groups only, or tools that split notes by heading break"),
    "release-raw-material": ("error", "PR or ticket numbers, commit prefixes, hashes, file paths or branch names in user-facing notes"),
    "release-file-rules": ("error", "Breaks a rule written at the top of the notes file (bullet limit, banned word, spelling)"),
    "release-breaking-group": ("error", "A breaking commit or a new minimum OS, and no ### Changed group"),
    "release-bullet-length": ("warning", "A bullet longer than this project's approved bullets or saved corrections"),
    "release-unshipped-name": ("warning", "A feature or button name that is not in the source; it may not be what ships"),
    "release-dry": ("warning", "Witty tone, but the bullet opens like any changelog (Fixed, Added, Improved...)"),
}

CONFIG_NAME = ".release-orchestrator.json"
RAW = [
    (r"(?<![\w&])#\d{2,}\b", "a PR or issue number"),
    (r"\b[A-Z][A-Z0-9]{1,9}-\d+\b", "a ticket id"),
    (r"^\s*[-*]?\s*\b(feat|fix|chore|refactor|ci|test|docs|build|perf)(\([^)]*\))?!?:", "a commit prefix"),
    (r"\b[0-9a-f]{7,40}\b", "a commit hash"),
    (r"(?<![\w.])[\w-]+/[\w./-]+\.(swift|m|h|py|js|ts|tsx|json|yml|yaml|sh|plist|md|rb|go|rs|kt)\b", "a file path"),
    (r"\b(feature|bugfix|hotfix|release)/[\w.-]+", "a branch name"),
]
AMERICAN = r"\b(colors?|colored|behaviors?|favorites?|organiz\w+|recogniz\w+|center(ed|s)?|analyz\w+|licens(e|es)d?\b(?= to)|cancel(ed|ing)|gray|catalog)\b"
BRITISH = r"\b(colours?|coloured|behaviours?|favourites?|organis\w+|recognis\w+|centre[ds]?|analys(e|ed|es|ing)|cancell(ed|ing)|grey|catalogue)\b"
DRY_OPEN = re.compile(r"^(Fixed|Fixes|Added|Adds|Improved|Improves|Updated|Updates|Resolved|Removed|Enhanced|Various)\b")
DRY_PHRASE = re.compile(r"\b(an issue where|a bug where|various (fixes|improvements)|bug fixes|performance improvements|stability improvements|minor improvements)\b", re.I)
SMALL = {"for", "to", "of", "and", "the", "a", "in", "on", "with", "at", "by"}
SOURCE_EXT = (".swift", ".m", ".mm", ".h", ".c", ".cpp", ".kt", ".java", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte",
              ".py", ".rb", ".go", ".rs", ".dart", ".strings", ".stringsdict", ".xcstrings", ".xib", ".storyboard", ".html", ".plist")


class Findings:
    def __init__(self, only):
        self.only = set(only or [])
        self.items = []

    def wants(self, rule):
        return not self.only or rule in self.only

    def add(self, rule, path, line, message):
        if self.wants(rule):
            self.items.append({"rule": rule, "severity": RULES[rule][0], "file": path, "line": line, "message": message})


class Context:
    def __init__(self, path, repo=None, gather=None):
        if os.path.isdir(path):
            self.root = path
            self.draft_path = os.path.join(path, "draft.md")
            gather = gather or (os.path.join(path, "gather.json") if os.path.isfile(os.path.join(path, "gather.json")) else None)
        else:
            self.draft_path = path
            g = json.load(open(gather)) if gather else {}
            # The repo is the one gather.py ran in, else the one holding the draft, else the current one.
            self.root = repo or g.get("root") or self._toplevel(os.path.dirname(os.path.abspath(path))) or self._toplevel()
            if not self.root or not os.path.isfile(os.path.join(self.root, CONFIG_NAME)):
                raise SystemExit(f"audit.py: no {CONFIG_NAME} found (looked in {self.root or 'no git repo'}). "
                                 "Pass --repo <repo root> or --gather <gather.json>; without it the project's rules can't be checked.")
        self.draft = open(self.draft_path, encoding="utf-8").read()
        self.lines = self.draft.split("\n")
        cfg_path = os.path.join(self.root, CONFIG_NAME)
        self.cfg = json.load(open(cfg_path)) if os.path.isfile(cfg_path) else {}
        notes = self.cfg.get("notes") or {}
        nf = notes.get("file") or ("RELEASE_NOTES.md" if os.path.isfile(os.path.join(self.root, "RELEASE_NOTES.md")) else None)
        self.notes_path = os.path.join(self.root, nf) if nf else None
        self.notes_text = open(self.notes_path, encoding="utf-8").read() if self.notes_path and os.path.isfile(self.notes_path) else ""
        self.tone = notes.get("tone", "plain")
        self.corrections = notes.get("corrections") or []
        self.gather = json.load(open(gather)) if gather else {}

    @staticmethod
    def _toplevel(cwd=None):
        p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, cwd=cwd or None)
        return p.stdout.strip() if p.returncode == 0 else None

    def bullets(self):
        return [(n, re.sub(r"^\s*[-*]\s+", "", l).strip()) for n, l in enumerate(self.lines, 1) if re.match(r"\s*[-*]\s", l)]

    def header_rules(self):
        """Rules in the notes file's leading comment or before its first ## heading."""
        head = self.notes_text.split("\n## ")[0]
        m = re.search(r"<!--(.*?)-->", self.notes_text, re.S)
        return (m.group(1) if m else "") + "\n" + head

    def past_bullets(self):
        body = self.notes_text.split("\n## ", 1)[1] if "\n## " in self.notes_text else ""
        return [re.sub(r"^\s*[-*]\s+", "", l).strip() for l in body.splitlines() if re.match(r"\s*[-*]\s", l)]


def words(s):
    return len(re.findall(r"[\w'’-]+", s))


def check_heading(f, c):
    for n, l in enumerate(c.lines, 1):
        if re.match(r"#{1,2}\s", l):
            f.add("release-heading", c.draft_path, n, f"'{l.strip()[:40]}': use ### groups only; the ## <tag> heading is added when the block is written")


def check_raw(f, c):
    for n, l in enumerate(c.lines, 1):
        for pat, what in RAW:
            m = re.search(pat, l)
            if m:
                f.add("release-raw-material", c.draft_path, n, f"'{m.group(0)}' is {what}; users can't act on it")
                break


def check_file_rules(f, c):
    rules = c.header_rules()
    b = c.bullets()
    m = re.search(r"(?:at most|no more than|max(?:imum)?(?: of)?)\s+(\w+)\s+bullets", rules, re.I)
    if m:
        nums = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
        limit = int(m.group(1)) if m.group(1).isdigit() else nums.get(m.group(1).lower())
        if limit and len(b) > limit:
            f.add("release-file-rules", c.draft_path, b[limit][0], f"{len(b)} bullets; the notes file allows at most {limit}")
    banned = re.findall(r"never (?:use|say|write)(?: the word)?\s+[\"“']([^\"”']+)[\"”']", rules, re.I)
    for word in banned:
        for n, l in enumerate(c.lines, 1):
            if re.search(rf"\b{re.escape(word)}s?\b", l, re.I):
                f.add("release-file-rules", c.draft_path, n, f"uses \"{word}\", which the notes file bans")
    for want, wrong in (("British", AMERICAN), ("American", BRITISH)):
        if re.search(rf"{want} spelling", rules, re.I):
            for n, l in enumerate(c.lines, 1):
                m2 = re.search(wrong, l, re.I)
                if m2:
                    f.add("release-file-rules", c.draft_path, n, f"'{m2.group(0)}': the notes file asks for {want} spelling")


def check_breaking(f, c):
    commits = c.gather.get("commits") or []
    flagged = [x for x in commits if x.get("kind") == "breaking" or x.get("userFacing")]
    if flagged and not re.search(r"^###\s*Changed\b", c.draft, re.M | re.I):
        names = "; ".join(x["subject"][:60] for x in flagged[:3])
        f.add("release-breaking-group", c.draft_path, 1, f"no ### Changed group, but these change what users must know: {names}")


def check_length(f, c):
    after = [words(x.get("after", "")) for x in c.corrections if x.get("after")]
    per_bullet = []
    for x in c.corrections:
        per_bullet += [words(re.sub(r"^\s*[-*]\s+", "", l)) for l in x.get("after", "").splitlines() if re.match(r"\s*[-*]\s", l)]
    past = [words(x) for x in c.past_bullets()]
    if per_bullet:
        limit, why = max(per_bullet) + 2, "your saved corrections"
    elif after and not per_bullet:
        limit, why = max(after) + 2, "your saved corrections"
    elif len(past) >= 3:
        limit, why = max(12, round(statistics.median(past) * 1.5)), "this project's past notes"
    else:
        limit, why = 30, "the default"
    for n, b in c.bullets():
        if words(b) > limit:
            f.add("release-bullet-length", c.draft_path, n, f"{words(b)} words; {why} keep bullets to about {limit}. Cut it, don't explain it")


def source_text(root, skip):
    chunks, literals = [], set()
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if not x.startswith(".") and x not in ("node_modules", "build", "DerivedData", "Pods", ".build")]
        for name in fs:
            p = os.path.join(d, name)
            if os.path.abspath(p) in skip or not name.endswith(SOURCE_EXT):
                continue
            try:
                t = open(p, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            chunks.append(t)
            literals.update(s for s in re.findall(r"\"([^\"\n]{3,60})\"", t) if re.search(r"[A-Za-z]", s))
    return "\n".join(chunks), literals


def candidates(line):
    out = set(re.findall(r"[\"“‘`]([^\"”’`]{3,40})[\"”’`]", line))
    tokens = re.findall(r"[\w’'-]+|[^\w\s]", line)
    run = []
    for i, t in enumerate(tokens + ["."]):
        cap = t[:1].isupper() and t.isalpha() is not False and not t.isupper()
        if cap or (run and t.lower() in SMALL):
            run.append(t)
            continue
        while run and run[-1].lower() in SMALL:
            run.pop()
        caps = [w for w in run if w[:1].isupper()]
        start = i - len(run)
        if len(caps) >= 2 and not (start == 0 and len(caps) == 2 and len(run) == 2 and run[0] in ("The", "A", "An", "Your")):
            out.add(" ".join(run))
        run = []
    return out


def check_names(f, c):
    skip = {os.path.abspath(c.draft_path)} | ({os.path.abspath(c.notes_path)} if c.notes_path else set())
    text, literals = source_text(c.root, skip)
    if not text:
        return
    shipped = c.notes_text + " " + (c.cfg.get("appName") or "")
    for n, l in enumerate(c.lines, 1):
        if not re.match(r"\s*[-*]\s", l):
            continue
        for name in sorted(candidates(re.sub(r"^\s*[-*]\s+", "", l))):
            if name.lower() in text.lower() or name in shipped:
                continue
            near = difflib.get_close_matches(name, sorted(literals), n=1, cutoff=0.5)
            hint = f"; the source has \"{near[0]}\"" if near else ""
            f.add("release-unshipped-name", c.draft_path, n, f"\"{name}\" is not in the source{hint}. Use the name users see, or describe the effect")


def check_dry(f, c):
    if c.tone != "witty":
        return
    for n, b in c.bullets():
        if DRY_OPEN.match(b) or DRY_PHRASE.search(b):
            f.add("release-dry", c.draft_path, n, "reads like any app's changelog; make what misbehaved the subject and land the fix as a beat")


CHECKS = [check_heading, check_raw, check_file_rules, check_breaking, check_length, check_names, check_dry]


def report(f, fmt, strict, count=1):
    items = sorted(f.items, key=lambda x: (x["file"], x["line"], x["rule"]))
    fails = [i for i in items if i["severity"] == "error" or strict]
    if fmt == "json":
        print(json.dumps({"files": count, "findings": items}, ensure_ascii=False, indent=2))
    elif fmt == "github":
        for i in items:
            level = "error" if i in fails else "warning"
            print(f"::{level} file={i['file']},line={i['line']},title={i['rule']}::{i['message']}")
    else:
        for i in items:
            print(f"{i['file']}:{i['line']}: {i['severity']} [{i['rule']}] {i['message']}")
        ran = [r for r in RULES if f.wants(r)]
        hit = {i["rule"] for i in items}
        print(f"\nAudit: {len(ran)} rules, {count} files, {len(items)} findings")
        for r in ran:
            print(f"  {'FAIL' if r in hit else 'pass'}  {r}")
    return 2 if fails else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", nargs="?")
    ap.add_argument("--repo")
    ap.add_argument("--gather")
    ap.add_argument("--only", action="append")
    ap.add_argument("--json", action="store_const", const="json", dest="fmt")
    ap.add_argument("--github", action="store_const", const="github", dest="fmt")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--list-rules", action="store_true")
    a = ap.parse_args(argv)
    if a.list_rules:
        if a.fmt == "json":
            print(json.dumps({k: {"severity": s, "description": d} for k, (s, d) in RULES.items()}, indent=2))
        else:
            for k, (s, d) in RULES.items():
                print(f"{k:26} {s:8} {d}")
        return 0
    unknown = set(a.only or []) - set(RULES)
    if unknown:
        print(f"unknown rule: {', '.join(sorted(unknown))}", file=sys.stderr)
        return 1
    if not a.path or not os.path.exists(a.path):
        print(f"no such file: {a.path}", file=sys.stderr)
        return 1
    targets = [a.path]
    if os.path.isdir(a.path) and not os.path.isfile(os.path.join(a.path, "draft.md")):
        # A folder of fixture folders: audit every one that holds a draft.md.
        targets = sorted(d for d, _, fs in os.walk(a.path) if "draft.md" in fs)
        if not targets:
            print(f"no draft.md under {a.path}", file=sys.stderr)
            return 1
    f = Findings(a.only)
    for t in targets:
        c = Context(t, a.repo, a.gather)
        for check in CHECKS:
            check(f, c)
    return report(f, a.fmt or "text", a.strict, len(targets))


if __name__ == "__main__":
    sys.exit(main())
