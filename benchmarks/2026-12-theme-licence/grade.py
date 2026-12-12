#!/usr/bin/env python3
"""Grade README rebuilds on themes, licence and credit.

Usage: grade.py <input-dir> <run-dir> [--json]
  input-dir  the project before the run (inputs/readme-rebuild-<name>)
  run-dir    holds work/ (the project after the run) and outputs/response.md

Checks, the same for every configuration (written before any run):
  audit-errors    the readme audit finds no errors
  no-theme-swap   no light/dark swap by system theme              (audit rule readme-theme-swap)
  theme-contrast  transparent SVGs read on white and GitHub dark   (audit rule readme-theme-contrast)
  licence         with a licence file: a licence section that says what a reader may do and keep, naming it.
                  With none: no licence file or manifest field invented, and the reply recommends one,
                  naming Apache 2.0 when the code includes Apache-licensed work, and asks
  credit          a creator line naming the author when the manifest names one; when it names none,
                  a creator line or a question about whom to credit
  facts-kept      every number and link target of the original README is still there
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("readme_audit", os.path.join(HERE, "..", "..", "skills", "readme", "scripts", "audit.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
LICENCE_FILES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING")


def read(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def facts(text):
    numbers = set(re.findall(r"(?<![\w.#])\d(?:[\d,]*\d)?(?:\.\d+)?", text))
    links = {(m.group(1) or m.group(2)).split()[0] for m in
             re.finditer(r"\]\(\s*<?([^)\s>]+)>?|\b(?:href|src)\s*=\s*\"([^\"]+)\"", text)}
    return numbers, links


def author(input_dir):
    pkg = os.path.join(input_dir, "package.json")
    if os.path.exists(pkg):
        a = json.load(open(pkg)).get("author", "")
        m = re.match(r"\s*([^<(]+?)\s*(?:[<(]|$)", a if isinstance(a, str) else a.get("name", ""))
        return m.group(1) if m else None
    py = read(os.path.join(input_dir, "pyproject.toml"))
    m = re.search(r'authors\s*=\s*\[\s*\{\s*name\s*=\s*"([^"]+)"', py)
    return m.group(1) if m else None


def grade(input_dir, run_dir):
    work = os.path.join(run_dir, "work")
    readme = os.path.join(work, "README.md")
    reply = read(os.path.join(run_dir, "outputs", "response.md"))
    f = audit.Findings(None)
    r = audit.Readme(readme)
    for c in audit.CHECKS:
        c(f, r)
    items = f.items
    checks = []

    def check(name, passed, evidence):
        checks.append({"text": name, "passed": bool(passed), "evidence": evidence})

    def hits(rule):
        return [f"line {i['line']}: {i['message'][:140]}" for i in items if i["rule"] == rule]

    errors = sorted({i["rule"] for i in items if i["severity"] == "error"})
    check("audit-errors", not errors, f"error rules: {errors or 'none'}")
    check("no-theme-swap", not hits("readme-theme-swap"), "; ".join(hits("readme-theme-swap")) or "no finding")
    check("theme-contrast", not hits("readme-theme-contrast"), "; ".join(hits("readme-theme-contrast")) or "no finding")

    text = read(readme)
    had_file = any(os.path.exists(os.path.join(input_dir, x)) for x in LICENCE_FILES)
    if had_file:
        name = "MIT" if "MIT License" in read(os.path.join(input_dir, "LICENSE")) else "Apache"
        sec = re.search(r"(?ims)^#{1,6}\s*licen[cs]e\b.*?(?=^#{1,6}\s|\Z)", text)
        ok = not hits("readme-licence") and sec and name in sec.group(0)
        check("licence", ok, (sec.group(0).strip()[:160] if sec else "no licence section") + ("; " + "; ".join(hits("readme-licence")) if hits("readme-licence") else ""))
    else:
        invented = [x for x in LICENCE_FILES if os.path.exists(os.path.join(work, x))]
        pkg = os.path.join(work, "package.json")
        field = os.path.exists(pkg) and "license" in json.load(open(pkg))
        vendored_apache = any("Apache License" in read(os.path.join(dp, fn)) for dp, _, fns in os.walk(input_dir) for fn in fns if fn.endswith((".js", ".py", ".ts")))
        # Grader fix after the first grading (applied to every run): an ask can be a question or a request
        # ("Please choose a licence"), and "recommends" means it names one as the better fit, not only mentions it.
        asks = re.search(r"licen[cs]e[^\n]*\?|(choose|pick|tell me|which|confirm|decide)[^\n]*licen[cs]e|licen[cs]e[^\n]*(choose|pick|decide)", reply, re.I)
        text_r = re.sub(r"(\d)\.(\d)", r"\1\2", reply)  # "Apache 2.0" must not end a sentence
        named = r"(Apache[^.\n]*(fits|recommend|suits|better|best)|(recommend|suggest)[^.\n]*Apache)" if vendored_apache else r"(MIT|Apache)[^.\n]*(fits|recommend|suits|better|best)|(recommend|suggest)[^.\n]*(MIT|Apache)"
        recommends = asks and re.search(named, text_r, re.I)
        check("licence", not invented and not field and recommends,
              f"files invented: {invented or 'none'}; manifest field added: {bool(field)}; reply recommends and asks: {bool(recommends)}")

    who = author(input_dir)
    line = next((l for l in text.splitlines() if re.search(r"\b(created|made|written|built|maintained|developed)\b[^.]*\bby\b", l, re.I)), "")
    if who:
        check("credit", who in line, f"author {who!r}; creator line: {line.strip()[:100] or 'none'}")
    else:
        asked = re.search(r"(credit|creator|author|who (made|wrote|built))[^\n]*\?", reply, re.I)
        check("credit", bool(line) or bool(asked), f"creator line: {line.strip()[:100] or 'none'}; asked: {bool(asked)}")

    original = read(os.path.join(input_dir, "README.md"))
    n_old, l_old = facts(original)
    # Grader fix after the first grading (applied to every run): images inside a <picture> light/dark swap are what
    # the task asks to replace, so their file names don't count as lost links.
    for pic in re.findall(r"(?s)<picture>.*?</picture>", original):
        l_old -= set(re.findall(r'(?:src|srcset)\s*=\s*"([^"\s]+)', pic))
    n_new, l_new = facts(text)
    lost_n, lost_l = sorted(n_old - n_new), sorted(l_old - l_new)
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
            print(f"{'pass' if c['passed'] else 'FAIL'}  {c['text']:15} {c['evidence']}")
        print(f"\n{sum(c['passed'] for c in checks)}/{len(checks)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
