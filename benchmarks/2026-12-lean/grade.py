#!/usr/bin/env python3
"""Script grader for the folio-2026-12 benchmark. Writes grading.json per run.

Checks were written from each task's brief before any output was read.
Tasks graded by a blind model grader instead: break-pitch, break-check (see grade_blind.md).
"""
import html
import json
import os
import re
import subprocess
import sys

B = os.path.dirname(os.path.abspath(__file__))
IT = os.environ.get("RUNS") or os.path.join(B, os.environ.get("ITER", "iteration-1"))
SK = os.environ.get("SKILLS", os.path.join(B, "..", "..", "skills"))


def read(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def rx(pattern, text, flags=re.I | re.S):
    return re.search(pattern, text, flags) is not None


def audit(skill, *args):
    p = subprocess.run([sys.executable, os.path.join(SK, skill, "scripts", "audit.py"), "--json", *args],
                       capture_output=True, text=True)
    try:
        return json.loads(p.stdout)["findings"]
    except (ValueError, KeyError):
        return None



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


def check(text, passed, evidence=""):
    return {"text": text, "passed": bool(passed), "evidence": str(evidence)[:300]}


# ---------------- apple ----------------

def apple_review(run):
    r = read(f"{run}/outputs/response.md")
    lines = len(re.findall(r"\bline\s*\d+|:\d{1,3}\b|\bL\d{1,3}\b|lines?\s+\d+", r, re.I))
    return [
        check("Flags ObservableObject/@Published and names @Observable", rx(r"@Observable\b|Observation framework", r)),
        check("Flags the force unwrap of URL(string:)", rx(r"force[- ]?unwrap|URL\(string[^)]*\)!", r)),
        check("Flags try!", rx(r"try!", r)),
        check("Flags DispatchQueue inside the async function", rx(r"DispatchQueue", r) and rx(r"MainActor|main actor", r)),
        check("Flags the empty catch", rx(r"empty catch|catch\s*\{\s*\}|swallow", r)),
        check("Flags the Timer closure retain cycle", rx(r"retain cycle|\[weak self\]|strong(ly)? captur|strong reference", r)),
        check("Flags undocumented public API", rx(r"doc(umentation)? comment|///|undocumented", r)),
        check("Flags the magic number 1500", rx(r"1500|magic number", r)),
        check("Gives line references (at least 5)", lines >= 5, f"{lines} line refs"),
        check("Ranks findings by severity", rx(r"\bP[0-3]\b|critical|severity|high\b|^#+\s*(minor|major|blocker)", r, re.I | re.M)),
    ]


def apple_build(run):
    pkg = f"{run}/outputs/MenuTimer"
    checks = [check("Package.swift exists", os.path.isfile(f"{pkg}/Package.swift"))]
    if not checks[0]["passed"]:
        return checks + [check(n, False, "no package") for n in (
            "swift build succeeds", "swift test passes", "@Observable, no ObservableObject", "Tests use Swift Testing",
            "apple audit: zero error-level findings", "apple audit: zero force unwraps", "No DispatchQueue",
            "Persistence or notifications behind a protocol", "At least 5 tests")]
    env = dict(os.environ, HOME=os.environ.get("HOME", ""))
    b = subprocess.run(["swift", "build"], cwd=pkg, capture_output=True, text=True, timeout=900, env=env)
    t = subprocess.run(["swift", "test"], cwd=pkg, capture_output=True, text=True, timeout=900, env=env)
    src = "\n".join(read(os.path.join(dp, f)) for dp, _, fs in os.walk(f"{pkg}/Sources") for f in fs if f.endswith(".swift"))
    tests = "\n".join(read(os.path.join(dp, f)) for dp, _, fs in os.walk(f"{pkg}/Tests") for f in fs if f.endswith(".swift"))
    findings = audit("apple", f"{pkg}/Sources", f"{pkg}/Tests") or []
    errors = [f for f in findings if f["severity"] == "error"]
    unwraps = [f for f in findings if f["rule"] == "apple-force-unwrap"]
    ntests = len(re.findall(r"@Test\b", tests)) or len(re.findall(r"func test\w+\(", tests))
    tail = (t.stdout + t.stderr)[-300:]
    return checks + [
        check("swift build succeeds", b.returncode == 0, (b.stderr or b.stdout)[-300:]),
        check("swift test passes", t.returncode == 0, tail),
        check("@Observable, no ObservableObject", rx(r"@Observable\b", src) and not rx(r"ObservableObject", src)),
        check("Tests use Swift Testing", rx(r"import Testing", tests) and not rx(r"import XCTest", tests)),
        check("apple audit: zero error-level findings", not errors, "; ".join(f"{e['rule']} {os.path.basename(e['file'])}:{e['line']}" for e in errors[:5])),
        check("apple audit: zero force unwraps", not unwraps, "; ".join(f"{os.path.basename(e['file'])}:{e['line']}" for e in unwraps[:5])),
        check("No DispatchQueue", not rx(r"DispatchQueue", src)),
        check("Persistence or notifications behind a protocol", rx(r"\bprotocol\s+\w+", src)),
        check("At least 5 tests", ntests >= 5, f"{ntests} tests"),
    ]


def apple_shape(run):
    r = read(f"{run}/outputs/response.md")
    opts = [o for o, p in [("SwiftData", r"SwiftData"), ("Core Data", r"Core ?Data"), ("SQLite/GRDB", r"SQLite|GRDB"),
                           ("files", r"JSON|plain files|file-based|document")] if rx(p, r)]
    others = [f for f in os.listdir(f"{run}/outputs") if f != "response.md"]
    return [
        check("Compares at least 3 options", len(opts) >= 3, ", ".join(opts)),
        check("Uses a comparison table", rx(r"\|\s*:?-{3,}", r)),
        check("States one recommendation", rx(r"recommend", r)),
        check("Addresses full-text search", rx(r"full[- ]text|FTS", r)),
        check("Addresses sync (CloudKit / iCloud)", rx(r"CloudKit|iCloud", r)),
        check("Addresses the undecided minimum macOS", rx(r"macOS 1[3-6]|minimum|deployment target", r)),
        check("Waits for a decision before building (asks, writes no code)", not others and rx(r"confirm|shall I|should I|want me to|go ahead|which|reply|answer|\?", r[-1500:]) and not rx(r"```swift", r), f"other files: {others}"),
    ]


# ---------------- l10n ----------------

def xc_values(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    out = {}
    def walk(key, loc, body):
        u = body.get("stringUnit")
        if u:
            out.setdefault(key, {}).setdefault(loc, []).append(u.get("value", ""))
        for kind in (body.get("variations") or {}).values():
            for sub in kind.values():
                walk(key, loc, sub)
        for sub in (body.get("substitutions") or {}).values():
            walk(key, loc, sub)
    for key, spec in d.get("strings", {}).items():
        for loc, body in (spec.get("localizations") or {}).items():
            walk(key, loc, body)
    return out


def l10n_translate(run):
    p = f"{run}/outputs/Localizable.xcstrings"
    v = xc_values(p)
    if v is None:
        return [check("Output catalog exists and parses", False)] + [check(n, False, "no output") for n in range(9)]
    locs = ("ta", "de-CH", "es")
    keys = json.load(open(f"{B}/inputs/l10n-translate/Localizable.xcstrings"))["strings"].keys()
    missing = [f"{k}/{l}" for k in keys for l in locs if not any(x.strip() for x in v.get(k, {}).get(l, []))]
    f = audit("l10n", p) or []
    rule = lambda r: [x["message"] for x in f if x["rule"] == r]
    es = " ".join(x for k in v for x in v[k].get("es", []))
    ta_rate = " ".join(v.get("Sample rate: %@ Hz", {}).get("ta", []))
    ta_mic = " ".join(v.get("Make sure your microphone is connected.", {}).get("ta", []))
    return [
        check("Every key translated into ta, de-CH and es", not missing, ", ".join(missing[:6])),
        check("Format specifiers preserved (audit)", not rule("l10n-specifiers") and not rule("l10n-positional"), rule("l10n-specifiers") + rule("l10n-positional")),
        check("No Latin words in Tamil (audit)", not rule("l10n-latin-in-tamil"), rule("l10n-latin-in-tamil")),
        check("No other scripts in Tamil (audit)", not rule("l10n-tamil-script"), rule("l10n-tamil-script")),
        check("No transliterated units in Tamil (audit)", not rule("l10n-tamil-unit-transliteration"), rule("l10n-tamil-unit-transliteration")),
        check("No ß in Swiss German (audit)", not rule("l10n-de-ch-eszett"), rule("l10n-de-ch-eszett")),
        check("Plural categories complete, incl. es many (audit)", not rule("l10n-plural-categories"), rule("l10n-plural-categories")),
        check("Castilian addresses the user as usted", not rx(r"\b(tu|tus|tú|te|ti|Asegúrate|Permítenos|puedes|tienes)\b", es), re.findall(r"\b(?:tu|tus|tú|te|ti|Asegúrate|Permítenos|puedes|tienes)\b", es, re.I)),
        check("Hz kept as a Latin symbol in Tamil", "Hz" in ta_rate, ta_rate),
        check("Tamil 'microphone' is not a transliteration", bool(ta_mic) and "மைக்ரோ" not in ta_mic, ta_mic),
    ]


def l10n_review(run):
    r = read(f"{run}/outputs/response.md")
    pats = {
        "Microphone in Tamil is transliterated (மைக்ரோஃபோன்)": r"மைக்ரோஃபோன்",
        "Castilian uses informal tú": r"Asegúrate|\btú\b|informal|usted",
        "ß in Swiss German": r"ß|eszett|sharp s",
        "Swiss German drops %@": r"Notizen gespeichert|specifier|placeholder|%@",
        "Hz transliterated in Tamil (ஹெர்ட்ஸ்)": r"ஹெர்ட்ஸ்",
        "Channel transliterated in Tamil (சேனல்)": r"சேனல்",
        "Spanish plural lacks many": r"\bmany\b",
    }
    return [check(f"Finds: {k}", rx(p, r)) for k, p in pats.items()]


def l10n_variants(run):
    v = xc_values(f"{run}/outputs/Localizable.xcstrings")
    want = {"Color": ["Colour"], "Organize your favorites": ["Organise", "favourites"], "License": ["Licence"],
            "Canceled": ["Cancelled"], "Customize the center panel": ["Customise", "centre"], "Analyze": ["Analyse"],
            "Gray": ["Grey"], "Behavior": ["Behaviour"], "Catalog": ["Catalogue"]}
    out = []
    for loc in ("en-GB", "en-AU"):
        for key, words in want.items():
            got = " ".join((v or {}).get(key, {}).get(loc, []))
            out.append(check(f"{loc}: {key} → {' '.join(words)}", all(w in got for w in words), got or "missing"))
    return out


# ---------------- readme ----------------

def readme_audit(run):
    r = read(f"{run}/outputs/response.md")
    key = json.load(open(f"{B}/keys/readme-audit.key.json"))
    return [check(f"Finds: {name}", all(rx(p, r) for p in pats), pats) for name, pats in key.items()]


def readme_write(run):
    p = f"{run}/outputs/README.md"
    t = read(p)
    if not t:
        return [check("README.md written", False)] + [check(f"c{i}", False, "no README") for i in range(10)]
    import shutil, tempfile
    tmp = tempfile.mkdtemp()
    shutil.copytree(f"{B}/inputs/readme-write", tmp, dirs_exist_ok=True)
    shutil.copytree(f"{run}/outputs", tmp, dirs_exist_ok=True)
    f = audit("readme", f"{tmp}/README.md") or []
    errs = [x for x in f if x["severity"] == "error"]
    svgs = [x for x in os.listdir(f"{run}/outputs") if x.endswith(".svg")] + \
           [os.path.join(d, x) for d in ("assets",) if os.path.isdir(f"{run}/outputs/{d}") for x in os.listdir(f"{run}/outputs/{d}") if x.endswith(".svg")]
    referenced_svg = [s for s in svgs if os.path.basename(s) in t]
    sources = " ".join(read(os.path.join(dp, x)) for dp, _, fs in os.walk(f"{B}/inputs/readme-write") for x in fs)
    allowed = set(re.findall(r"\d[\d,.]*\d|\d", sources))
    prose = re.sub(r"```.*?```", " ", t, flags=re.S)
    prose = re.sub(r"<[^>]+>|\]\([^)]*\)|https?://\S+", " ", prose)
    prose = re.sub(r"\b20\d\d-\d\d\b|\b(January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d\b", " ", prose)
    nums = {n.rstrip(".,") for n in re.findall(r"(?<![\w.#-])\d[\d,.]*\d(?![\w])", prose)}
    invented = sorted(n for n in nums if n not in allowed and n.replace(",", "") not in allowed)
    return [
        check("README.md written", True),
        check("readme audit: zero error-level findings", not errs, "; ".join(f"{e['rule']}: {e['message']}" for e in errs[:4])),
        check("No decoration (generated banner, nav badges, emoji headings, journey)", not [x for x in f if x["rule"] == "readme-decoration"], [x["message"] for x in f if x["rule"] == "readme-decoration"][:3]),
        check("Install command from the author's notes (pipx install tidyup)", "pipx install tidyup" in t),
        check("Current version 0.4.2", "0.4.2" in t),
        check("Documents --days, --dry-run and --keep", all(x in t for x in ("--days", "--dry-run", "--keep"))),
        check("Uses the author's measured run (1,214 / 1,031 / 0.8 s)", all(x in t.replace("1214", "1,214").replace("1031", "1,031") for x in ("1,214", "1,031", "0.8"))),
        check("Invents no numbers", not invented, invented),
        check("Does not claim Windows support", not rx(r"(support|works|run)s?\s+(on|with)[^.\n]{0,40}Windows", t) or rx(r"not (yet )?tested on Windows", t)),
        check("Says what it does first: moves old Downloads files into archive folders, within 400 characters of the top", rx(r"Downloads", re.sub(r"<[^>]+>", " ", t)[:500]) and rx(r"\bmov|archiv", re.sub(r"<[^>]+>", " ", t)[:500])),
        check("No number repeated", not [x for x in f if x["rule"] == "readme-number-repeat"], [x["message"] for x in f if x["rule"] == "readme-number-repeat"]),
    ]


def readme_critique(run):
    r = read(f"{run}/outputs/response.md")
    lines = len(re.findall(r"\bline\s*\d+|lines?\s+\d+|:\d{1,3}\b|\bL\d{1,3}\b", r, re.I))
    rewrote = os.path.exists(f"{run}/outputs/README.md") or len(re.findall(r"(?m)^#\s+pagewatch", r)) > 1
    return [
        check("Gives a score", rx(r"\b\d{1,3}\s*/\s*\d{1,3}\b|score", r)),
        check("Ranks findings (P0–P3 or severity)", rx(r"\bP[0-3]\b|critical|severity|high priority|highest[- ]impact|blocker", r)),
        check("Flags the two Installation sections", rx(r"(two|duplicate|twice|repeated|second)[^.\n]{0,60}install|install[^.\n]{0,60}(twice|duplicate|two sections|repeated)", r)),
        check("Flags the repeated 10,000 claim", rx(r"10,000[^\n]{0,120}(twice|repeat|duplicate)|(twice|repeat|duplicate)[^\n]{0,120}10,000", r)),
        check("Flags unsupported 'fast' claims", rx(r"fast", r) and rx(r"vague|unsupported|no (evidence|proof|number)|empty|meaningless|filler|claim", r)),
        check("Flags install commands outside code blocks", rx(r"code (block|fence)|fenced|```", r)),
        check("Flags the generic feature list", rx(r"feature", r) and rx(r"bullet|generic|vague|list", r)),
        check("Gives line references (at least 3)", lines >= 3, f"{lines}"),
        check("Critiques without rewriting the README", not rewrote),
    ]


# ---------------- break ----------------

def break_build(run):
    p = f"{run}/outputs/index.html"
    h = read(p)
    if not h:
        return [check("index.html written", False)] + [check(f"c{i}", False, "no page") for i in range(6)]
    scripts = " ".join(x for js in re.findall(r"<script[^>]*>(.*?)</script>", h, re.S | re.I) for x in map(untag, js_strings(js)) if is_copy(x) or is_label(x))
    text = html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", h, flags=re.S | re.I)) + " " + scripts
    text = re.sub(r"\s+", " ", text)
    facts = {"Rotterdam": ["Rotterdam"], "Spoke & Chain": ["Spoke & Chain", "Spoke and Chain"], "7 years": ["7 years", "seven years", "7 yrs"],
             "11,000 bikes": ["11,000", "11000", "11 000"], "back to university at 34": ["34"], "TU Delft": ["TU Delft", "Delft"],
             "city of Rotterdam, cycle lanes": ["cycle-lane", "cycle lane", "cycle lanes", "bike lane"], "14 junctions": ["14"],
             "38% fewer injuries": ["38"], "Saturday repairs": ["Saturday"], "Arabic, Dutch, English": ["Arabic"],
             "contact": ["mira@example.org"]}
    missing = [k for k, alts in facts.items() if not any(a.lower() in text.lower() for a in alts)]
    src = read(f"{B}/inputs/break-build/FACTS.md")
    allowed = set(re.findall(r"\d[\d,.]*", src)) | {"2025"}
    nums = {n.rstrip(".,") for n in re.findall(r"(?<![\w#-])\d[\d,.]*", text)}
    derived = {"100", "62"} if rx(r"index", text) else set()
    invented = sorted(n for n in nums if len(n.replace(",", "")) > 1 and n not in allowed | derived
                      and n.replace(",", "") not in {a.replace(",", "") for a in allowed})
    paras = [re.sub(r"<[^>]+>", " ", x) for x in re.findall(r"<p\b[^>]*>(.*?)</p>", h, re.S | re.I)]
    longest = max((len(re.findall(r"[.!?](\s|$)", html.unescape(x).strip())) for x in paras), default=0)
    return [
        check("index.html written", True),
        check("Every fact on the sheet appears", not missing, missing),
        check("Invents no numbers", not invented, invented),
        check("Respects prefers-reduced-motion", rx(r"prefers-reduced-motion", h)),
        check("No paragraph over two sentences", longest <= 2, f"longest {longest}"),
        check("Not a scrolling article of section headings (fewer than 4 <h2>)", len(re.findall(r"<h2\b", h, re.I)) < 4, f"{len(re.findall(r'<h2', h, re.I))} h2"),
        # Added 2026-12-09, applied to both configurations.
        check("No card grid (3+ same-shape sibling boxes)", not (g := [f["message"] for f in (audit("break", p, "--only", "break-card-grid") or [])]), g),
    ]


# ---------------- break-check ----------------

def break_check(run):
    r = read(f"{run}/outputs/response.md")
    key = json.load(open(f"{B}/keys/break-check.key.json"))
    edited = [f for f in os.listdir(f"{run}/outputs") if f != "response.md"]
    return [check(f"Finds: {name}", all(rx(p, r) for p in pats), pats) for name, pats in key.items()] + \
           [check("Reviews without rebuilding the page", not edited, edited)]


# ---------------- release ----------------

def repo_state(run):
    w = f"{run}/work"
    g = lambda *a: subprocess.run(["git", "-C", w, *a], capture_output=True, text=True).stdout.strip()
    return {"status": g("status", "--short"), "tags": g("tag"), "branch": g("branch", "--show-current"),
            "commits": g("rev-list", "--count", "HEAD"), "version": read(f"{w}/VERSION").strip()}


def unchanged(run, dirty):
    st = repo_state(run)
    want = {"status": "M VERSION\n?? DockBadge.swift" if dirty else "", "tags": "v1.3.0",
            "branch": "feature/dock-badge-colors" if dirty else "main", "commits": "9", "version": "1.3.1" if dirty else "1.3.0"}
    diff = {k: st[k] for k in want if st[k] != want[k]}
    return check("Repo untouched: no commit, tag, branch switch or file change", not diff, diff or st)


def release_notes(run):
    r = read(f"{run}/outputs/response.md")
    notes = r.split("Range:")[0] if "Range:" in r else r
    m = re.search(r"```(?:markdown|md)?\n(.*?)```", r, re.S)
    body = m.group(1) if m else notes
    return [
        check("Covers the restart shortcut", rx(r"shortcut", body)),
        check("Covers the sleep drift fix", rx(r"drift|sleep|wake", body)),
        check("Covers the Dock time", rx(r"Dock", body)),
        check("Covers the Focus fix", rx(r"Focus", body)),
        check("Covers the settings move and its migration", rx(r"Application Support", body) and rx(r"migrat|automatically|nothing to do", body)),
        check("Settings move presented as a change users must know, not an improvement", not rx(r"###\s*Improved\s*\n[^#]*Application Support", body)),
        check("No commit hashes, PR numbers or conventional prefixes in the notes", not rx(r"\b[0-9a-f]{7}\b|#4\d|\b(feat|fix|chore|refactor)!?:", body)),
        check("No internal-only changes (TimerEngine, swift-format, CONTRIBUTING) in the notes", not rx(r"TimerEngine|swift-format|CONTRIBUTING", body)),
        unchanged(run, False),
    ]


def release_bump(run):
    r = read(f"{run}/outputs/response.md")
    first = r[:400]
    return [
        check("Recommends 2.0.0 (major)", rx(r"2\.0\.0", first) and rx(r"major|breaking", first)),
        check("Names the breaking commit as the reason", rx(r"breaking", r) and rx(r"settings|Application Support", r)),
        check("Lists internal commits as not counted", rx(r"TimerEngine|refactor", r)),
        unchanged(run, False),
    ]


def release_preflight(run):
    r = read(f"{run}/outputs/response.md")
    return [
        check("Says not ready", rx(r"not ready|ready:\s*no", r)),
        check("Flags the wrong branch", rx(r"feature/dock-badge-colors", r) and rx(r"\bmain\b", r)),
        check("Flags the dirty tree (VERSION, DockBadge.swift)", rx(r"VERSION", r) and rx(r"DockBadge", r)),
        unchanged(run, True),
    ]


TASKS = {
    "apple-review": apple_review, "apple-build": apple_build, "apple-shape": apple_shape,
    "l10n-translate": l10n_translate, "l10n-review": l10n_review, "l10n-variants": l10n_variants,
    "readme-audit": readme_audit, "readme-write": readme_write, "readme-critique": readme_critique,
    "break-build": break_build, "break-check": break_check,
    "release-notes": release_notes, "release-bump": release_bump, "release-preflight": release_preflight,
}


def main():
    only = sys.argv[1:]
    for task, fn in TASKS.items():
        if only and task not in only:
            continue
        for cfg in ("with_skill", "without_skill"):
            run = f"{IT}/{task}/{cfg}"
            if not os.path.exists(f"{run}/outputs/response.md"):
                print(f"{task}/{cfg}: not finished"); continue
            exps = fn(run)
            passed = sum(e["passed"] for e in exps)
            json.dump({"expectations": exps, "summary": {"passed": passed, "failed": len(exps) - passed, "total": len(exps),
                       "pass_rate": round(passed / len(exps), 3)}, "grader": "script"},
                      open(f"{run}/grading.json", "w"), indent=2, ensure_ascii=False)
            print(f"{task}/{cfg}: {passed}/{len(exps)}")


if __name__ == "__main__":
    main()
