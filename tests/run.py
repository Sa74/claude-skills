#!/usr/bin/env python3
"""Fixture tests for the skills' audit scripts.

Layout: tests/<skill>/<rule-id>/pass/ must give no finding for that rule,
tests/<skill>/<rule-id>/fail/ must give at least one. Every rule a script
lists must have both folders, and every folder must name a real rule.

Run from anywhere: python3 tests/run.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TESTS = os.path.join(ROOT, "tests")


def run(script, *args):
    p = subprocess.run([sys.executable, script, *args], capture_output=True, text=True, cwd=ROOT)
    return p.returncode, p.stdout, p.stderr


def main():
    failures, checked = [], 0
    skills = sorted(d for d in os.listdir(TESTS) if os.path.isdir(os.path.join(TESTS, d)) and not d.startswith((".", "_")))
    for skill in skills:
        script = os.path.join(ROOT, "skills", skill, "scripts", "audit.py")
        if not os.path.isfile(script):
            failures.append(f"{skill}: no skills/{skill}/scripts/audit.py")
            continue
        code, out, err = run(script, "--list-rules", "--json")
        if code != 0:
            failures.append(f"{skill}: --list-rules failed: {err.strip()}")
            continue
        rules = json.loads(out)
        folders = set(os.listdir(os.path.join(TESTS, skill)))
        for extra in sorted(folders - set(rules)):
            if not extra.startswith("."):
                failures.append(f"{skill}/{extra}: no such rule")
        for rule, meta in rules.items():
            for kind in ("pass", "fail"):
                folder = os.path.join(TESTS, skill, rule, kind)
                rel = os.path.relpath(folder, ROOT)
                if not os.path.isdir(folder):
                    failures.append(f"{rel}: missing")
                    continue
                code, out, err = run(script, "--json", "--only", rule, rel)
                checked += 1
                if code not in (0, 2):
                    failures.append(f"{rel}: exit {code}: {err.strip()}")
                    continue
                hits = [f for f in json.loads(out)["findings"] if f["rule"] == rule]
                if kind == "pass" and hits:
                    failures.append(f"{rel}: expected no finding, got: " + "; ".join(h["message"] for h in hits))
                elif kind == "fail" and not hits:
                    failures.append(f"{rel}: expected a finding, got none")
                elif kind == "fail" and meta["severity"] == "error" and code != 2:
                    failures.append(f"{rel}: error finding but exit {code}, expected 2")
                elif kind == "pass" and code != 0:
                    failures.append(f"{rel}: clean run but exit {code}, expected 0")
        for fmt in ([], ["--github"]):
            code, _, err = run(script, *fmt, os.path.relpath(os.path.join(TESTS, skill), ROOT)) if skill != "readme" else \
                run(script, *fmt, *sorted(os.path.relpath(os.path.join(TESTS, skill, r, k), ROOT)
                                          for r in rules for k in ("pass", "fail")))
            if code not in (0, 2):
                failures.append(f"{skill}: full run {' '.join(fmt) or 'text'} exit {code}: {err.strip()}")
    for f in failures:
        print(f"FAIL {f}")
    print(f"{checked} fixture runs, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
