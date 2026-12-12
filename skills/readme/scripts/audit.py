#!/usr/bin/env python3
"""Mechanical README checks: files, SVGs, anchors, alt text, duplication. No network, no model.

Usage:
  audit.py [paths...]          README files, or folders holding a README.md (default: ./README.md)
  --only RULE                  run one rule (repeatable)
  --json | --github            output format (default: text)
  --strict                     warnings also fail
  --list-rules                 print the rules and exit

Exit status: 0 clean, 2 findings that fail, 1 usage error.

Silence a rule on one line with `<!-- errata-disable <rule-id> -->` on
that line or the line above, or for the whole file with
`<!-- errata-disable-file <rule-id> -->`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict
from urllib.parse import unquote

RULES = {
    "readme-missing-file": ("error", "Every local src, srcset and link target exists on disk"),
    "readme-svg-invalid": ("error", "Every referenced SVG parses as XML"),
    "readme-svg-emoji": ("error", "No emoji and no &nbsp; inside an SVG (they do not render in <img>)"),
    "readme-theme-swap": ("error", "No light/dark swap by system theme (<picture> prefers-color-scheme, or inside an SVG): it ignores the reader's GitHub theme"),
    "readme-theme-contrast": ("error", "A local SVG with no opaque background keeps every colour at 3:1 on both #ffffff and #0d1117"),
    "readme-number-repeat": ("warning", "A number (3+ digits, or with a unit or %) appears once outside code"),
    "readme-install-once": ("warning", "Install commands (in code blocks) live in one section"),
    "readme-toc-and-badges": ("error", "A table of contents or navigation badges, not both"),
    "readme-one-hero": ("error", "One hero above the first section: banner, hero SVG or <picture>, not two"),
    "readme-anchor": ("error", "Every #anchor link matches a heading or an explicit anchor"),
    "readme-alt-text": ("error", "Every <img> has an alt attribute (alt=\"\" for decoration)"),
    "readme-mermaid-type": ("error", "Every mermaid block starts with a known diagram type"),
    "readme-decoration": ("warning", "No generated banners, navigation badges, emoji headings or journey diagrams"),
    "readme-fold-stack": ("warning", "No more than 4 folded <details> in a row with nothing visual between them"),
    "readme-table-chart": ("warning", "A visible table of numbers (4+ rows, a numeric column) has a chart or image in its section"),
    "readme-wall": ("warning", "No section shows more than 150 words of prose outside <details>"),
    "readme-licence": ("warning", "A licence section that says what a reader may do and must keep, not only a link"),
    "readme-credit": ("warning", "A creator line (Created by, Made by, Maintained by) naming who made the project"),
}

MERMAID_TYPES = {
    "flowchart", "graph", "sequenceDiagram", "classDiagram", "stateDiagram", "stateDiagram-v2", "erDiagram",
    "journey", "gantt", "pie", "quadrantChart", "requirementDiagram", "gitGraph", "C4Context", "C4Container",
    "C4Component", "C4Dynamic", "C4Deployment", "mindmap", "timeline", "zenuml", "sankey-beta", "xychart-beta",
    "block-beta", "packet-beta", "kanban", "architecture-beta", "radar-beta", "treemap-beta",
}
INSTALL = re.compile(
    r"\b(brew install|npm (?:i|install)\b|yarn (?:global )?add|pnpm add|cargo install|pipx? install|pip3 install|"
    r"go install|gem install|apt(?:-get)? install|npx skills add)|curl\b[^\n|]*\|\s*(?:ba)?sh\b"
)
NUMBER = re.compile(
    r"(?<![\w.#/-])(\d{1,3}(?:,\d{3})+|\d{3,}|\d+(?:\.\d+)?\s?(?:%|ms|MB|GB|KB|TB|k\b|×|x\b))(?![\w.-]*\d)"
)


class Findings:
    def __init__(self, only):
        self.only = set(only or [])
        self.items = []

    def wants(self, rule):
        return not self.only or rule in self.only


class Readme:
    def __init__(self, path):
        self.path = path
        self.dir = os.path.dirname(os.path.abspath(path))
        self.text = open(path, encoding="utf-8").read()
        self.lines = self.text.split("\n")
        self.file_disabled = set(re.findall(r"(?:errata|claude-skills)-disable-file\s+([a-z0-9-]+)", self.text))
        self.in_code = []  # per line: True inside a fenced block (fence lines included)
        self.fences = []   # (lang, start_line, [lines])
        fence = None
        for n, line in enumerate(self.lines, 1):
            m = re.match(r"\s*(```+|~~~+)\s*([\w-]*)", line)
            if fence is None and m:
                fence = (m.group(1), m.group(2).lower(), n, [])
                self.in_code.append(True)
            elif fence is not None:
                self.in_code.append(True)
                if line.strip().startswith(fence[0]):
                    self.fences.append((fence[1], fence[2], fence[3]))
                    fence = None
                else:
                    fence[3].append(line)
            else:
                self.in_code.append(False)

    def disabled(self, rule, line):
        if rule in self.file_disabled:
            return True
        for n in (line, line - 1):
            if 1 <= n <= len(self.lines) and re.search(rf"(?:errata|claude-skills)-disable\s+{re.escape(rule)}\b", self.lines[n - 1]):
                return True
        return False

    def prose(self):
        """(line number, text) outside code fences, with inline code removed."""
        for n, line in enumerate(self.lines, 1):
            if not self.in_code[n - 1]:
                yield n, re.sub(r"`[^`]*`", "", line)

    def headings(self):
        """(line, level, text) for markdown and HTML headings outside code."""
        out = []
        for n, line in self.prose():
            m = re.match(r"\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if m:
                out.append((n, len(m.group(1)), self.lines[n - 1].lstrip("# ").rstrip("# ").strip()))
            for h in re.finditer(r"<h([1-6])[^>]*>(.*?)</h\1>", line, re.I):
                out.append((n, int(h.group(1)), h.group(2)))
        return out


def add(f, r, rule, line, message):
    if f.wants(rule) and not r.disabled(rule, line):
        f.items.append({"rule": rule, "severity": RULES[rule][0], "file": r.path, "line": line, "message": message})


def is_local(target):
    return target and not re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#|data:)", target, re.I)


def references(r):
    """(line, target) for every local file the README points at, outside code."""
    out = []
    for n, line in r.prose():
        for m in re.finditer(r"\b(?:src|href)\s*=\s*\"([^\"]+)\"", line):
            out.append((n, m.group(1)))
        for m in re.finditer(r"\bsrcset\s*=\s*\"([^\"]+)\"", line):
            for part in m.group(1).split(","):
                if part.strip():
                    out.append((n, part.strip().split()[0]))
        for m in re.finditer(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)", line):
            out.append((n, m.group(1)))
    return [(n, t) for n, t in out if is_local(t)]


def resolve(r, target):
    clean = unquote(target.split("#")[0].split("?")[0])
    return os.path.normpath(os.path.join(r.dir, clean.lstrip("/") if clean.startswith("/") else clean))


def check_files(f, r):
    svgs = {}
    for n, target in references(r):
        path = resolve(r, target)
        if not os.path.exists(path):
            add(f, r, "readme-missing-file", n, f"{target} does not exist")
        elif path.lower().endswith(".svg"):
            svgs.setdefault(path, (n, target))
    for path, (n, target) in svgs.items():
        raw = open(path, encoding="utf-8", errors="replace").read()
        try:
            ET.fromstring(raw.encode("utf-8"))
        except ET.ParseError as exc:
            add(f, r, "readme-svg-invalid", n, f"{target}: {exc}")
        problems = []
        if "&nbsp;" in raw:
            problems.append("&nbsp;")
        emoji = sorted({ch for ch in raw if ord(ch) >= 0x2600 and unicodedata.category(ch) in ("So", "Sk", "Cn")
                        or 0x1F000 <= ord(ch) <= 0x1FAFF})
        if emoji:
            problems.append("emoji " + " ".join(emoji))
        if problems:
            add(f, r, "readme-svg-emoji", n, f"{target}: {', '.join(problems)}; use numeric entities or text")
        if re.search(r"prefers-color-scheme\s*:\s*dark", raw):
            add(f, r, "readme-theme-swap", n, f"{target} switches colours with prefers-color-scheme, which follows the "
                "reader's system, not their GitHub theme; use one set of colours that reads on both")
        weak = theme_contrast_problems(raw)
        if weak:
            add(f, r, "readme-theme-contrast", n, f"{target} has no background of its own and " + "; ".join(weak) +
                "; darken or lighten to 3:1 on both, or draw an opaque background")
    for n, line in r.prose():
        if re.search(r"<source\b[^>]*prefers-color-scheme", line, re.I):
            add(f, r, "readme-theme-swap", n, "<picture> dark source follows the reader's system, not their GitHub theme; "
                "with GitHub on Light and the system dark, the dark image lands on a white page. Use one image that reads on both")


NAMED_COLOURS = {"black": "#000000", "white": "#ffffff", "red": "#ff0000", "gray": "#808080", "grey": "#808080",
                 "silver": "#c0c0c0", "navy": "#000080", "blue": "#0000ff", "green": "#008000", "orange": "#ffa500",
                 "currentcolor": "#000000"}
BACKGROUNDS = {"white": "#ffffff", "GitHub dark": "#0d1117"}


def _rgb(value):
    v = (value or "").strip().lower()
    v = NAMED_COLOURS.get(v, v)
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", v)
    if m:
        h = m.group(1)
        h = "".join(c * 2 for c in h) if len(h) == 3 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*([\d.]+))?\s*\)", v)
    if m and (m.group(4) is None or float(m.group(4)) > 0.5):
        return tuple(int(m.group(i)) for i in (1, 2, 3))
    return None


def _luminance(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast(a, b):
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def theme_contrast_problems(raw):
    """Colours below 3:1 on white or GitHub dark, for an SVG that draws no opaque background of its own."""
    try:
        root = ET.fromstring(raw.encode("utf-8"))
    except ET.ParseError:
        return []
    local = lambda el: el.tag.rsplit("}", 1)[-1]
    vb = [float(x) for x in re.split(r"[\s,]+", root.get("viewBox", "").strip()) if x] or \
         [0, 0, float(re.sub(r"[^\d.]", "", root.get("width", "0")) or 0), float(re.sub(r"[^\d.]", "", root.get("height", "0")) or 0)]
    w, h = (vb[2], vb[3]) if len(vb) == 4 else (0, 0)

    def paint(el, prop):
        style = dict(kv.split(":", 1) for kv in (el.get("style") or "").split(";") if ":" in kv)
        return (style.get(prop) or el.get(prop) or "").strip()

    for el in root.iter():
        if local(el) == "rect" and w and h:
            try:
                rw = float(el.get("width", "0").rstrip("%")) * (w / 100 if el.get("width", "").endswith("%") else 1)
                rh = float(el.get("height", "0").rstrip("%")) * (h / 100 if el.get("height", "").endswith("%") else 1)
            except ValueError:
                continue
            if rw >= 0.9 * w and rh >= 0.9 * h and _rgb(paint(el, "fill") or "#000000"):
                return []  # draws its own background, a card: judged by its render, not here
    colours = set()
    for el in root.iter():
        if local(el) in ("style", "title", "desc", "defs", "linearGradient", "radialGradient", "stop", "mask", "clipPath"):
            continue
        for prop in ("fill", "stroke"):
            c = _rgb(paint(el, prop))
            if c:
                colours.add(c)
    for style in root.iter():
        if local(style) == "style" and style.text:
            css = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", style.text)
            for m in re.finditer(r"(?:fill|stroke)\s*:\s*([^;}]+)", css):
                c = _rgb(m.group(1))
                if c:
                    colours.add(c)
    out = []
    for c in sorted(colours):
        low = {name: _contrast(c, _rgb(bg)) for name, bg in BACKGROUNDS.items()}
        bad = [f"{v:.1f}:1 on {name}" for name, v in low.items() if v < 3]
        if bad:
            out.append("#%02x%02x%02x is " % c + " and ".join(bad))
    return out


def check_numbers(f, r):
    seen = defaultdict(list)
    for n, line in r.prose():
        text = re.sub(r"<[^>]+>", " ", line)
        text = re.sub(r"\]\([^)]*\)", "]", text)
        text = re.sub(r"https?://\S+", " ", text)
        text = re.sub(r"\bv?\d+\.\d+(?:\.\d+)+\b", " ", text)
        for m in NUMBER.finditer(text):
            value = m.group(1).replace(" ", "")
            if re.fullmatch(r"(19|20)\d\d", value):
                continue
            seen[value].append(n)
    for value, lines in seen.items():
        if len(lines) > 1:
            add(f, r, "readme-number-repeat", lines[1], f'"{value}" appears {len(lines)} times (lines {", ".join(map(str, lines))}); keep one')


def sections(r):
    heads = [(n, t) for n, lvl, t in r.headings() if lvl <= 3]
    def section_of(line):
        name = "(top)"
        for n, t in heads:
            if n <= line:
                name = t
        return name
    return section_of


def check_install(f, r):
    section_of = sections(r)
    where = defaultdict(list)
    for n, line in enumerate(r.lines, 1):
        if r.in_code[n - 1] and INSTALL.search(line):
            where[section_of(n)].append(n)
    if len(where) > 1:
        first = min(where.items(), key=lambda kv: kv[1][0])
        for name, lines in where.items():
            if name != first[0]:
                add(f, r, "readme-install-once", lines[0],
                    f'install command in "{name}" and in "{first[0]}" (line {first[1][0]}); keep one section')


def check_toc_badges(f, r):
    badges = [n for n, line in r.prose()
              if re.search(r"<a\s[^>]*href=\"#[^\"]+\"[^>]*>\s*<img", line) or re.search(r"\[!\[[^\]]*\]\([^)]*\)\]\(#", line)]
    toc, run = None, []
    for n, line in r.prose():
        if re.match(r"\s*(?:[-*+]|\d+\.)\s+\[[^\]]+\]\(#", line):
            run.append(n)
            if len(run) >= 4 and toc is None:
                toc = run[0]
        else:
            run = []
    for n, _, t in r.headings():
        if re.search(r"\b(table of contents|contents|toc)\b", t, re.I):
            toc = toc or n
    if toc and len(badges) >= 2:
        add(f, r, "readme-toc-and-badges", toc, f"table of contents at line {toc} and {len(badges)} lines of navigation badges (line {badges[0]}); keep one")


def check_hero(f, r):
    first_h2 = next((n for n, lvl, _ in r.headings() if lvl == 2), len(r.lines) + 1)
    kinds = {}
    for n, line in r.prose():
        if n >= first_h2:
            break
        if "capsule-render" in line and "section=footer" not in line:
            kinds.setdefault("capsule-render banner", n)
        if re.search(r"<picture\b", line, re.I):
            kinds.setdefault("<picture>", n)
        if re.search(r"(?:src|srcset)=\"[^\"]*hero[^\"]*\.svg|\]\([^)]*hero[^)]*\.svg\)", line, re.I):
            kinds.setdefault("hero SVG", n)
    if len(kinds) > 1:
        n = sorted(kinds.values())[1]
        add(f, r, "readme-one-hero", n, f"{len(kinds)} heroes before the first section: {', '.join(kinds)}; keep one")


def slug(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").replace("*", "")
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)
    out = []
    for ch in text.lower():
        cat = unicodedata.category(ch)
        if ch in (" ", "-"):
            out.append("-" if ch == " " else ch)
        elif cat[0] in "LMN" or cat == "Pc":
            out.append(ch)
    return "".join(out)


def check_anchors(f, r):
    targets, counts = set(), defaultdict(int)
    for _, _, text in r.headings():
        s = slug(text)
        targets.add(s if counts[s] == 0 else f"{s}-{counts[s]}")
        counts[s] += 1
    for m in re.finditer(r"<a\s[^>]*(?:name|id)\s*=\s*\"([^\"]+)\"", r.text):
        targets.add(m.group(1))
    for m in re.finditer(r"\bid\s*=\s*\"([^\"]+)\"", r.text):
        targets.add(m.group(1))
    for n, line in r.prose():
        for m in re.finditer(r"(?:href=\"|\]\()#([^\")\s]+)", line):
            anchor = unquote(m.group(1))
            if anchor not in targets and anchor.lower() not in targets:
                add(f, r, "readme-anchor", n, f"#{anchor} matches no heading or anchor")


def check_alt(f, r):
    for n, line in r.prose():
        for m in re.finditer(r"<img\b[^>]*>", line, re.I):
            if not re.search(r"\balt\s*=", m.group(0), re.I):
                src = re.search(r"src=\"([^\"]+)\"", m.group(0))
                add(f, r, "readme-alt-text", n, f"<img {src.group(1) if src else ''}> has no alt; describe it, or alt=\"\" if decorative")


def check_mermaid(f, r):
    for lang, start, body in r.fences:
        if lang != "mermaid":
            continue
        lines = [l.strip() for l in body if l.strip() and not l.strip().startswith("%%")]
        if lines and lines[0] == "---":
            end = next((i for i, l in enumerate(lines[1:], 1) if l == "---"), len(lines) - 1)
            lines = lines[end + 1:]
        first = lines[0].split()[0] if lines else ""
        if first not in MERMAID_TYPES:
            add(f, r, "readme-mermaid-type", start, f"mermaid block starts with {first or 'nothing'!r}, not a diagram type")


def check_decoration(f, r):
    """Decoration that carries no fact about the project."""
    for n, line in r.prose():
        if re.search(r"capsule-render\.vercel\.app|readme-typing-svg|readme-header", line, re.I):
            add(f, r, "readme-decoration", n, "generated banner; show the project instead (a screenshot, real output)")
        if re.search(r"<a\s+href=\"#[^\"]*\"[^>]*>\s*<img[^>]+style=for-the-badge", line, re.I):
            add(f, r, "readme-decoration", n, "badge used as navigation; plain headings are enough")
    for n, _, text in r.headings():
        if any(ord(ch) >= 0x2600 and unicodedata.category(ch) == "So" or 0x1F000 <= ord(ch) <= 0x1FAFF for ch in text):
            add(f, r, "readme-decoration", n, f'emoji in heading "{text}"')
    for n, line in enumerate(r.lines, 1):
        if line.strip() == "journey" and n > 1 and r.lines[n - 2].strip().startswith("```mermaid"):
            add(f, r, "readme-decoration", n, "journey diagram: its scores are invented; describe the real flow instead")


FOLD_LIMIT = 4
WALL_WORDS = 150
NUMERIC_CELL = re.compile(r"^[~≈<>]?\s*\d[\d,.]*\s*(?:%|k|s|ms|x|×|MB|KB|GB)?(?:\s*(?:/|of)\s*\d[\d,.]*)?$|^(?:all|none|—|-)$", re.I)


def visible_lines(r):
    """Per line: True when a reader sees it without opening anything.

    Lines inside a closed <details> (no `open`) are hidden; the <summary>
    line itself stays visible. Code fences count as visible.
    """
    out, stack = [], []
    for n, line in enumerate(r.lines, 1):
        code = r.in_code[n - 1]
        if not code and re.match(r"\s*<details\b", line, re.I):
            out.append(all(stack))
            stack.append(bool(re.search(r"<details\b[^>]*\bopen\b", line, re.I)))
            continue
        if not code and re.match(r"\s*</details>", line, re.I):
            if stack:
                stack.pop()
            out.append(all(stack))
            continue
        hidden = not all(stack)
        if hidden and not code and re.match(r"\s*<summary\b", line, re.I) and all(stack[:-1]):
            hidden = False
        out.append(not hidden)
    return out


def check_fold_stack(f, r):
    """Folded blocks one after another: a list of headings, not a section."""
    vis = visible_lines(r)
    run, start, depth, i = 0, 0, 0, 0
    lines = r.lines
    while i < len(lines):
        line = lines[i]
        if r.in_code[i]:
            run = 0
            i += 1
            continue
        if re.match(r"\s*<details\b", line, re.I) and vis[i]:
            closed = not re.search(r"<details\b[^>]*\bopen\b", line, re.I)
            # skip to the matching </details>
            depth, j = 0, i
            while j < len(lines):
                if not r.in_code[j]:
                    depth += len(re.findall(r"<details\b", lines[j], re.I))
                    depth -= len(re.findall(r"</details>", lines[j], re.I))
                if depth <= 0:
                    break
                j += 1
            if closed:
                if run == 0:
                    start = i + 1
                run += 1
                if run == FOLD_LIMIT + 1:
                    add(f, r, "readme-fold-stack", start,
                        f"more than {FOLD_LIMIT} folded blocks in a row; show the point as a visual (a table, chart or image) and fold less")
            else:
                run = 0
            i = j + 1
            continue
        stripped = line.strip()
        if stripped and not re.match(r"<(?:a\s+name|br|/?p)\b[^>]*>\s*(?:</a>)?$", stripped, re.I):
            run = 0
        i += 1


def section_bounds(r):
    """(start, end, title) for the hero (before the first ## heading) and each ## section, 1-based inclusive."""
    heads = [n for n, level, _ in r.headings() if level <= 2 and not r.lines[n - 1].lstrip().startswith("<h1")]
    heads = [n for n in heads if re.match(r"\s{0,3}##\s", r.lines[n - 1]) or re.match(r"\s*<h2", r.lines[n - 1], re.I)]
    bounds, prev, title = [], 1, "(top of the README)"
    for n in heads:
        bounds.append((prev, n - 1, title))
        prev, title = n, r.lines[n - 1].strip("# ").strip()
    bounds.append((prev, len(r.lines), title))
    return bounds


def has_visual(r, a, b):
    for n in range(a, b + 1):
        line = r.lines[n - 1]
        if re.search(r"<img\b|<picture\b|!\[[^\]]*\]\(", line, re.I) or re.match(r"\s*```+\s*mermaid", line):
            return True
    return False


def check_table_chart(f, r):
    """Numbers compared in a table are a chart's job."""
    vis = visible_lines(r)
    for a, b, title in section_bounds(r):
        if has_visual(r, a, b):
            continue
        n = a
        while n <= b:
            line = r.lines[n - 1]
            if vis[n - 1] and not r.in_code[n - 1] and line.lstrip().startswith("|") and n < b \
                    and re.match(r"\s*\|?\s*:?-{3,}", r.lines[n]):
                start, rows, m = n, [], n + 2
                while m <= b and r.lines[m - 1].lstrip().startswith("|"):
                    rows.append([c.strip() for c in r.lines[m - 1].strip().strip("|").split("|")])
                    m += 1
                cols = max((len(x) for x in rows), default=0)
                numeric = 0
                for c in range(1, cols):
                    cells = [x[c] for x in rows if c < len(x) and x[c]]
                    plain = [re.sub(r"[*_`]", "", x) for x in cells]
                    if cells and sum(bool(NUMERIC_CELL.match(x)) for x in plain) >= 0.8 * len(cells):
                        numeric += 1
                if len(rows) >= 4 and numeric >= 1:
                    add(f, r, "readme-table-chart", start,
                        f'section "{title}" compares numbers in a {len(rows)}-row table with no chart; draw it (svg command) and keep the table folded')
                n = m
                continue
            n += 1


def check_wall(f, r):
    """Too much visible prose in one section."""
    vis = visible_lines(r)
    for a, b, title in section_bounds(r):
        words, first = 0, None
        for n in range(a, b + 1):
            line = r.lines[n - 1]
            s = line.strip()
            if not vis[n - 1] or r.in_code[n - 1] or not s:
                continue
            if s.startswith(("|", ">", "<", "#", "![", "[!")):
                continue
            count = len(re.findall(r"[A-Za-z\u00C0-\u024F\u0B80-\u0BFF']+", re.sub(r"`[^`]*`|\]\([^)]*\)", " ", s)))
            if count and first is None:
                first = n
            words += count
        if words > WALL_WORDS:
            add(f, r, "readme-wall", first or a,
                f'section "{title}" shows {words} words of prose; lead with a visual and fold the rest in <details>')


def check_licence(f, r):
    heads = r.headings()
    lic = [(n, lvl) for n, lvl, text in heads if re.search(r"\blicen[cs]e\b", text, re.I)]
    has_file = any(os.path.exists(os.path.join(r.dir, x)) for x in ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING"))
    if not lic:
        if has_file:
            add(f, r, "readme-licence", 1, "no licence section, though the project has a licence file; say what a reader may do and must keep")
        return
    n, lvl = lic[-1]
    end = next((m for m, l2, _ in heads if m > n and l2 <= lvl), len(r.lines) + 1)
    body = " ".join(text for m, text in r.prose() if n < m < end)
    words = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<[^>]+>", " ", body))
    words = [w for w in re.findall(r"[A-Za-z][\w.'-]*", words)]
    if len(words) < 8:
        add(f, r, "readme-licence", n, "licence section is only a name or a link; say what a reader may do and must keep "
            "(and any upstream work it started from)")


def check_credit(f, r):
    if not any(re.search(r"\b(created|made|written|built|designed|maintained|developed)\s+(with[^.]*?)?by\s+\S", t, re.I)
               for _, t in r.prose()):
        add(f, r, "readme-credit", len(r.lines), 'no creator line; end with "Created by <name>", linked to their site or profile')


CHECKS = [check_files, check_numbers, check_install, check_toc_badges, check_hero, check_anchors, check_alt,
          check_mermaid, check_decoration, check_fold_stack, check_table_chart, check_wall, check_licence, check_credit]


def collect(paths):
    out = []
    for p in paths or ["README.md"]:
        if os.path.isdir(p):
            cand = [os.path.join(p, n) for n in os.listdir(p) if n.lower() == "readme.md"]
            if not cand:
                raise FileNotFoundError(os.path.join(p, "README.md"))
            out.extend(cand)
        elif os.path.isfile(p):
            out.append(p)
        else:
            raise FileNotFoundError(p)
    return out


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
    ap.add_argument("--only", action="append")
    ap.add_argument("--json", action="store_const", const="json", dest="fmt")
    ap.add_argument("--github", action="store_const", const="github", dest="fmt")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--list-rules", action="store_true")
    args = ap.parse_args(argv)
    if args.list_rules:
        if args.fmt == "json":
            print(json.dumps({k: {"severity": s, "description": d} for k, (s, d) in RULES.items()}, indent=2))
        else:
            for k, (s, d) in RULES.items():
                print(f"{k:24} {s:8} {d}")
        return 0
    unknown = set(args.only or []) - set(RULES)
    if unknown:
        print(f"unknown rule: {', '.join(sorted(unknown))}", file=sys.stderr)
        return 1
    try:
        files = collect(args.paths)
    except FileNotFoundError as exc:
        print(f"no such file: {exc}", file=sys.stderr)
        return 1
    f = Findings(args.only)
    for path in files:
        r = Readme(path)
        for check in CHECKS:
            check(f, r)
    return report(f, len(files), args.fmt or "text", args.strict)


if __name__ == "__main__":
    sys.exit(main())
