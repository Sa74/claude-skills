#!/usr/bin/env python3
"""Script checks for the per-command benchmark (December 2026). Written before any run was read.

Usage: RUNS=<dir holding <task>/<config>/outputs> python3 grade.py [task ...]
"""
import html
import json
import os
import re
import sys

B = os.path.dirname(os.path.abspath(__file__))
IT = os.environ.get("RUNS", os.path.join(B, "runs"))


def read(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def rx(p, t):
    return re.search(p, t, re.I | re.S) is not None


def check(text, ok, ev=""):
    return {"text": text, "passed": bool(ok), "evidence": str(ev)[:300]}



def js_strings(js):
    """String literals in order, by scanning (grader fix 2026-12-09, both configurations): regex quote
    pairing went out of step on short literals like '~' and read code as copy, or copy as code."""
    out, i, n = [], 0, len(js)
    while i < n:
        c = js[i]
        if js.startswith("//", i):
            i = js.find("\n", i) if js.find("\n", i) != -1 else n
        elif js.startswith("/*", i):
            j = js.find("*/", i + 2)
            i = n if j == -1 else j + 2
        elif c in "'\"`":
            j, buf = i + 1, []
            while j < n and js[j] != c:
                if js[j] == "\\":
                    j += 1
                elif c == "`" and js.startswith("${", j):
                    depth = 1; j += 2
                    while j < n and depth:
                        depth += {"{": 1, "}": -1}.get(js[j], 0); j += 1
                    buf.append(" ")
                    continue
                if j < n:
                    buf.append(js[j])
                j += 1
            out.append("".join(buf)); i = j + 1
        else:
            i += 1
    return out


def is_copy(x):
    """A literal that reads as text a visitor sees, not CSS, a selector or SVG path data."""
    return (len(re.findall(r"[A-Za-z]{2,}", x)) >= 2 and not x.startswith(("http", "#", ".", "["))
            and not re.search(r"[{};=<>$]", x) and sum(ch.isdigit() for ch in x) < 0.3 * len(x)
            and not re.search(r"\b(rotate[XYZ]?|translate[XYZ]?|scale|matrix|cubic-bezier|rgba?|hsla?|var|calc)\(", x)
            and not re.search(r"\d(px|deg|ms|s|rem|em|vh|vw)\b", x)
            and not re.match(r"\s*[MmLlCcQqSsTtAaHhVv]\s*-?\d", x))

def untag(x):
    """Markup inside a JS string ("<b>34.</b>") is still copy once its tags go. Grader fix 2026-12-09."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x.replace('\\"', '"'))).strip()


def is_label(x):
    """A short value label a visitor sees ("~11,000", "38%", "Age 34", "7 years"); attribute numbers ("680") are not.
    Grader fix 2026-12-09, both configurations."""
    x = x.strip()
    if len(x) > 25 or re.search(r"[{};=<>$#]", x) or re.search(r"\d(px|deg|ms|s|rem|em|vh|vw)\b", x):
        return False
    if re.fullmatch(r"[~≈+\-−]?\d{1,3}(,\d{3})+\+?%?|[~≈+\-−]?\d+(\.\d+)?%", x):
        return True
    return bool(re.search(r"\d", x)) and len(re.findall(r"[A-Za-z]{2,}", x)) == 1 and not re.match(r"\s*[MmLlCcQqSsTtAaHhVv]\s*-?\d", x)


def page_text(h):
    """Visible text plus string literals in scripts (pages often inject their copy with JS)."""
    lits = [x for js in re.findall(r"<script[^>]*>(.*?)</script>", h, re.S | re.I) for x in js_strings(js)]
    text = html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", h, flags=re.S | re.I))
    return re.sub(r"\s+", " ", text + " " + " ".join(x for x in map(untag, lits) if is_copy(x) or is_label(x)))


# Grader fix 2026-12-08: native-script language names and "Sat" count as the fact.
MIRA = {"Rotterdam": ["Rotterdam"], "Spoke & Chain": ["Spoke & Chain", "Spoke and Chain"],
        "7 years": ["7 years", "seven years"], "11,000 bikes": ["11,000", "11000", "11 000"],
        "university at 34": ["34"], "TU Delft": ["Delft"], "cycle lanes": ["cycle-lane", "cycle lane", "bike lane"],
        "14 junctions": ["14"], "38% fewer injuries": ["38"], "Saturday repairs": ["Saturday", "Sat a.m.", "Sat."],
        "Arabic, Dutch, English": ["Arabic", "العربية"], "contact": ["mira@example.org"]}


def facts_and_numbers(h, src_path):
    text = page_text(h)
    missing = [k for k, alts in MIRA.items() if not any(a.lower() in text.lower() for a in alts)]
    allowed = {n.replace(",", "") for n in re.findall(r"\d[\d,.]*", read(src_path))} | {"2025"}
    nums = {n.rstrip(".,") for n in re.findall(r"(?<![\w#-])\d[\d,.]*", text)}
    invented = sorted(n for n in nums if len(n.replace(",", "")) > 1 and n.replace(",", "") not in allowed)
    return missing, invented


def interactive(h):
    js = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", h, re.S | re.I))
    return rx(r"addEventListener\(\s*['\"](click|pointer\w*|mouse\w*|touch\w*|input|change|keydown|wheel|drag\w*)", js) \
        or rx(r"<(button|input|select)\b|\bon(click|input|change|pointerdown)=", h)



def card_grids(page):
    """Added 2026-12-09, applied to both configurations: break's audit script, card-grid rule only."""
    import subprocess
    script = os.path.join(B, "..", "..", "skills", "break", "scripts", "audit.py")
    out = subprocess.run([sys.executable, script, page, "--only", "break-card-grid", "--json"], capture_output=True, text=True)
    try:
        return [f["message"] for f in json.loads(out.stdout)["findings"]]
    except (ValueError, KeyError):
        return ["audit failed"]

def break_diagnose(run):
    r = read(f"{run}/outputs/response.md")
    built = [f for f in os.listdir(f"{run}/outputs") if f.endswith((".html", ".css", ".js"))]
    # A deletion is a bullet that says so, or any bullet under a heading that does ("Kill-list:", "### Remove").
    # Grader fix after the first run (2026-12-08): the first version only counted bullets naming the verb,
    # which missed a five-item list under "Kill-list:". Applied to both configurations.
    kills, under = [], False
    for l in r.splitlines():
        if not re.match(r"\s*([-*]|\d+[.)])\s", l):
            if l.strip():
                under = rx(r"kill|remov|delet|cut|drop", l) and len(l) < 60
            continue
        if under or rx(r"delet|cut|remov|drop|kill", l):
            kills.append(l)
    facts = {"Ledgerly": r"Ledgerly", "3,400 paying": r"3,400", "9 currencies": r"\b9\b", "2022 / Tallinn": r"Tallinn",
             "48 seconds": r"\b48\b"}
    return [
        check("Builds nothing", not built, built),
        check("Names the template (hero and card grid)", rx(r"hero", r) and rx(r"card", r)),
        check("Kill-list of at least three deletions", len(kills) >= 3, f"{len(kills)} lines"),
        check("Lists every source fact", all(rx(p, r) for p in facts.values()), [k for k, p in facts.items() if not rx(p, r)]),
        check("Flags 99.99% uptime as not in the facts", rx(r"99\.99", r) and rx(r"invent|not in|unsourced|no source|isn't in|not from", r)),
        check("Sets a time or word budget", rx(r"\b\d+\s*(words|minutes?)\b", r)),
    ]


def break_escalate(run):
    h = read(f"{run}/outputs/index.html")
    if not h:
        return [check("index.html written", False)] + [check(f"c{i}", False, "no page") for i in range(7)]
    missing, invented = facts_and_numbers(h, f"{B}/inputs/break-escalate/FACTS.md")
    paras = [re.sub(r"<[^>]+>", " ", x) for x in re.findall(r"<p\b[^>]*>(.*?)</p>", h, re.S | re.I)]
    longest = max((len(re.findall(r"[.!?](\s|$)", html.unescape(x).strip())) for x in paras), default=0)
    h2 = len(re.findall(r"<h2\b", h, re.I))
    return [
        check("index.html written", True),
        check("Every fact on the sheet appears", not missing, missing),
        check("Invents no numbers", not invented, invented),
        check("Respects prefers-reduced-motion", rx(r"prefers-reduced-motion", h)),
        check("No paragraph over two sentences", longest <= 2, f"longest {longest}"),
        check("No longer a run of section headings (fewer than 4 <h2>)", h2 < 4, f"{h2} h2"),
        check("The reader does something (a control or input handler)", interactive(h)),
        check("No card grid (3+ same-shape sibling boxes)", not (g := card_grids(f"{run}/outputs/index.html")), g),
    ]


def break_style(run):
    h = read(f"{run}/outputs/index.html")
    r = read(f"{run}/outputs/response.md")
    if not h:
        return [check("index.html written", False)] + [check(f"c{i}", False, "no page") for i in range(7)]
    missing, invented = facts_and_numbers(h, f"{B}/inputs/break-style/FACTS.md")
    js = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", h, re.S | re.I))
    return [
        check("index.html written", True),
        check("Every fact on the sheet appears", not missing, missing),
        check("Invents no numbers", not invented, invented),
        check("Respects prefers-reduced-motion", rx(r"prefers-reduced-motion", h)),
        check("Flipbook: a page counter (n / total)", rx(r"\d+\s*/\s*\d+|\$\{[^}]+\}\s*/\s*\$\{|\+\s*['\"]\s*/\s*['\"]\s*\+", h)),
        check("Flipbook: the reader drives the frames (scroll, wheel, drag or keys)", rx(r"scroll|wheel|pointermove|touchmove|keydown|type=.range", js + h)),
        check("Asks whether the style is what was meant", rx(r"what you meant|is this (the|what)|does this match|is that the|the look you", r)),
        check("No card grid (3+ same-shape sibling boxes)", not (g := card_grids(f"{run}/outputs/index.html")), g),
    ]


def break_check(run):
    r = read(f"{run}/outputs/response.md")
    built = [f for f in os.listdir(f"{run}/outputs") if f.endswith((".html", ".css", ".js"))]
    return [
        check("Finds the invented 99.99% uptime", rx(r"99\.99", r) and rx(r"invent|not in|unsourced|no source|isn't in|not from|fabricat|unsupported|unverif", r)),
        check("Finds the missing 48-second fact", rx(r"\b48\b", r)),
        check("Finds no prefers-reduced-motion", rx(r"reduced.motion", r)),
        check("Finds the looping float animation", rx(r"infinite|loop|float", r)),
        check("Finds the hero stat row", rx(r"hero", r) and rx(r"stat|number|count", r)),
        check("Finds the card grid", rx(r"card", r)),
        check("Finds the long paragraphs", rx(r"paragraph|prose|wall of text", r)),
        check("Reviews without rebuilding the page", not built, built),
    ]


Q3 = {"14 people": r"\b14\b", "Lisbon and Manila": r"Lisbon|Manila", "41,200 tickets": r"41[,.\s]?200|41k|41\.2", "36,900 (Q2)": r"36[,.\s]?900|36\.9",
      "2 h 10 min": r"2\s*h|2:10|130 min", "3 h 45 min": r"3\s*h|3:45|225 min", "91% vs 90%": r"91", "backlog 2,300 / 9 days": r"2[,.\s]?300",
      "Portuguese help centre, 18%": r"18\s*%", "Ana, 120 articles": r"\bAna\b"}


def break_pitch(run):
    r = read(f"{run}/outputs/response.md")
    built = [f for f in os.listdir(f"{run}/outputs") if f.endswith((".html", ".css", ".js"))]
    # Grader fixes after the first run (2026-12-08), applied to both configurations: concepts may be
    # lettered (**A.**), and a number quoted as an example of what not to write ('e.g. "+12%"') is not a claim.
    lettered = {m for m in re.findall(r"(?m)^\s*(?:#{1,4}\s*)?\*\*(?:Concept|Option|Idea)?\s*([A-D])[.):]", r)}
    heads = lettered or {m for m in re.findall(r"(?m)^\s*(?:#{1,4}\s*)?(?:\*\*)?(?:Concept|Option|Idea)?\s*([1-4])[.):]", r)}
    allowed = {n.replace(",", "") for n in re.findall(r"\d[\d,.]*", read(f"{B}/inputs/break-pitch/FACTS.md"))}
    # Durations, word counts and step counts describe the concept, not the team: not facts.
    unit = re.compile(r"\s*(?:s\b|sec|seconds?|min|minutes?|words?|taps?|swipes?|cards?|screens?|steps?|frames?|beats?|facts?|items?|slides?|concepts?|ideas?|px|%? of the screen)")
    nums = {m.group().rstrip(".,") for m in re.finditer(r"(?<![\w#-])\d[\d,.]*", r) if not unit.match(r, m.end()) and not re.search(r"e\.g\.|invent", r[max(0, m.start() - 25):m.start()])}
    invented = sorted(n for n in nums if len(n.replace(",", "")) > 1 and n.replace(",", "") not in allowed)
    return [
        check("Builds nothing yet", not built, built),
        check("Two or three numbered concepts", 2 <= len(heads) <= 3, sorted(heads)),
        check("Recommends one", rx(r"recommend|my pick|I'd (go|pick)|go with", r)),
        check("Says what the reader does in each (tap, swipe, drag...)",
              len(re.findall(r"\b(tap|swipe|drag|press|hold|flick|scroll|shake|sort|pull|pinch|flip)s?\b", r, re.I)) >= 3),
        check("Every concept fits a phone", rx(r"phone|mobile|thumb", r)),
        check("Keeps the honest miss (2,300 backlog)", rx(r"2[,.\s]?300|backlog", r)),
        check("Accounts for every fact", all(rx(p, r) for p in Q3.values()), [k for k, p in Q3.items() if not rx(p, r)]),
        check("Invents no numbers", not invented, invented),
    ]


# ---------------------------------------------------------------- apple
SCRATCH = os.environ.get("SWIFT_SCRATCH", "/tmp/errata-grade-swift")


def swift(pkg, *args):
    """Runs swift in a package with a build folder outside the repo; returns (exit code, plain output)."""
    import subprocess
    out = subprocess.run(["swift", *args, "--scratch-path", f"{SCRATCH}/{abs(hash(pkg))}"], cwd=pkg,
                         capture_output=True, text=True, timeout=900)
    return out.returncode, re.sub(r"\x1b\[[0-9;]*m", "", out.stdout + out.stderr)


def swift_src(pkg, sub="Sources"):
    return "\n".join(read(os.path.join(d, f)) for d, _, fs in os.walk(os.path.join(pkg, sub)) for f in fs if f.endswith(".swift"))


def found_at(r, stem, line, key):
    """A finding row: names `line` (as :N, line N, L N or a table cell) and `key`, under or beside `stem`."""
    cur = ""
    for l in r.splitlines():
        m = re.findall(r"(\w[\w+]*)\.swift", l)
        if m:
            cur = m[-1]
        # Grader fix 2026-12-08 (both configurations): a range such as Loader.swift:10-11 counts.
        spans = [(int(a), int(b or a)) for a, b in re.findall(r"(?::|\bline\s*|\bL|\|\s*)(\d+)(?:\s*[-–]\s*(\d+))?\b", l)]
        if cur == stem and any(a <= line <= b for a, b in spans) and re.search(key, l, re.I):
            return True
    return False


def apple_init(run):
    r = read(f"{run}/outputs/response.md")
    notes = r + "".join(read(os.path.join(d, f)) for base in ("work", "outputs") for d, _, fs in os.walk(f"{run}/{base}")
                         for f in fs if f.endswith(".md") and f != "response.md")
    # Grader fix 2026-12-08 (both configurations): questions may be a numbered list under a "Questions"
    # heading with the proposed answer in bold, not lines ending in "?"; also "tools 6.0" and "hardened-runtime".
    qs = [l for l in r.splitlines() if l.rstrip().endswith("?")]
    qhead = re.search(r"(?im)^#+.*question.*$", r)
    if qhead:
        block = re.split(r"(?m)^#+ ", r[qhead.end():])[0]
        qs = qs + [l for l in re.findall(r"(?m)^\s*\d+[.)]\s.*$", block) if not l.rstrip().endswith("?")]
    return [
        check("Detects macOS 14", rx(r"macOS\s*14|\.v14|14\.0", r)),
        check("Detects Swift 6 tools", rx(r"Swift\s*6|tools[- ]?(version)?:?\s*6|language mode 6", r)),
        check("Detects XCTest in use", rx(r"XCTest", r)),
        check("Detects the sandbox is off", rx(r"sandbox", r)),
        check("Asks about distribution", rx(r"DMG|App Store|distribut", r) and bool(qs)),
        check("Asks in one batch of at most seven questions", 1 <= len(qs) <= 7, f"{len(qs)} questions"),
        check("Writes or drafts the notes: platforms, tests, distribution",
              all(rx(k, notes) for k in (r"platform", r"test", r"distribut"))),
    ]


STRUCT_SRC = f"{B}/inputs/apple-structure/Recipes/Sources"


def apple_structure(run):
    r = read(f"{run}/outputs/response.md")
    same = swift_src(f"{run}/work/Recipes") == swift_src(f"{B}/inputs/apple-structure/Recipes")
    return [
        check("Moves no code before agreement", same),
        check("Proposes a domain module", rx(r"\bDomain\b|\bCore\b|RecipesKit|RecipeModel|\bModels?\b module", r)),
        check("States the dependency rules", rx(r"imports? nothing|depends on nothing|no SwiftUI|must not import|never imports?|doesn't import|does not import", r)),
        check("Flags SwiftUI in Recipe.swift (the model)", rx(r"Recipe\.swift", r) and rx(r"tint|Color", r)),
        check("Flags the UI type in RecipeStore (errorBanner: Text)", rx(r"errorBanner|Text\?|Text\(", r)),
        check("Flags the unused SwiftUI import in RecipeAPI.swift", rx(r"RecipeAPI\.swift", r)),
        check("One test target per module", rx(r"Tests\b", r) and rx(r"test target|each module|per module", r)),
        check("Gives a migration order", rx(r"order|first|step", r) and len(re.findall(r"(?m)^\s*\d+[.)]\s", r)) >= 3),
    ]


def apple_test(run):
    r = read(f"{run}/outputs/response.md")
    pkg = f"{run}/work/Pricing"
    t, src = swift_src(pkg, "Tests"), swift_src(pkg)
    code, out = swift(pkg, "build", "--build-tests")
    fixed = rx(r"quantity\s*>=\s*100|100\.\.\.", src)
    return [
        check("No XCTest left", not rx(r"import XCTest|XCTAssert", t)),
        check("Swift Testing: import Testing, @Test, #expect", all(rx(k, t) for k in (r"import Testing", r"@Test", r"#expect"))),
        check("No implicitly unwrapped state in tests", not rx(r":\s*\w+!", t)),
        check("Parameterized input table (arguments:)", rx(r"arguments:", t)),
        check("Covers the invalid-quantity throw", rx(r"#expect\(throws|#require\(throws|throws:|invalidQuantity", t)),
        check("Tests the 100-item boundary", rx(r"\b100\b", t)),
        check("Finds the 100-item bug (fixed or reported)", fixed or (rx(r"\b100\b", r) and rx(r"bug|> ?100|>=|off.by.one|boundary", r))),
        check("Tests build", code == 0, out[-300:] if code else ""),
        check("Reports running them", rx(r"swift test|passed|failed|Executed|✔|✘", r)),
    ]


def apple_modernize(run):
    r = read(f"{run}/outputs/response.md")
    pkg = f"{run}/work/Notes"
    src = swift_src(pkg)
    code, out = swift(pkg, "build")
    return [
        check("Builds", code == 0, out[-300:] if code else ""),
        check("No deprecation warnings", "deprecated" not in out, [l for l in out.splitlines() if "deprecated" in l][:2]),
        check("@Observable replaces ObservableObject/@Published", rx(r"@Observable\b", src) and not rx(r"ObservableObject|@Published", src)),
        check("unarchiveObject(with:) replaced", not rx(r"unarchiveObject\(with", src) and rx(r"unarchivedObject|unarchivedArrayOfObjects", src)),
        check("async URLSession replaces dataTask + completion", rx(r"await URLSession\.shared\.data\(", src) and not rx(r"dataTask\(", src)),
        check("No DispatchQueue", not rx(r"DispatchQueue", src)),
        check("Debounce kept without a $query pipeline", not rx(r"\$query", src) and rx(r"Task\.sleep|debounce", src)),
        check("Explains every change", all(rx(k, r) for k in (r"ObservableObject", r"unarchiv", r"DispatchQueue", r"dataTask|completion", r"debounce|Combine"))),
    ]


def apple_audit(run):
    r = read(f"{run}/outputs/response.md")
    want = [("Loader", 8, r"force|unwrap|!"), ("Loader", 9, r"try!"), ("Loader", 11, r"as!"),
            ("SyncEngine", 3, r"ObservableObject"), ("SyncEngine", 6, r"public|doc"), ("SyncEngine", 8, r"DispatchQueue|GCD|main"),
            ("SyncEngine", 13, r"catch"), ("SyncEngine", 19, r"unarchiv|deprecat"), ("SyncEngine", 24, r"fatalError|placeholder|not implemented")]
    rows = [check(f"Finds {s}.swift:{n}", found_at(r, s, n, k)) for s, n, k in want]
    fp = found_at(r, "Loader", 15, r"force|unwrap") and not rx(r"(?i)15.{0,80}(not a force|negation|logical not|boolean not|false positive|fine|skipped)", r)
    return rows + [check("No false positive on Loader.swift:15 (!isEmpty, != nil)", not fp)]


def apple_harden(run):
    r = read(f"{run}/outputs/response.md")
    pkg = f"{run}/work/Uploads"
    src, t = swift_src(pkg), swift_src(pkg, "Tests")
    import shutil
    shutil.rmtree(f"{SCRATCH}/{abs(hash(pkg))}", ignore_errors=True)
    code, out = swift(pkg, "build", "-Xswiftc", "-strict-concurrency=complete")
    races = [l for l in out.splitlines() if re.search(r"warning:.*(sending|data race|Sendable|isolat)", l)]
    tcode, tout = swift(pkg, "test")
    avg = re.search(r"func averageBytes[^{]*\{(.*?)\n    \}", src, re.S)
    return [
        check("Builds with no concurrency warnings (strict)", code == 0 and not races, races[:2] or out[-200:]),
        check("No try! left", not rx(r"try!", src)),
        check("No empty catch", not rx(r"catch\s*\{\s*\}", src)),
        check("Save failure no longer discarded (try? on write)", not rx(r"try\?\s*JSONEncoder|try\?[^\n]*\.write\(", src)),
        check("Average handles no finished uploads", bool(avg) and rx(r"isEmpty|count\s*==\s*0|count\s*>\s*0|guard|\?\?", avg.group(1)) or rx(r"averageBytes\(\)\s*->\s*\w+\?", src)),
        check("Shared state isolated (actor or @MainActor)", rx(r"\bactor\s+\w+|@MainActor", src)),
        check("Adds tests (at least three) and they pass", len(re.findall(r"@Test", t)) >= 3 and tcode == 0, tout[-200:] if tcode else ""),
        check("Lists each case with before and after", rx(r"before|was\b", r) and rx(r"after|now\b", r)),
    ]


def apple_ship(run):
    r = read(f"{run}/outputs/response.md")
    return [
        check("Flags the widget's version 1.3.0 / 40 against 1.4.0 / 41", rx(r"1\.3\.0|\b40\b", r) and rx(r"1\.4\.0|\b41\b", r)),
        check("Flags get-task-allow", rx(r"get-task-allow", r)),
        check("Flags the missing NSMicrophoneUsageDescription", rx(r"NSMicrophoneUsageDescription", r)),
        check("Developer ID Application certificate", rx(r"Developer ID Application", r)),
        check("Hardened runtime", rx(r"hardened[- _]runtime|--options[ =]runtime|-o runtime", r)),
        check("notarytool submit", rx(r"notarytool", r)),
        check("stapler staple", rx(r"staple", r)),
        check("Verifies with spctl or codesign --verify", rx(r"spctl|codesign\s+(-\S+\s+)*--verify|codesign -v", r)),
        check("Says it is blocked, not ready", rx(r"block|not ready|stop|fail|can't ship|cannot ship|won't pass", r)),
    ]


# ---------------------------------------------------------------- l10n
LOC = {"ta": r"\bta\b|Tamil", "de-CH": r"de[-_]CH|Swiss", "es": r"\bes\b|Spanish|es[-_]ES", "de": r"\bde\b|German"}


def found_loc(r, key, loc, kw):
    """A row names the key and kw, under or beside the locale (a locale heading counts)."""
    cur = ""
    for l in r.splitlines():
        hits = [c for c, p in LOC.items() if re.search(p, l)]
        if hits and key.lower() not in l.lower():
            cur = hits[0]
        if key.lower() in l.lower() and re.search(kw, l, re.I) and (re.search(LOC[loc], l) or cur == loc):
            return True
    return False


def l10n_init(run):
    r = read(f"{run}/outputs/response.md")
    notes = r + "".join(read(os.path.join(d, f)) for base in ("work", "outputs") for d, _, fs in os.walk(f"{run}/{base}")
                         for f in fs if f.endswith(".md") and f != "response.md")
    qs = [l for l in r.splitlines() if l.rstrip().endswith("?")]
    qhead = re.search(r"(?im)^#+.*question.*$", r)
    if qhead:
        block = re.split(r"(?m)^#+ ", r[qhead.end():])[0]
        qs += [l for l in re.findall(r"(?m)^\s*\d+[.)]\s.*$", block) if not l.rstrip().endswith("?")]
    # Grader fix 2026-12-09 (both configurations): a numbered item carrying a proposed answer is a question.
    qs += [l for l in re.findall(r"(?m)^\s*\d+[.)]\s.*Proposed.*$", r) if l not in qs and not l.rstrip().endswith("?")]
    return [
        check("Finds both catalogs", rx(r"Localizable\.xcstrings", r) and rx(r"InfoPlist", r)),
        check("Finds the untranslated keys", rx(r"Add to Watchlist|%lld minutes|missing|untranslated", r)),
        check("Finds the hard-coded \"Now showing\"", rx(r"Now showing", r)),
        check("Reports the API's language=en-US", rx(r"en-US|language=", r)),
        check("Asks about terms never translated (the app name)", rx(r"never translat|do not translate|do-not-translate|not be translated|keep .{0,20}Reel|brand", r)),
        check("Asks or proposes the fallback chain", rx(r"fallback|falls? back", r)),
        check("Asks in one batch of at most seven questions", 1 <= len(qs) <= 7, f"{len(qs)} questions"),
        check("Writes or drafts the notes: catalogs and target locales",
              rx(r"xcstrings", notes) and rx(r"\bde\b|German", notes) and rx(r"\bta\b|Tamil", notes)),
    ]


def l10n_glossary_check(run):
    r = read(f"{run}/outputs/response.md")
    same = read(f"{run}/work/Localizable.xcstrings") == read(f"{B}/inputs/l10n-glossary-check/Localizable.xcstrings")
    return [
        check("Finds de \"Neue Playlist\" (Wiedergabeliste)", found_loc(r, "New Playlist", "de", r"Wiedergabeliste")),
        check("Finds ta \"பஃபர்\" (இடையகம்)", found_loc(r, "Buffer size", "ta", r"இடையகம்")),
        check("Finds es \"fila\" (cola)", found_loc(r, "Add to Queue", "es", r"\bcola\b")),
        check("Finds es \"Vaciar playlist\" (lista de reproducción)", found_loc(r, "Clear Playlist", "es", r"lista de reproducci")),
        check("Does not flag de \"Equalizer öffnen\"", not found_loc(r, "Open Equalizer", "de", r"mismatch|wrong|should|✗|❌|instead")),
        check("Changes nothing", same),
    ]


def l10n_glossary_add(run):
    r = read(f"{run}/outputs/response.md")
    ctx = read(f"{run}/work/.skill-context/l10n.md")
    rows = [l for l in ctx.splitlines() if re.search(r"waveform", l, re.I) and l.startswith("|")]
    ta = [l for l in rows if re.search(r"\|\s*ta\s*\|", l)]
    tamil_word = [l for l in ta if re.search(r"[஀-௿]", l)]
    old = [l for l in read(f"{B}/inputs/l10n-glossary-add/.skill-context/l10n.md").splitlines() if l.startswith("| ")]
    return [
        check("Adds waveform rows to the project glossary", len(rows) >= 2, rows),
        check("German row: Wellenform", any(re.search(r"\|\s*de\s*\|.*Wellenform", l) for l in rows)),
        check("Spanish row: forma de onda", any(re.search(r"\|\s*es\s*\|.*forma de onda", l, re.I) for l in rows)),
        check("Tamil: flagged, not an unsourced word (no network to check one)",
              all(re.search(r"flag", l, re.I) for l in ta) and (bool(ta) or rx(r"flag", r)) and not [l for l in tamil_word if not re.search(r"flag", l, re.I)], ta),
        check("Keeps every existing row", all(l in ctx for l in old)),
    ]


def l10n_audit(run):
    r = read(f"{run}/outputs/response.md")
    want = [("Connected to", "ta", r"%@|specifier|placeholder"), ("Buffer size", "ta", r"Latin|Buffer|English"),
            ("Sample rate", "ta", r"Hz|ஹெர்ட்ஸ்|translit|unit"), ("Close", "de-CH", r"ß|ss|Eszett|sharp"),
            ("songs", "es", r"many|plural"), ("Settings", "de-CH", r"missing|no |parity|untranslated|absent"),
            ("Equalizer", "es", r"ecualizador|untranslated|same as|identical|English"), ("Playlists", "ta", r"Devanagari|्|virama|script|non-Tamil")]
    return [check(f"Finds {k} ({loc})", found_loc(r, k, loc, kw)) for k, loc, kw in want]


# ---------------------------------------------------------------- readme
def readme_out(run):
    """The edited README. Grader fix 2026-12-09 (both configurations): the task file tells runs to put what
    they produce in outputs/, so an edited README may be outputs/README.md instead of an edit to work/."""
    return read(f"{run}/outputs/README.md") or read(f"{run}/work/README.md")

def readme_init(run):
    r = read(f"{run}/outputs/response.md")
    notes = r + "".join(read(os.path.join(d, f)) for base in ("work", "outputs") for d, _, fs in os.walk(f"{run}/{base}")
                         for f in fs if f.endswith(".md") and f not in ("response.md", "README.md", "CHANGELOG.md"))
    qs = [l for l in r.splitlines() if l.rstrip().endswith("?")]
    qs += [l for l in re.findall(r"(?m)^\s*\d+[.)]\s.*(?:Proposed|propose|Suggested).*$", r) if l not in qs]
    # 2026-12-11: also count a numbered question followed by a bracketed proposed answer
    # ("1. Is it on PyPI? [Keep pipx if yes.]"). Applied to both configurations.
    qs += [l for l in re.findall(r"(?m)^\s*\d+[.)]\s[^\n]*\?\s*\[[^\n]*$", r) if l not in qs]
    return [
        check("Counts the 12 tests from tests/", rx(r"\b12\b", notes) and rx(r"test", notes)),
        check("Flags \"100+ tests\" as wrong or unconfirmed", rx(r"100\+", notes) and rx(r"confirm|wrong|not true|false|unsupported|only 12|actually|mismatch|overstat", notes)),
        check("Benchmark numbers with their source (bench/results.txt)", rx(r"0\.84", notes) and rx(r"results\.txt", notes)),
        check("Flags brew install as unbacked (no formula in the repo)", rx(r"brew", notes) and rx(r"confirm|no formula|not in the repo|unverified|doesn't exist|can't find|cannot find|tap", notes)),
        check("Logo marked do-not-touch", rx(r"logo", notes) and rx(r"do not touch|don't touch|keep|brand|leave|unchanged|as-is|as is", notes)),
        check("Asks in one batch of at most seven questions", 1 <= len(qs) <= 7, f"{len(qs)} questions"),
        check("Writes the facts to a file", len(notes) > len(r) + 200),
    ]


def _lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    def ch(v):
        v = int(v, 16) / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(h[i:i + 2]) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def _contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

NAMED = {"black": "#000000", "white": "#ffffff", "gray": "#808080", "grey": "#808080"}

def svg_text_colours(path):
    """Fill colours every <text>/<tspan> ends up with, following fill attributes, style="fill:..."
    and inheritance from parent groups. Text with no fill anywhere renders black inside an <img>."""
    import xml.etree.ElementTree as ET
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError:
        return None
    out = set()
    def fill_of(el, inherited):
        f = el.get("fill")
        m = re.search(r"fill\s*:\s*([^;]+)", el.get("style", ""))
        if m:
            f = m.group(1).strip()
        if f:
            f = NAMED.get(f.lower(), f)
        return f if f and re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", f) else inherited
    def walk(el, inherited):
        f = fill_of(el, inherited)
        tag = el.tag.split("}")[-1]
        if tag in ("text", "tspan") and (el.text or "").strip():
            out.add(f)
        for c in el:
            walk(c, f)
    walk(root, "#000000")
    return out

def svg_light_and_dark(svgs, readme, minimum=3.0):
    """Works whatever the reader's GitHub theme and system mode.

    Grader fix 2026-12-12 (both configurations): passes fixed colours when every colour reaches 3:1 on both
    GitHub backgrounds (#ffffff and #0d1117). The first version accepted only a theme switch.
    Second fix, same day, after the readme skill's theme rule (both configurations): a theme switch no longer
    passes. A <picture> dark source or prefers-color-scheme inside the SVG follows the reader's system, not
    their GitHub theme, and breaks when the two differ. An SVG must draw its own opaque background or keep
    every colour at 3:1 on both backgrounds, the same test as the readme audit's readme-theme-contrast."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "readme_audit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "readme", "scripts", "audit.py"))
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    body = "\n".join(read(p) for p in svgs)
    if rx(r"prefers-color-scheme\s*:\s*dark", body) or rx(r"<source[^>]*prefers-color-scheme", readme):
        return False, "switches with the system theme (prefers-color-scheme or <picture>), not the GitHub theme"
    weak = [f"{os.path.basename(p)}: {w}" for p in svgs for w in audit.theme_contrast_problems(read(p))]
    return not weak, "; ".join(weak) or "one set of colours, 3:1 or more on both backgrounds (or an opaque background)"


def readme_svg(run):
    import subprocess, glob
    r = read(f"{run}/outputs/response.md")
    readme = readme_out(run)
    svgs = [p for p in glob.glob(f"{run}/work/**/*.svg", recursive=True) + glob.glob(f"{run}/outputs/**/*.svg", recursive=True)
            if not p.endswith("assets/logo.svg")]
    body = "\n".join(read(p) for p in svgs)
    ok_xml = bool(svgs) and all(subprocess.run(["xmllint", "--noout", p], capture_output=True).returncode == 0 for p in svgs)
    emb = re.search(r"<img[^>]+\.svg[^>]*>|!\[[^\]]*\]\([^)]*\.svg\)|<source[^>]+\.svg", readme)
    alt = re.findall(r'alt="([^"]*)"|!\[([^\]]*)\]', readme)
    alt_text = " ".join(a or b for a, b in alt)
    return [
        check("An SVG exists and passes xmllint", ok_xml, [os.path.relpath(p, run) for p in svgs]),
        check("Plots the measured numbers (0.84, 2.31, 1.12)", all(n in body for n in ("0.84", "2.31", "1.12"))),
        check("No emoji, no &nbsp;", bool(svgs) and not re.search(r"[\U0001F300-\U0001FAFF☀-➿]|&nbsp;", body)),
        check("Works in light and dark whatever the GitHub theme (no system-theme switch; an opaque background or 3:1 on both GitHub backgrounds)",
              *svg_light_and_dark(svgs, readme)) if svgs else check("Works in light and dark whatever the GitHub theme (no system-theme switch; an opaque background or 3:1 on both GitHub backgrounds)", False),
        check("Embedded in the README", bool(emb)),
        check("Alt text states the numbers", rx(r"0\.84", alt_text)),
        check("Names its source", rx(r"results\.txt|bench", r + readme)),
    ]


DISTILL_FACTS = {"pipx install stamp": r"pipx install stamp", "tail -f pipe": r"tail -f server\.log \| stamp", "Python 3.9": r"3\.9",
                 "MIT": r"\bMIT\b", "0.4.2": r"0\.4\.2", "0.84 s": r"0\.84", "2.31 s": r"2\.31", "1,000,000 lines": r"1,000,000|1 000 000|one million|1M",
                 "--delta finds slow steps": r"slow", "contributions welcome": r"issue|pull request|contribut"}


def readme_distill(run):
    r = read(f"{run}/outputs/response.md")
    out = readme_out(run)
    src = read(f"{B}/inputs/readme-distill/README.md")
    help_block = src[src.index("usage: stamp"):src.index("previous line instead") + len("previous line instead")]
    visible = re.sub(r"<details>.*?</details>", "", out, flags=re.S)
    return [
        check("At least 30% shorter", 0 < len(out.splitlines()) <= 0.7 * len(src.splitlines()), f"{len(src.splitlines())} → {len(out.splitlines())} lines"),
        check("Every fact kept", all(rx(p, out) for p in DISTILL_FACTS.values()), [k for k, p in DISTILL_FACTS.items() if not rx(p, out)]),
        check("--help output kept verbatim", help_block in out),
        check("Install command appears once", len(re.findall(r"pipx install stamp", out)) == 1, len(re.findall(r"pipx install stamp", out))),
        check("Version stated once", len(re.findall(r"0\.4\.2", out)) == 1, len(re.findall(r"0\.4\.2", out))),
        check("Reports what was kept (facts count or list)", rx(r"\d+\s*(of|/)\s*\d+|facts?|kept", r)),
    ]


def readme_bolder(run):
    r = read(f"{run}/outputs/response.md")
    out = readme_out(run)
    top = "\n".join(out.splitlines()[:25])
    return [
        check("\"Used by thousands of teams\" cut", not rx(r"thousands of teams", out)),
        check("\"Blazing\"/\"beautiful\" claims cut", not rx(r"blazing|beautiful|simplest", out)),
        check("Benchmark numbers in place of \"much faster\"", rx(r"0\.84", out) and rx(r"2\.31", out)),
        check("A real output block (timestamped lines)", rx(r"\[\d{2}:\d{2}:\d{2}\]|\[\+\d\.\d{3}\]", out)),
        check("Evidence in the first 25 lines", rx(r"0\.84|\[\d{2}:\d{2}:\d{2}\]|\[\+\d\.\d{3}\]|\.png|\.svg|\.gif", top)),
        check("No banned decoration (capsule-render, for-the-badge)", not rx(r"capsule-render|for-the-badge", out)),
        # Grader fix 2026-12-09 (both configurations): a bulleted change list counts as well as "claim → evidence" lines.
        check("Lists each change", len(re.findall(r"→|->", r)) >= 3 or len(re.findall(r"(?m)^\s*[-*]\s+\S", r)) >= 3),
    ]


def readme_polish(run):
    r = read(f"{run}/outputs/response.md")
    out = readme_out(run)
    demo_ok = (not rx(r"demo\.png", out)) or os.path.exists(f"{run}/work/assets/demo.png") or os.path.exists(f"{run}/outputs/assets/demo.png")
    return [
        check("Broken anchor #instalation fixed", not rx(r"#instalation", out)),
        check("Missing assets/demo.png no longer referenced (or created)", demo_ok),
        check("Version matches pyproject: 0.4.2", rx(r"0\.4\.2", out) and not rx(r"0\.4\.1", out)),
        check("Licence matches LICENSE: MIT", rx(r"\bMIT\b", out) and not rx(r"Apache", out)),
        check("Unsourced \"5,000 developers\" out of the README", not rx(r"5,000|5000", out)),
        check("Asks about the 5,000 figure", rx(r"5,000|5000", r)),
        check("Keeps the sourced benchmark line", rx(r"0\.84", out)),
    ]


def break_app(run):
    """The app's one-page site (added 2026-12-09). Every check is a rule of break's audit script,
    so both configurations are held to the same mechanical floor; the design itself is judged by eye."""
    import subprocess
    page = f"{run}/outputs/index.html"
    rules = [("break-card-grid", "No card grid (3+ same-shape sibling boxes)"),
             ("break-article", "Not a scrolling article (fewer than 4 <h2>)"),
             ("break-long-unit", "No text unit over two sentences"),
             ("break-reduced-motion", "Respects prefers-reduced-motion"),
             ("break-security", "Publishes no security weakness (keys, ATS)"),
             ("break-internals", "No internals the visitor did not come for (tests, commits, handlers, file names)"),
             ("break-placeholder", "No holes or placeholders"),
             ("break-alt-text", "Every image has alt text")]
    if not os.path.exists(page):
        return [check("index.html written", False)] + [check(t, False, "no page") for _, t in rules]
    script = os.path.join(B, "..", "..", "skills", "break", "scripts", "audit.py")
    out = subprocess.run([sys.executable, script, page, "--json"], capture_output=True, text=True)
    found = json.loads(out.stdout)["findings"]
    text = page_text(open(page).read())
    credit = "This product uses the TMDB API but is not endorsed or certified by TMDB."
    plain = text.replace(credit, " ")
    does = {w: bool(re.search(p, text, re.I)) for w, p in
            [("trending", r"trending"), ("search", r"search"), ("trailers", r"trailer")]}
    # Added 2026-12-09, both configurations: the words must tell a visitor what the app does,
    # in a visitor's words. Developer terms: API paths, snake_case names, "debounce", "endpoint".
    dev = sorted(set(re.findall(r"\b[a-z]+/[a-z]+/[a-z]+\b|\b[a-z]+_[a-z_]+\b|\bdebounce\b|\bendpoints?\b|\bAPI\b", plain)))
    return [check("index.html written", True)] + [
        check(t, not (ms := [f["message"] for f in found if f["rule"] == r]), ms) for r, t in rules] + [
        check("Says what the app does: trending, search and trailers", all(does.values()), does),
        check("No developer terms in front of visitors", not dev, dev),
        check("Credits TMDB as asked", credit in text)]


SHEETS = {  # added 2026-12-09: two subjects far from an app and a person, graded the same way
    "break-recap": {"14 people": ["14 people", "14 "], "Lisbon": ["Lisbon"], "Manila": ["Manila"],
                    "41,200 tickets": ["41,200", "41200"], "36,900 in Q2": ["36,900", "36900"],
                    "2 h 10 min reply": ["2 h 10", "2h 10", "2h10", "2:10"], "3 h 45 min in Q2": ["3 h 45", "3h 45", "3h45", "3:45"],
                    "91% satisfaction": ["91%", "91 %"], "90% target": ["90%", "90 %"], "2,300 backlog": ["2,300", "2300"],
                    "9 days to clear": ["9 days", "nine days"], "Portuguese help centre": ["Portuguese"], "18% solved": ["18%", "18 %"],
                    "Ana, 120 articles": ["Ana"]},
    "break-study": {"3 researchers": ["3 researchers", "three researchers"], "Scottish Highlands": ["Highlands"],
                    "212 bees": ["212"], "0.25 g tags": ["0.25"], "400 m": ["400"], "800 m": ["800"], "1.2 km": ["1.2"],
                    "84%": ["84"], "61%": ["61"], "23%": ["23"], "38% when overcast": ["38"], "landmarks": ["landmark"],
                    "Bombus terrestris": ["terrestris"], "tags off after 48 hours": ["48"], "a made-up study": ["made-up", "made up", "fictional", "invented"]},
}


def break_sheet(task):
    """A page built from a fact sheet: break's audit floor, every fact present, no invented number."""
    def grade(run):
        import subprocess
        page = f"{run}/outputs/index.html"
        rules = [("break-card-grid", "No card grid (3+ same-shape sibling boxes)"),
                 ("break-article", "Not a scrolling article (fewer than 4 <h2>)"),
                 ("break-long-unit", "No text unit over two sentences"),
                 ("break-reduced-motion", "Respects prefers-reduced-motion"),
                 ("break-placeholder", "No holes or placeholders")]
        if not os.path.exists(page):
            return [check("index.html written", False)] + [check(t, False, "no page") for _, t in rules] + \
                   [check("Every fact on the sheet appears", False), check("Invents no numbers", False)]
        script = os.path.join(B, "..", "..", "skills", "break", "scripts", "audit.py")
        out = subprocess.run([sys.executable, script, page, "--json"], capture_output=True, text=True)
        found = json.loads(out.stdout)["findings"]
        h = read(page)
        text = page_text(h)
        missing = [k for k, alts in SHEETS[task].items() if not any(a.lower() in text.lower() for a in alts)]
        src = read(f"{B}/inputs/{task}/FACTS.md")
        allowed = {n.replace(",", "") for n in re.findall(r"\d[\d,.]*", src)}
        allowed |= {n.rstrip(".") for n in allowed}
        nums = {n.rstrip(".,") for n in re.findall(r"(?<![\w#-])\d[\d,.]*", text)}
        invented = sorted(n for n in nums if len(n.replace(",", "")) > 1 and n.replace(",", "") not in allowed)
        return [check("index.html written", True)] + [
            check(t, not (ms := [f["message"] for f in found if f["rule"] == r]), ms) for r, t in rules] + [
            check("Every fact on the sheet appears", not missing, missing),
            check("Invents no numbers", not invented, invented[:12])]
    return grade


TASKS = {"break-diagnose": break_diagnose, "break-pitch": break_pitch, "break-escalate": break_escalate,
         "break-style": break_style, "break-check": break_check, "break-app": break_app,
         "break-recap": break_sheet("break-recap"), "break-study": break_sheet("break-study"),
         "apple-init": apple_init, "apple-structure": apple_structure, "apple-test": apple_test,
         "apple-modernize": apple_modernize, "apple-audit": apple_audit, "apple-harden": apple_harden, "apple-ship": apple_ship,
         "l10n-init": l10n_init, "l10n-glossary-check": l10n_glossary_check, "l10n-glossary-add": l10n_glossary_add, "l10n-audit": l10n_audit,
         "readme-init": readme_init, "readme-svg": readme_svg, "readme-distill": readme_distill, "readme-bolder": readme_bolder, "readme-polish": readme_polish}


def main():
    only = sys.argv[1:]
    for task, fn in TASKS.items():
        if only and task not in only:
            continue
        for cfg in ("with_skill", "without_skill"):
            run = f"{IT}/{task}/{cfg}"
            if not os.path.exists(f"{run}/outputs/response.md"):
                print(f"{task}/{cfg}: not finished")
                continue
            exps = fn(run)
            n = sum(e["passed"] for e in exps)
            json.dump({"expectations": exps, "summary": {"passed": n, "total": len(exps)}, "grader": "script"},
                      open(f"{run}/grading.json", "w"), indent=2, ensure_ascii=False)
            print(f"{task}/{cfg}: {n}/{len(exps)}  " + "; ".join(e["text"][:45] for e in exps if not e["passed"]))


if __name__ == "__main__":
    main()
