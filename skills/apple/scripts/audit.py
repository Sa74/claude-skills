#!/usr/bin/env python3
"""Mechanical Swift checks for the apple skill's rules. No network, no model, no compiler.

Text-based: strings and comments are blanked before matching, but there is no
type checker, so `apple-force-unwrap` is a warning to read, not a verdict.

Usage:
  audit.py [paths...]          .swift files or folders (default: current folder)
  --changed                    only .swift files changed against git HEAD (plus untracked)
  --only RULE                  run one rule (repeatable)
  --json | --github            output format (default: text)
  --strict                     warnings also fail
  --list-rules                 print the rules and exit

Exit status: 0 clean, 2 findings that fail, 1 usage error.

Silence a rule on one line with `// errata-disable <rule-id>` on that
line or the line above, or for a file with `// errata-disable-file <rule-id>`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

RULES = {
    "apple-force-unwrap": ("warning", "No force unwrap (x!); use guard let, if let or ??"),
    "apple-try-as-bang": ("error", "No try! and no as!"),
    "apple-placeholder": ("error", "No fatalError(\"not implemented\") placeholders"),
    "apple-crash-path": ("warning", "No fatalError / preconditionFailure on a reachable path in app code; throw or handle instead"),
    "apple-todo": ("warning", "No TODO or FIXME left in shipped code"),
    "apple-observable-object": ("warning", "New state uses @Observable, not ObservableObject / @Published / @StateObject / @ObservedObject"),
    "apple-deprecated-api": ("error", "No deprecated API that has a modern replacement"),
    "apple-gcd-in-async": ("warning", "No DispatchQueue inside async functions or Task bodies"),
    "apple-xctest": ("warning", "New unit tests use Swift Testing (XCTest only for UI tests)"),
    "apple-undocumented-public": ("error", "Every public or open declaration has a /// doc comment"),
    "apple-empty-catch": ("error", "No empty catch block"),
    "apple-platform-branch-in-domain": ("warning", "No #if os() in Domain or Core modules"),
    "apple-ats-disabled": ("warning", "App Transport Security stays on: no NSAllowsArbitraryLoads; use a per-domain exception"),
}

DEPRECATED = [
    (r"\bUIWebView\b", "UIWebView → WKWebView"),
    (r"\bUIAlertView\b", "UIAlertView → UIAlertController"),
    (r"\bUIActionSheet\b", "UIActionSheet → UIAlertController"),
    (r"\bUIPopoverController\b", "UIPopoverController → UIPopoverPresentationController"),
    (r"\bABAddressBook\w*|\bimport\s+AddressBook\b", "AddressBook → Contacts"),
    (r"\bALAssetsLibrary\b", "ALAssetsLibrary → Photos / PhotosUI"),
    (r"\bWKInterfaceController\b", "WKInterfaceController → SwiftUI View"),
    (r"\bCLKComplication\w*|\bimport\s+ClockKit\b", "ClockKit → WidgetKit"),
    (r"\bSMJobBless\b", "SMJobBless → SMAppService"),
    (r"\bunarchiveObject\s*\(", "NSKeyedUnarchiver.unarchiveObject → unarchivedObject(ofClass:from:)"),
    (r"\bSKStoreReviewController\b", "SKStoreReviewController → RequestReviewAction"),
    (r"\bNSUserNotification\w*", "NSUserNotification → UserNotifications"),
]
DECL = re.compile(
    r"^\s*(?:@[\w.]+(?:\([^)]*\))?\s+)*(?:(?:final|override|static|class|nonisolated|mutating|convenience|required|indirect|lazy|dynamic|weak|unowned)\s+)*"
    r"(public|open)\s+(?:(?:final|override|static|class|nonisolated|mutating|convenience|required|indirect|lazy|dynamic|private\(set\)|internal\(set\)|fileprivate\(set\))\s+)*"
    r"(func|var|let|class|struct|enum|protocol|init|typealias|actor|subscript|extension|case|macro|associatedtype)\b"
)


def blank(text):
    """Return (code, comments): code with strings and comments replaced by spaces, comments kept separately."""
    code, comments = list(text), ["\n" if c == "\n" else " " for c in text]
    i, n = 0, len(text)

    def wipe(a, b, keep_comment=False):
        for k in range(a, b):
            if text[k] != "\n":
                if keep_comment:
                    comments[k] = text[k]
                code[k] = " "

    while i < n:
        if text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            wipe(i, j, True)
            i = j
        elif text.startswith("/*", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if text.startswith("/*", j):
                    depth, j = depth + 1, j + 2
                elif text.startswith("*/", j):
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            wipe(i, j, True)
            i = j
        elif text[i] == '"' or (text[i] == "#" and re.match(r'#+"', text[i:])):
            hashes = len(re.match(r"#*", text[i:]).group(0))
            j = i + hashes
            multi = text.startswith('"""', j)
            close = '"""' if multi else '"'
            close += "#" * hashes
            j += 3 if multi else 1
            start = j
            while j < n:
                if hashes == 0 and text[j] == "\\":
                    if text.startswith("\\(", j):
                        depth, j = 1, j + 2
                        while j < n and depth:
                            depth += {"(": 1, ")": -1}.get(text[j], 0)
                            j += 1
                        continue
                    j += 2
                    continue
                if text.startswith(close, j):
                    break
                if not multi and text[j] == "\n":
                    break
                j += 1
            wipe(start, j)
            i = j + len(close)
        else:
            i += 1
    return "".join(code), "".join(comments)


class Source:
    def __init__(self, path):
        self.path = path
        self.text = open(path, encoding="utf-8", errors="replace").read()
        self.raw_lines = self.text.split("\n")
        code, comments = blank(self.text)
        self.code = code.split("\n")
        self.comments = comments.split("\n")
        self.file_disabled = set(re.findall(r"(?:errata|claude-skills)-disable-file\s+([a-z0-9-]+)", self.text))

    def disabled(self, rule, line):
        if rule in self.file_disabled:
            return True
        for k in (line, line - 1):
            if 1 <= k <= len(self.comments) and re.search(rf"(?:errata|claude-skills)-disable\s+{re.escape(rule)}\b", self.comments[k - 1]):
                return True
        return False


class Findings:
    def __init__(self, only):
        self.only = set(only or [])
        self.items = []

    def wants(self, rule):
        return not self.only or rule in self.only

    def add(self, src, rule, line, message):
        if self.wants(rule) and not src.disabled(rule, line):
            self.items.append({"rule": rule, "severity": RULES[rule][0], "file": src.path, "line": line, "message": message})


def check_lines(f, s):
    is_test = bool(re.search(r"Tests?/|Tests?\.swift$", s.path))
    for n, line in enumerate(s.code, 1):
        raw = s.raw_lines[n - 1].strip()
        if "@IBOutlet" not in line:
            for m in re.finditer(r"(?<![!=<>&|])([\w)\]?])!(?=[\s.,)\]};:?\[(]|$)", line):
                before = line[: m.start(1) + 1]
                if re.search(r"\b(try|as)$", before) or re.search(r"\b(?:let|var)\s+\w+\s*:\s*[\w.<>\[\]]+$", before) \
                        or re.search(r"->\s*[\w.<>\[\]]+$", before):
                    continue
                f.add(s, "apple-force-unwrap", n, f"force unwrap: {raw[:80]}")
                break
        if re.search(r"\btry!|\bas!", line):
            f.add(s, "apple-try-as-bang", n, f"{'try!' if 'try!' in line else 'as!'}: {raw[:80]}")
        if re.search(r"\bfatalError\s*\(", line) and re.search(r"not (yet )?implemented|unimplemented|todo", s.raw_lines[n - 1], re.I):
            f.add(s, "apple-placeholder", n, f"placeholder: {raw[:80]}")
        elif not is_test and re.search(r"\b(fatalError|preconditionFailure)\s*\(", line):
            f.add(s, "apple-crash-path", n, f"crashes the app if reached: {raw[:80]}")
        if re.search(r"\b(TODO|FIXME)\b", s.comments[n - 1]):
            f.add(s, "apple-todo", n, f"{s.comments[n - 1].strip()[:80]}")
        m = re.search(r"\bObservableObject\b|@Published\b|@StateObject\b|@ObservedObject\b", line)
        if m:
            f.add(s, "apple-observable-object", n, f"{m.group(0)} → @Observable (Observation framework)")
        for pattern, hint in DEPRECATED:
            if re.search(pattern, line):
                f.add(s, "apple-deprecated-api", n, hint)
                break
        if re.search(r"\bcatch\b[^{]*\{\s*\}", line):
            f.add(s, "apple-empty-catch", n, "empty catch; handle, rethrow or log the error")
        elif re.search(r"\bcatch\b[^{]*\{\s*$", line) and n < len(s.code) and s.code[n].strip() == "}" \
                and not s.comments[n - 1].strip() and not s.comments[n].strip():
            f.add(s, "apple-empty-catch", n, "empty catch; handle, rethrow or log the error")
        if re.search(r"#if\s+os\(", line) and re.search(r"(^|/)(Domain|Core)(/|$)", s.path):
            f.add(s, "apple-platform-branch-in-domain", n, "platform branch in domain code; move it behind a protocol")
    if is_test and "XCUIApplication" not in s.text:
        for n, line in enumerate(s.code, 1):
            if re.match(r"\s*import\s+XCTest\b", line):
                f.add(s, "apple-xctest", n, "unit tests in XCTest; use Swift Testing (import Testing)")


def check_docs(f, s):
    for n, line in enumerate(s.code, 1):
        m = DECL.match(line)
        if not m or m.group(2) == "extension":
            continue
        k = n - 1
        while k >= 1 and re.match(r"\s*@", s.raw_lines[k - 1]):
            k -= 1
        prev = s.raw_lines[k - 1].strip() if k >= 1 else ""
        if not (prev.startswith("///") or prev.endswith("*/")):
            f.add(s, "apple-undocumented-public", n, f"undocumented {m.group(1)} {m.group(2)}: {s.raw_lines[n - 1].strip()[:70]}")


def check_gcd(f, s):
    """DispatchQueue inside an async function body or a Task { } closure."""
    depth, scopes, pending = 0, [], False
    for n, line in enumerate(s.code, 1):
        if re.search(r"\bfunc\b[^{]*\)\s*(?:async\b|async\s+throws\b|throws\s+async\b)", line) or re.search(r"\bTask(?:\.detached)?\s*(?:\([^)]*\))?\s*\{", line):
            pending = True
        for ch in line:
            if ch == "{":
                depth += 1
                if pending:
                    scopes.append(depth)
                    pending = False
            elif ch == "}":
                if scopes and scopes[-1] == depth:
                    scopes.pop()
                depth -= 1
        if pending and "{" not in line and not re.search(r"[(,:]\s*$|->\s*[\w.<>\[\]?]*\s*$|\b(async|throws|rethrows|where)\s*$", line.rstrip()):
            pending = False  # a requirement or declaration with no body
        if scopes and re.search(r"\bDispatchQueue\b", line):
            f.add(s, "apple-gcd-in-async", n, "DispatchQueue in async code; use await MainActor.run or an actor")


class Plist:
    """An Info.plist, checked as text. Disable with a errata-disable comment."""

    def __init__(self, path):
        self.path = path
        self.text = open(path, encoding="utf-8", errors="replace").read()

    def disabled(self, rule, line):
        return re.search(rf"(?:errata|claude-skills)-disable\s+{re.escape(rule)}\b", self.text) is not None


def plists(paths):
    found = []
    for p in paths or ["."]:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("build", "DerivedData", "Pods", "Carthage", "checkouts")]
                found += [os.path.join(root, x) for x in names if x == "Info.plist"]
        elif os.path.basename(p) == "Info.plist":
            found.append(p)
    return sorted(set(found))


def check_plist(f, s):
    m = re.search(r"<key>NSAllowsArbitraryLoads</key>\s*<true\s*/>", s.text)
    if m:
        n = s.text.count("\n", 0, m.start()) + 1
        f.add(s, "apple-ats-disabled", n, "ATS is off for every connection; allow only the domains that need it (NSExceptionDomains)")


def collect(paths, changed):
    if changed:
        try:
            out = subprocess.run(["git", "diff", "--name-only", "HEAD"], capture_output=True, text=True, check=True).stdout.split()
            out += subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True, check=True).stdout.split()
        except (OSError, subprocess.CalledProcessError) as exc:
            raise FileNotFoundError(f"git: {exc}")
        return sorted({p for p in out if p.endswith(".swift") and os.path.isfile(p)})
    files = []
    for p in paths or ["."]:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("build", "DerivedData", "Pods", "Carthage", "checkouts")]
                files += [os.path.join(root, x) for x in names if x.endswith(".swift")]
        elif os.path.isfile(p):
            files.append(p)
        else:
            raise FileNotFoundError(p)
    return sorted(set(files))


def report(f, count, fmt, strict):
    items = sorted(f.items, key=lambda x: (x["file"], x["line"], x["rule"]))
    fails = [i for i in items if i["severity"] == "error" or strict]
    if fmt == "json":
        print(json.dumps({"files": count, "findings": items}, ensure_ascii=False, indent=2))
    elif fmt == "github":
        for i in items:
            level = "error" if i in fails else "warning"
            msg = i["message"].replace("%", "%25").replace("\n", "%0A")
            print(f"::{level} file={i['file']},line={i['line']},title={i['rule']}::{msg}")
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
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--changed", action="store_true")
    ap.add_argument("--only", action="append")
    ap.add_argument("--json", action="store_const", const="json", dest="fmt")
    ap.add_argument("--github", action="store_const", const="github", dest="fmt")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--list-rules", action="store_true")
    args = ap.parse_args(argv)
    if args.list_rules:
        if args.fmt == "json":
            print(json.dumps({k: {"severity": s, "description": d} for k, (s, d) in RULES.items()}, indent=2, ensure_ascii=False))
        else:
            for k, (s, d) in RULES.items():
                print(f"{k:32} {s:8} {d}")
        return 0
    unknown = set(args.only or []) - set(RULES)
    if unknown:
        print(f"unknown rule: {', '.join(sorted(unknown))}", file=sys.stderr)
        return 1
    try:
        files = collect(args.paths, args.changed)
    except FileNotFoundError as exc:
        print(f"no such path: {exc}", file=sys.stderr)
        return 1
    f = Findings(args.only)
    for path in files:
        s = Source(path)
        check_lines(f, s)
        check_docs(f, s)
        check_gcd(f, s)
    if not args.changed:
        for path in plists(args.paths):
            check_plist(f, Plist(path))
    return report(f, len(files), args.fmt or "text", args.strict)


if __name__ == "__main__":
    sys.exit(main())
