#!/usr/bin/env python3
"""Mechanical localization checks for Apple string files. No network, no model.

Reads .xcstrings, .strings and .stringsdict. Locales come from the String
Catalog itself or from the enclosing <locale>.lproj folder.

Usage:
  audit.py [paths...]          files or folders (default: current folder)
  --source LOCALE              source locale for .lproj files (default: en, else Base)
  --keep TERM                  a name that stays as-is, added to the built-in Do-Not-Translate list (repeatable)
  --keep-file FILE             one such term per line
  --only RULE                  run one rule (repeatable)
  --json | --github            output format (default: text)
  --strict                     warnings also fail
  --list-rules                 print the rules and exit

Exit status: 0 clean, 2 findings that fail, 1 usage error.

Silence a rule for one entry with a comment containing
`errata-disable <rule-id>` (the comment above a .strings entry, or the
key's comment in a String Catalog), or for a whole file with
`errata-disable-file <rule-id>` anywhere in it.
"""
from __future__ import annotations

import argparse
import json
import os
import plistlib
import re
import sys
import unicodedata
from collections import Counter, defaultdict

RULES = {
    "l10n-specifiers": ("error", "Each translation keeps the source's format specifiers (%@, %d, %lld, %1$@ ...)"),
    "l10n-positional": ("error", "Reordered specifiers must be positional (%1$@, %2$d)"),
    "l10n-latin-in-tamil": ("error", "No Latin letters in a Tamil string outside specifiers, unit symbols and kept names"),
    "l10n-tamil-script": ("error", "Tamil strings use Tamil script only: no Devanagari, Cyrillic or other scripts"),
    "l10n-tamil-unit-transliteration": ("error", "Unit symbols stay in Latin; never ஹெர்ட்ஸ், கிலோஹெர்ட்ஸ், டெசிபெல்"),
    "l10n-de-ch-eszett": ("error", "No ß in Swiss German (de-CH); write ss"),
    "l10n-plural-categories": ("error", "Plural variants cover every CLDR category the locale needs"),
    "l10n-key-parity": ("error", "Every source key exists in every target locale, and no target has extra keys"),
    "l10n-length": ("warning", "A short label stays within its length budget: source +30% (de, es), +60% (ta), +20% (en)"),
    "l10n-untranslated": ("warning", "Target string identical to the source (check it is a name or symbol)"),
    "l10n-fixed-room": ("warning", "A label in fixed room (tab item, segment, fixed width, one line, toolbar): see it on screen in every locale"),
}

SPECIFIER = re.compile(
    r"%(?:(\d+)\$)?(?:#@[A-Za-z0-9_]+@|[-+ #0']*\d*(?:\.\d+)?(?:hh|h|ll|l|q|z|t|j|L)?[@dDiuUxXoOfFeEgGcCsSpaA])"
)
UNIT_SYMBOLS = ["kHz", "MHz", "GHz", "Hz", "dB", "dBFS", "ms", "µs", "KB", "MB", "GB", "TB", "kbps", "Mbps", "Gbps",
                "fps", "bpm", "px", "pt", "°C", "°F", "km", "kg", "mm", "cm"]
# The skill's Do-Not-Translate list (brand, framework and product names); --keep adds to it.
DO_NOT_TRANSLATE = ["Apple Watch", "Apple TV", "Logic Pro", "AirPlay", "AirPods", "HomePod", "iPhone", "iPad", "macOS",
                    "iOS", "iPadOS", "watchOS", "visionOS", "Mac", "Apple", "Siri", "Bluetooth", "Wi-Fi", "USB",
                    "CoreAudio", "AVFoundation", "IOKit", "DriverKit"]
TAMIL_UNIT_TRANSLITERATIONS = ["கிலோஹெர்ட்ஸ்", "மெகாஹெர்ட்ஸ்", "ஹெர்ட்ஸ்", "டெசிபெல்"]
PLURAL_NEEDS = {"en": {"one", "other"}, "de": {"one", "other"}, "ta": {"one", "other"}, "es": {"one", "many", "other"}}
PLURAL_ALL = {"zero", "one", "two", "few", "many", "other"}


class Entry:
    def __init__(self, path, line, key, locale, value, variant="", disabled=None):
        self.path, self.line, self.key, self.locale, self.value = path, line, key, locale, value
        self.variant = variant
        self.disabled = disabled or set()


class Findings:
    def __init__(self, only):
        self.only = set(only or [])
        self.items = []
        self.file_disabled = {}

    def wants(self, rule):
        return not self.only or rule in self.only

    def add(self, rule, path, line, message, disabled=()):
        if not self.wants(rule) or rule in disabled or rule in self.file_disabled.get(path, set()):
            return
        self.items.append({"rule": rule, "severity": RULES[rule][0], "file": path, "line": line or 1, "message": message})


def lang_of(locale):
    return re.split(r"[-_]", locale)[0].lower()


def is_de_ch(locale):
    return re.fullmatch(r"de[-_]CH", locale, re.I) is not None


def disabled_in(text):
    return set(re.findall(r"(?:errata|claude-skills)-disable\s+([a-z0-9-]+)", text or ""))


def specifiers(value):
    out = []
    for m in SPECIFIER.finditer(value.replace("%%", "  ")):
        token = m.group(0)
        if token == "%%":
            continue
        pos = m.group(1)
        body = token[len(pos) + 2:] if pos else token[1:]
        body = re.sub(r"^[-+ #0']*\d*(?:\.\d+)?", "", body) if not body.startswith("#@") else body
        out.append((int(pos) if pos else None, body))
    return out


def line_of(text, needle, start=0):
    i = text.find(needle, start)
    return text.count("\n", 0, i) + 1 if i >= 0 else 1


# ---------- readers ----------

def read_text(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "utf-16"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1")


def locale_from_path(path):
    m = re.search(r"([^/\\]+)\.lproj[/\\]", path)
    return m.group(1) if m else None


def parse_strings(path, text):
    entries, i, n, line, comment = [], 0, len(text), 1, ""
    locale = locale_from_path(path)

    def read_quoted(j):
        nonlocal line
        assert text[j] == '"'
        j += 1
        buf = []
        while j < n and text[j] != '"':
            if text[j] == "\\" and j + 1 < n:
                nxt = text[j + 1]
                buf.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nxt, "\\" + nxt))
                j += 2
                continue
            if text[j] == "\n":
                line += 1
            buf.append(text[j])
            j += 1
        return "".join(buf), j + 1

    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end < 0 else end + 2
            comment += text[i:end]
            line += text.count("\n", i, end)
            i = end
        elif text.startswith("//", i):
            end = text.find("\n", i)
            end = n if end < 0 else end
            comment += text[i:end]
            i = end
        elif c == '"':
            start_line = line
            key, i = read_quoted(i)
            while i < n and text[i] in " \t\r\n=":
                if text[i] == "\n":
                    line += 1
                i += 1
            value = key
            if i < n and text[i] == '"':
                value, i = read_quoted(i)
            entries.append(Entry(path, start_line, key, locale, value, disabled=disabled_in(comment)))
            comment = ""
        else:
            i += 1
    return entries


def parse_stringsdict(path, text):
    locale = locale_from_path(path)
    try:
        data = plistlib.loads(text.encode("utf-8"))
    except Exception as exc:  # malformed plist is itself a finding for the reader
        raise ValueError(f"cannot parse plist: {exc}")
    entries, plural_sets = [], []
    for key, spec in data.items():
        line = line_of(text, f"<key>{key}</key>")
        if not isinstance(spec, dict):
            continue
        fmt = spec.get("NSStringLocalizedFormatKey", "")
        entries.append(Entry(path, line, key, locale, fmt, "format"))
        for var, rule in spec.items():
            if not isinstance(rule, dict) or rule.get("NSStringFormatSpecTypeKey") != "NSStringPluralRuleType":
                continue
            cats = {k for k in rule if k in PLURAL_ALL}
            plural_sets.append((path, line, key, locale, var, cats))
            for cat in cats:
                entries.append(Entry(path, line, key, locale, str(rule[cat]), f"{var}.{cat}"))
    return entries, plural_sets


def parse_xcstrings(path, text):
    data = json.loads(text)
    source = data.get("sourceLanguage", "en")
    entries, plural_sets, locales, keys = [], [], set(), {}
    for key, spec in data.get("strings", {}).items():
        if not key.strip() or spec.get("extractionState") == "stale":
            continue
        line = line_of(text, json.dumps(key, ensure_ascii=False) + " :")
        if line == 1:
            line = line_of(text, json.dumps(key, ensure_ascii=False))
        disabled = disabled_in(spec.get("comment", ""))
        keys[key] = (line, spec.get("shouldTranslate", True), disabled, set((spec.get("localizations") or {}).keys()))
        locs = spec.get("localizations") or {}
        if source not in locs:
            entries.append(Entry(path, line, key, source, key, "", disabled))
        for loc, body in locs.items():
            locales.add(loc)
            walk_xc(path, line, key, loc, body, "", disabled, entries, plural_sets)
    return source, entries, plural_sets, locales, keys


def walk_xc(path, line, key, loc, body, prefix, disabled, entries, plural_sets):
    unit = body.get("stringUnit")
    if unit is not None:
        entries.append(Entry(path, line, key, loc, unit.get("value", ""), prefix, disabled))
    for kind, variants in (body.get("variations") or {}).items():
        if kind == "plural":
            plural_sets.append((path, line, key, loc, prefix or "plural", set(variants.keys()), disabled))
        for name, sub in variants.items():
            walk_xc(path, line, key, loc, sub, f"{prefix}{'.' if prefix else ''}{kind}.{name}", disabled, entries, plural_sets)
    for sname, sub in (body.get("substitutions") or {}).items():
        walk_xc(path, line, key, loc, sub, f"{prefix}{'.' if prefix else ''}sub.{sname}", disabled, entries, plural_sets)


# ---------- checks ----------

def without_symbols(value, keep):
    """The value with specifiers, kept terms and unit symbols blanked out."""
    out = SPECIFIER.sub(" ", value.replace("%%", "  "))
    out = re.sub(r"(?<!\w)\.[a-z0-9]{2,5}\b", " ", out)  # file extensions
    out = re.sub(r"\$\{\w+\}", " ", out)  # App Intents parameter placeholders
    for term in sorted(keep, key=len, reverse=True):
        out = out.replace(term, " ")
    for sym in sorted(UNIT_SYMBOLS, key=len, reverse=True):
        out = re.sub(rf"(?<![A-Za-z]){re.escape(sym)}(?![A-Za-z])", " ", out)
    return out


def translatable(value, keep):
    """True when a string has words a translator would change: not a bare symbol, acronym or kept name."""
    words = re.findall(r"[^\W\d_]+", without_symbols(value, keep))
    return any(len(w) >= 3 and not w.isupper() for w in words)


def check_pair(f, src, tgt, keep):
    where = f'"{tgt.key}"{" " + tgt.variant if tgt.variant else ""} {tgt.locale}'
    s, t = specifiers(src.value), specifiers(tgt.value)
    if Counter(b for _, b in s) != Counter(b for _, b in t):
        f.add("l10n-specifiers", tgt.path, tgt.line,
              f"{where}: source has {' '.join('%' + b for _, b in s) or 'none'}, found {' '.join('%' + b for _, b in t) or 'none'}",
              tgt.disabled)
    elif [b for _, b in s] != [b for _, b in t] and any(p is None for p, _ in t):
        f.add("l10n-positional", tgt.path, tgt.line, f"{where}: specifiers reordered without positions; use %1$@, %2$d", tgt.disabled)
    check_length(f, src, tgt)
    if tgt.value and tgt.value == src.value and lang_of(tgt.locale) != lang_of(src.locale) and translatable(tgt.value, keep):
        f.add("l10n-untranslated", tgt.path, tgt.line, f"{where}: same as source: {tgt.value!r}", tgt.disabled)


LENGTH_BUDGET = {"de": 1.3, "es": 1.3, "ta": 1.6, "en": 1.2}

# Where each key renders, from --src: key -> room ("tab item", "segment", ... or "free").
ROOMS = {}
SOURCE_SEEN = {}
ROOM_MARKERS = [
    (r"\.tabItem\b|\bTab\s*\(", "tab item"),
    (r"pickerStyle\(\s*\.segmented", "segment"),
    (r"\.frame\(\s*width:\s*\d|\.frame\(\s*maxWidth:\s*\d", "fixed width"),
    (r"\.lineLimit\(\s*1\s*\)", "one line"),
    (r"ToolbarItem|\.toolbar\b", "toolbar"),
]


def find_rooms(src_dir, keys):
    """Classify each key by the SwiftUI code around its literal: fixed room, free, or unknown (not found)."""
    swift = []
    for root, dirs, names in os.walk(src_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("build", "DerivedData", "Pods")]
        swift += [os.path.join(root, n) for n in names if n.endswith(".swift")]
    texts = {p: read_text(p).splitlines() for p in swift}
    rooms = {}
    for key in keys:
        lit = '"' + key.replace("\\", "\\\\").replace('"', '\\"') + '"'
        found = None
        for p, lines in texts.items():
            for i, line in enumerate(lines):
                if lit not in line:
                    continue
                window = "\n".join(lines[max(0, i - 3): i + 8])
                whole = "\n".join(lines)
                for pattern, room in ROOM_MARKERS:
                    hay = whole if room == "segment" and "Picker" in window else window
                    if re.search(pattern, hay):
                        found = room
                        break
                found = found or "free"
                if found != "free":
                    break
            if found and found != "free":
                break
        if found:
            rooms[key] = found
    return rooms


def visible_length(value):
    """Characters a reader sees: specifiers dropped, non-spacing marks (the Tamil pulli) not counted."""
    text = re.sub(r"%(?:\d+\$)?[-+ #0]*\d*(?:\.\d+)?(?:hh|h|ll|l|q|z|t|j)?[@dDiuUxXoOfeEgGcCsSpaAF%]", "", value)
    return sum(1 for ch in text if unicodedata.category(ch) != "Mn")


def check_length(f, src, tgt):
    room = ROOMS.get(src.key)
    if room and room != "free":
        SOURCE_SEEN.setdefault(src.key, (src.path, src.line, room, set(), src.disabled))[3].add(tgt.locale)
    if room == "free":
        return  # the code gives it the full width; a character budget would only add noise
    factor = LENGTH_BUDGET.get(lang_of(tgt.locale or ""))
    n = visible_length(src.value)
    if not factor or not src.value or n > 30 or "\n" in src.value or src.value.rstrip().endswith((".", "!", "?")):
        return
    budget = int(n * factor + 0.999)
    got = visible_length(tgt.value)
    if got > budget and got - n >= 4:
        where = f'"{tgt.key}"{" " + tgt.variant if tgt.variant else ""} {tgt.locale}'
        room_note = f" in fixed room ({room})" if room else ""
        f.add("l10n-length", tgt.path, tgt.line,
              f"{where}: {got} characters for a {n}-character label (budget {budget}){room_note}; check it fits where it renders, or shorten",
              tgt.disabled)


def check_single(f, e, keep):
    lang = lang_of(e.locale or "")
    where = f'"{e.key}"{" " + e.variant if e.variant else ""} {e.locale}'
    if lang == "ta":
        stripped = without_symbols(e.value, keep)
        latin = re.findall(r"[A-Za-z]+", stripped)
        if latin:
            f.add("l10n-latin-in-tamil", e.path, e.line, f"{where}: Latin {', '.join(sorted(set(latin)))} in {e.value!r}", e.disabled)
        other = sorted({ch for ch in without_symbols(e.value, keep) if unicodedata.category(ch)[0] in "LM" and ord(ch) > 0x7F
                        and not 0x0B80 <= ord(ch) <= 0x0BFF and not 0xFE00 <= ord(ch) <= 0xFE0F
                        and ch not in "µ°\u200c\u200d"})
        if other:
            names = ", ".join(f"{ch} ({unicodedata.name(ch, 'U+%04X' % ord(ch))})" for ch in other)
            f.add("l10n-tamil-script", e.path, e.line, f"{where}: non-Tamil letters {names}", e.disabled)
        for term in TAMIL_UNIT_TRANSLITERATIONS:
            if term in e.value:
                f.add("l10n-tamil-unit-transliteration", e.path, e.line, f"{where}: {term} is a transliterated unit; keep the Latin symbol", e.disabled)
                break
    if is_de_ch(e.locale or "") and "ß" in e.value:
        f.add("l10n-de-ch-eszett", e.path, e.line, f"{where}: ß in {e.value!r}; Swiss German writes ss", e.disabled)


def check_plurals(f, plural_sets):
    for item in plural_sets:
        path, line, key, locale, var, cats = item[:6]
        disabled = item[6] if len(item) > 6 else set()
        need = PLURAL_NEEDS.get(lang_of(locale or ""), {"other"})
        missing = sorted(need - cats)
        if missing:
            f.add("l10n-plural-categories", path, line, f'"{key}" {var} {locale}: missing {", ".join(missing)}', disabled)


def pick_source(entries_by_loc, source):
    if source in entries_by_loc:
        return source
    for cand in ("en", "Base", "en-US", "en_US"):
        if cand in entries_by_loc:
            return cand
    return None


def audit_lproj_group(f, files, kind, source_opt, keep):
    """files: list of (locale, path, entries, plural_sets) for one table name."""
    by_loc = {loc: (path, entries) for loc, path, entries, _ in files}
    for _, _, _, plurals in files:
        check_plurals(f, plurals)
    for loc, (path, entries) in by_loc.items():
        for e in entries:
            check_single(f, e, keep)
    src_loc = pick_source(by_loc, source_opt)
    if src_loc is None:
        return
    src_path, src_entries = by_loc[src_loc]
    src_index = {(e.key, e.variant): e for e in src_entries}
    src_keys = {e.key for e in src_entries}
    for loc, (path, entries) in by_loc.items():
        if loc == src_loc or loc == "Base":
            continue
        keys = {e.key for e in entries}
        for key in sorted(src_keys - keys):
            e = src_index.get((key, "")) or src_index.get((key, "format"))
            f.add("l10n-key-parity", path, 1, f'"{key}" in {src_loc} is missing from {loc}', e.disabled if e else ())
        for e in entries:
            if e.key not in src_keys:
                f.add("l10n-key-parity", path, e.line, f'"{e.key}" exists in {loc} but not in {src_loc}', e.disabled)
                continue
            s = src_index.get((e.key, e.variant)) or src_index.get((e.key, re.sub(r"\.[a-z]+$", ".other", e.variant)))
            if s:
                check_pair(f, s, e, keep)


def audit_xcstrings(f, path, text, keep):
    source, entries, plural_sets, locales, keys = parse_xcstrings(path, text)
    check_plurals(f, plural_sets)
    src_index = {(e.key, e.variant): e for e in entries if e.locale == source}
    for e in entries:
        check_single(f, e, keep)
        if e.locale == source:
            continue
        s = src_index.get((e.key, e.variant)) or src_index.get((e.key, re.sub(r"\.[a-z]+$", ".other", e.variant))) \
            or src_index.get((e.key, ""))
        if s:
            check_pair(f, s, e, keep)
    targets = sorted(locales - {source})
    for key, (line, should, disabled, have) in keys.items():
        if should is False or not re.search(r"[^\W\d_]", SPECIFIER.sub("", key)):
            continue
        for loc in targets:
            if loc not in have:
                f.add("l10n-key-parity", path, line, f'"{key}" has no {loc} translation', disabled)


def collect(paths):
    out = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("build", "DerivedData", "Pods", "node_modules")]
                for name in sorted(names):
                    if name.endswith((".xcstrings", ".strings", ".stringsdict")):
                        out.append(os.path.join(root, name))
        elif os.path.isfile(p):
            out.append(p)
        else:
            raise FileNotFoundError(p)
    return sorted(set(out))


def run(args):
    f = Findings(args.only)
    keep = set(args.keep or []) | set(DO_NOT_TRANSLATE)
    if args.keep_file:
        keep |= {l.strip() for l in open(args.keep_file, encoding="utf-8") if l.strip() and not l.startswith("#")}
    files = collect(args.paths or ["."])
    ROOMS.clear()
    SOURCE_SEEN.clear()
    src = args.src or next((p for p in (args.paths or ["."]) if os.path.isdir(p) and any(
        n.endswith(".swift") for _, _, names in os.walk(p) for n in names)), None)
    if src:
        keys = set()
        for path in files:
            if path.endswith(".xcstrings"):
                keys |= set(json.loads(read_text(path)).get("strings", {}))
            elif path.endswith(".strings"):
                keys |= {e.key for e in parse_strings(path, read_text(path))}
        ROOMS.update(find_rooms(src, keys))
    groups = defaultdict(list)
    count = 0
    for path in files:
        text = read_text(path)
        f.file_disabled[path] = set(re.findall(r"(?:errata|claude-skills)-disable-file\s+([a-z0-9-]+)", text))
        try:
            if path.endswith(".xcstrings"):
                audit_xcstrings(f, path, text, keep)
                count += 1
                continue
            locale = locale_from_path(path)
            if locale is None:
                print(f"skip {path}: not inside a <locale>.lproj folder", file=sys.stderr)
                continue
            if path.endswith(".stringsdict"):
                entries, plurals = parse_stringsdict(path, text)
            else:
                entries, plurals = parse_strings(path, text), []
        except ValueError as exc:
            print(f"error {path}: {exc}", file=sys.stderr)
            return f, count, 1
        table_dir = os.path.dirname(os.path.dirname(path))
        groups[(table_dir, os.path.basename(path))].append((locale, path, entries, plurals))
        count += 1
    for (_, name), group in groups.items():
        audit_lproj_group(f, group, name, args.source, keep)
    for key, (path, line, room, locales, disabled) in sorted(SOURCE_SEEN.items()):
        f.add("l10n-fixed-room", path, line,
              f'"{key}" renders in fixed room ({room}): see it on screen in {", ".join(sorted(locales))}', disabled)
    return f, count, 0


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
    ap.add_argument("--source", default="en")
    ap.add_argument("--keep", action="append")
    ap.add_argument("--keep-file")
    ap.add_argument("--only", action="append")
    ap.add_argument("--json", action="store_const", const="json", dest="fmt")
    ap.add_argument("--github", action="store_const", const="github", dest="fmt")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--src", help="app source folder: find where each key renders (fixed room or free); default: a scanned folder with .swift files")
    ap.add_argument("--list-rules", action="store_true")
    args = ap.parse_args(argv)
    if args.list_rules:
        if args.fmt == "json":
            print(json.dumps({k: {"severity": s, "description": d} for k, (s, d) in RULES.items()}, indent=2, ensure_ascii=False))
        else:
            for k, (s, d) in RULES.items():
                print(f"{k:34} {s:8} {d}")
        return 0
    unknown = set(args.only or []) - set(RULES)
    if unknown:
        print(f"unknown rule: {', '.join(sorted(unknown))}", file=sys.stderr)
        return 1
    try:
        f, count, err = run(args)
    except FileNotFoundError as exc:
        print(f"no such path: {exc}", file=sys.stderr)
        return 1
    if err:
        return err
    return report(f, count, args.fmt or "text", args.strict)


if __name__ == "__main__":
    sys.exit(main())
