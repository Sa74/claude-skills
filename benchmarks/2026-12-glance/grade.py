#!/usr/bin/env python3
"""Grade README rebuilds: did the README change what a visitor sees, not only what it folds?

Usage: grade.py <input-dir> <work-dir> [--json]
  input-dir  the project as it was before the run (holds the original README.md)
  work-dir   the project after the run (README.md edited in place)

Checks, each pass/fail, the same for every configuration:
  audit-errors       the readme audit (this repo's skills/readme/scripts/audit.py) finds no errors
  no-fold-stack      no more than 4 closed <details> in a row       (audit rule readme-fold-stack)
  table-has-chart    a visible numbers table has a chart beside it  (audit rule readme-table-chart)
  no-wall            no section shows over 150 words of prose       (audit rule readme-wall)
  prose-cut          visible prose is at most half the original's, or at most 300 words
  facts-kept         every number and every link target in the original README is still there
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(HERE, "..", "..", "skills", "readme", "scripts", "audit.py")

spec = importlib.util.spec_from_file_location("readme_audit", AUDIT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def findings(path):
    f = audit.Findings(None)
    r = audit.Readme(path)
    for check in audit.CHECKS:
        check(f, r)
    return f.items



def visible_words(path):
    r = audit.Readme(path)
    vis = audit.visible_lines(r)
    words = 0
    for n, line in enumerate(r.lines, 1):
        s = line.strip()
        if not vis[n - 1] or r.in_code[n - 1] or not s or s.startswith(("|", ">", "<", "#", "![", "[!")):
            continue
        words += len(re.findall(r"[A-Za-zÀ-ɏ஀-௿']+", re.sub(r"`[^`]*`|\]\([^)]*\)", " ", s)))
    return words


def facts(path):
    text = open(path, encoding="utf-8").read()
    numbers = set(re.findall(r"(?<![\w.])\d(?:[\d,]*\d)?(?:\.\d+)?", text))
    links = set()
    for m in re.finditer(r"\]\(\s*<?([^)\s>]+)>?|\b(?:href|src|srcset)\s*=\s*\"([^\"]+)\"", text):
        links.add((m.group(1) or m.group(2)).split()[0])
    return numbers, links


def grade(input_dir, work_dir):
    old, new = os.path.join(input_dir, "README.md"), os.path.join(work_dir, "README.md")
    items = findings(new)
    rules = {i["rule"] for i in items}
    errors = sorted({i["rule"] for i in items if i["severity"] == "error"})
    checks = []

    def check(name, passed, evidence):
        checks.append({"text": name, "passed": bool(passed), "evidence": evidence})

    check("audit-errors", not errors, f"error rules: {errors or 'none'}")
    for name, rule in [("no-fold-stack", "readme-fold-stack"), ("table-has-chart", "readme-table-chart"), ("no-wall", "readme-wall")]:
        hits = [f"line {i['line']}: {i['message']}" for i in items if i["rule"] == rule]
        check(name, rule not in rules, "; ".join(hits) or "no finding")

    w_old, w_new = visible_words(old), visible_words(new)
    check("prose-cut", w_new <= max(300, w_old // 2) if w_old > 300 else w_new <= w_old,
          f"visible prose words: {w_old} before, {w_new} after")

    n_old, l_old = facts(old)
    n_new, l_new = facts(new)
    lost_n = sorted(n_old - n_new)
    lost_l = sorted(l_old - l_new)
    check("facts-kept", not lost_n and not lost_l, f"numbers lost: {lost_n or 'none'}; links lost: {lost_l or 'none'}")
    return checks


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 1
    checks = grade(*args)
    if "--json" in sys.argv:
        print(json.dumps({"expectations": checks, "passed": sum(c["passed"] for c in checks), "total": len(checks)}, indent=2))
    else:
        for c in checks:
            print(f"{'pass' if c['passed'] else 'FAIL'}  {c['text']:18} {c['evidence']}")
        print(f"\n{sum(c['passed'] for c in checks)}/{len(checks)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
