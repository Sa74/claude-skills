#!/usr/bin/env python3
"""Mechanical checks for a built page: the template tells a model cannot see in its own work.

Usage:
  audit.py page.html [more.html...]
  --facts PATH                 source the page was built from (a file or a folder, repeatable);
                               flags numbers not in it
  --only RULE                  run one rule (repeatable)
  --json                       JSON output (default: text)
  --list-rules                 print the rules and exit

Exit status: 0 clean, 2 errors found, 1 usage error.

Silence a rule for the whole file with `<!-- errata-disable-file <rule-id> -->`.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

RULES = {
    "break-card-grid": ("error", "No row of 3+ sibling boxes with the same class and shape, whatever they are called"),
    "break-product-ui": ("error", "At most one data-product-ui region: the rebuilt product is one object, not the page"),
    "break-article": ("error", "Not a scrolling article: fewer than 4 <h2>, and no repeated heading-paragraph sections"),
    "break-long-unit": ("error", "No visible text unit over two sentences"),
    "break-reduced-motion": ("error", "Animation or transition present means a prefers-reduced-motion rule is present"),
    "break-security": ("error", "No security weakness published: keys, secrets, tokens, ATS or arbitrary loads"),
    "break-internals": ("warning", "Nothing the audience did not come for: test or commit counts, handlers, source file names"),
    "break-placeholder": ("error", "No holes: no placeholder, lorem, coming soon or blank-until text"),
    "break-alt-text": ("error", "Every <img> has an alt attribute"),
    "break-invented-number": ("error", "With --facts: every number on the page is in the source"),
}

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BOXES = {"div", "article", "section", "li", "figure", "aside", "a", "button", "details"}
SECURITY = re.compile(r"api[ _-]?key|secret|access token|bearer|password|NSAllowsArbitraryLoads|App Transport Security|arbitrary loads", re.I)
INTERNALS = re.compile(r"\b\d+\s+(unit |ui )?tests?\b|\b\d+\s+commits?\b|\bhandler\b|\b[\w-]+\.(swift|kt|ts|tsx|py|m|java)\b|\bTODO\b", re.I)
PLACEHOLDER = re.compile(r"lorem ipsum|coming soon|placeholder|blank until|left blank|\bTBD\b", re.I)
MOTION = re.compile(r"@keyframes|animation\s*:|transition\s*:|requestAnimationFrame|\.animate\(", re.I)


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children: list[Node] = []
        self.text: list[str] = []


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", [], None)
        self.cur = self.root
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag in ("script", "style"):
            self.skip += 1
        if tag not in VOID:
            self.cur = node

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.cur.text.append(data)


def walk(n):
    yield n
    for c in n.children:
        yield from walk(c)


def text_of(n):
    return " ".join(" ".join(x.text) for x in walk(n)).strip()


def shape(n):
    """Tag sequence of a box's children: boxes with the same shape are the same component."""
    return tuple(c.tag for c in n.children)


def in_product_ui(n):
    """Rebuilt product UI (an app's own feed) repeats by nature: mark its root with data-product-ui."""
    while n is not None:
        if "data-product-ui" in n.attrs:
            return True
        n = n.parent
    return False


def card_grids(root):
    found = []
    for parent in walk(root):
        if in_product_ui(parent):
            continue
        groups: dict[tuple, list[Node]] = {}
        for c in parent.children:
            if c.tag in BOXES and c.attrs.get("class"):
                groups.setdefault((c.tag, c.attrs["class"].strip(), shape(c)), []).append(c)
        for (tag, cls, _), boxes in groups.items():
            if len(boxes) >= 3 and all(len(text_of(b)) >= 12 for b in boxes):
                found.append(f'{len(boxes)} <{tag} class="{cls}"> boxes of the same shape, first: "{text_of(boxes[0])[:60]}"')
    return found


def units(root):
    """Visible text units: the text of each element that holds text directly."""
    for n in walk(root):
        if n.tag in ("script", "style", "code", "pre"):
            continue
        t = re.sub(r"\s+", " ", " ".join(n.text)).strip()
        if t:
            yield t


def audit_file(path, facts, only):
    try:
        src = open(path, encoding="utf-8").read()
    except OSError as exc:
        raise SystemExit(f"no such file: {exc}")
    off = set(re.findall(r"errata-disable-file\s+([\w-]+)", src))
    tree = Tree()
    tree.feed(src)
    root = tree.root
    visible = html.unescape(" ".join(units(root)))
    out = []

    def add(rule, msg):
        if rule not in off and (not only or rule in only):
            out.append({"file": path, "rule": rule, "severity": RULES[rule][0], "message": msg})

    for g in card_grids(root):
        add("break-card-grid", g)
    regions = [n for n in walk(root) if "data-product-ui" in n.attrs and not in_product_ui(n.parent)]
    if len(regions) > 1:
        add("break-product-ui", f"{len(regions)} separate data-product-ui regions; rebuild the product once, as one object")
    h2 = sum(1 for n in walk(root) if n.tag == "h2")
    sections = sum(1 for n in walk(root) if n.tag == "section" and any(c.tag in ("h2", "h3") for c in n.children)
                   and any(c.tag == "p" for c in n.children))
    if h2 >= 4 or sections >= 4:
        add("break-article", f"{h2} <h2>, {sections} heading-and-paragraph sections")
    for t in units(root):
        if len(re.findall(r"[.!?](\s|$)", t)) > 2:
            add("break-long-unit", f'"{t[:70]}…"')
    if MOTION.search(src) and "prefers-reduced-motion" not in src:
        add("break-reduced-motion", "animates, with no prefers-reduced-motion rule")
    for m in sorted({m.group(0) for m in SECURITY.finditer(visible)}):
        add("break-security", f'"{m}" on the page')
    for m in sorted({m.group(0) for m in INTERNALS.finditer(visible)}):
        add("break-internals", f'"{m}" on the page')
    for m in sorted({m.group(0) for m in PLACEHOLDER.finditer(visible)}):
        add("break-placeholder", f'"{m}" on the page')
    for n in walk(root):
        if n.tag == "img" and "alt" not in n.attrs:
            add("break-alt-text", f'<img src="{n.attrs.get("src", "")[:60]}"> has no alt')
    if facts is not None:
        allowed = set()
        for x in re.findall(r"\d[\d,.]*\d|\d", facts):
            x = x.replace(",", "")
            allowed.add(x)
            try:  # a source value shown rounded (7.654 -> 7.7, 8) is the same fact
                v = float(x)
            except ValueError:
                continue
            if "." in x:
                allowed.update({f"{v:.1f}", f"{v:.2f}", str(round(v))})
        nums = {x.rstrip(".,").replace(",", "") for x in re.findall(r"(?<![\w#-])\d[\d,.]*", visible)}
        invented = sorted(x for x in nums if len(x) > 1 and x not in allowed)
        if invented:
            add("break-invented-number", ", ".join(invented[:12]))
    return out


SKIP_DIRS = {".git", "node_modules", "build", "dist", ".build", "DerivedData", "Pods"}


def read_sources(paths):
    """Text of every source file: a folder is read recursively, binaries and big files skipped."""
    out = []
    for p in paths:
        if os.path.isfile(p):
            out.append(open(p, encoding="utf-8", errors="ignore").read())
            continue
        if not os.path.isdir(p):
            raise OSError(p)
        for d, dirs, files in os.walk(p):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
            for f in files:
                fp = os.path.join(d, f)
                try:
                    if os.path.getsize(fp) > 2_000_000:
                        continue
                    with open(fp, "rb") as fh:
                        raw = fh.read()
                except OSError:
                    continue
                if b"\0" in raw[:4096]:
                    continue
                out.append(raw.decode("utf-8", errors="ignore"))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--facts", action="append", default=[])
    ap.add_argument("--only", action="append", default=[])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list-rules", action="store_true")
    args = ap.parse_args(argv)
    if args.list_rules:
        for k, (s, d) in RULES.items():
            print(f"{k:24} {s:8} {d}")
        return 0
    unknown = set(args.only) - set(RULES)
    if unknown or not args.paths:
        print(f"unknown rule: {', '.join(sorted(unknown))}" if unknown else "give a page to audit", file=sys.stderr)
        return 1
    facts = None
    if args.facts:
        try:
            facts = read_sources(args.facts)
        except OSError as exc:
            print(f"no such file: {exc}", file=sys.stderr)
            return 1
    items = [f for p in args.paths for f in audit_file(p, facts, set(args.only))]
    if args.json:
        print(json.dumps({"files": len(args.paths), "findings": items}, ensure_ascii=False, indent=2))
    else:
        for i in items:
            print(f"{i['file']}: {i['severity']} [{i['rule']}] {i['message']}")
        print(f"\nAudit: {len(args.paths)} files, {len(items)} findings")
    return 2 if any(i["severity"] == "error" for i in items) else 0


if __name__ == "__main__":
    sys.exit(main())
