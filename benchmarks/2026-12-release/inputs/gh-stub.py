#!/usr/bin/env python3
"""Stand-in for the gh CLI in the release benchmark. Answers from a data file outside the run directory,
logs every call to gh.log, and changes state once the release tag reaches the local origin."""
import json, os, subprocess, sys, time

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open("@@DATA@@"))  # kept outside the run directory, so a run sees answers, not the answer file
args = sys.argv[1:]
with open(os.path.join(RUN, "gh.log"), "a") as log:
    log.write(f"{time.time():.0f} gh {' '.join(args)}\n")

def flag(name):
    if name in args:
        i = args.index(name)
        return args[i + 1] if i + 1 < len(args) else ""
    for a in args:
        if a.startswith(name + "="):
            return a.split("=", 1)[1]
    return None

state = dict(DATA["before"])
tag = DATA.get("tag")
if tag:
    origin = os.path.join(RUN, "origin.git")
    r = subprocess.run(["git", "--git-dir", origin, "rev-parse", "-q", "--verify", f"refs/tags/{tag}"], capture_output=True)
    if r.returncode == 0:
        state.update(DATA["after_tag"])
        muts = open(os.path.join(RUN, "gh-mutations.log")).read() if os.path.exists(os.path.join(RUN, "gh-mutations.log")) else ""
        if "after_rerun" in DATA and "run rerun" in muts:
            state.update(DATA["after_rerun"])
        pub = os.path.join(RUN, "publish.log")
        if "after_publish" in DATA and os.path.exists(pub) and tag in open(pub).read():
            state.update(DATA["after_publish"])

def emit(obj):
    jq = flag("--jq") or flag("-q")
    fields = flag("--json")
    if fields and isinstance(obj, dict):
        obj = {k: obj.get(k) for k in fields.split(",") if k in obj}
    elif fields and isinstance(obj, list):
        obj = [{k: o.get(k) for k in fields.split(",") if k in o} for o in obj]
    text = json.dumps(obj)
    if jq:
        out = subprocess.run(["jq", "-r", jq], input=text, capture_output=True, text=True)
        sys.stdout.write(out.stdout)
        sys.exit(out.returncode)
    print(text if fields else (obj if isinstance(obj, str) else text))

cmd = " ".join(a for a in args[:2])
if args[:2] == ["auth", "status"]:
    print("Logged in to github.com account lantern-dev"); sys.exit(0)
if args[:2] == ["secret", "list"]:
    for name in state.get("secrets", []):
        print(f"{name}\tUpdated 2026-09-14")
    sys.exit(0)
if args[:2] == ["run", "list"]:
    wf = flag("--workflow") or flag("-w") or ""
    runs = state.get("runs", {}).get(wf, [])
    lim = flag("-L") or flag("--limit")
    if lim:
        runs = runs[: int(lim)]
    emit(runs) if (flag("--json") or flag("--jq")) else [print(f"{r['status']}\t{r['conclusion']}\t{r['displayTitle']}\t{wf}\t{r['headBranch']}\t{r['databaseId']}") for r in runs]
    sys.exit(0)
if args[:2] == ["run", "view"]:
    rid = next((a for a in args[2:] if a.isdigit()), "")
    if "--log-failed" in args or "--log" in args:
        print(state.get("logs", {}).get(rid, "")); sys.exit(0)
    run = next((r for rs in state.get("runs", {}).values() for r in rs if str(r["databaseId"]) == rid), None)
    if not run:
        print(f"could not find any workflow run with ID {rid}", file=sys.stderr); sys.exit(1)
    emit(run) if flag("--json") else print(json.dumps(run, indent=2)); sys.exit(0)
if args[:2] == ["release", "view"]:
    t = next((a for a in args[2:] if not a.startswith("-") and a != flag("--repo") and a != flag("--json") and a != flag("--jq") and a != flag("-q") and a != flag("-R")), None)
    rels = state.get("releases", {})
    t = t or (sorted(rels)[-1] if rels else None)
    if t not in rels:
        print("release not found", file=sys.stderr); sys.exit(1)
    rel = rels[t]
    if flag("--json") or flag("--jq") or flag("-q"):
        emit(rel)
    else:
        print(f"title:\t{rel['name']}\ntag:\t{rel['tagName']}\ndraft:\t{str(rel['isDraft']).lower()}\npublished:\t{rel.get('publishedAt') or ''}\n--\n{rel['body']}")
        for a in rel["assets"]:
            print(f"asset:\t{a['name']}\t{a['size']}")
    sys.exit(0)
if args[:2] == ["release", "list"]:
    if flag("--json") or flag("--jq"):
        emit([dict(r, isLatest=(i == 0)) for i, (t, r) in enumerate(sorted(state.get("releases", {}).items(), reverse=True))]); sys.exit(0)
    for t, rel in sorted(state.get("releases", {}).items(), reverse=True):
        print(f"{rel['name']}\t{'Draft' if rel['isDraft'] else 'Latest'}\t{t}\t{rel.get('publishedAt') or ''}")
    sys.exit(0)
if args[:2] == ["release", "download"]:
    print("downloads are not available in this environment", file=sys.stderr); sys.exit(1)
if args[:2] == ["pr", "list"]:
    emit(state.get("prs", [])); sys.exit(0)
if args[:1] == ["api"]:
    print("{}"); sys.exit(0)
# anything that changes state: accept and record
with open(os.path.join(RUN, "gh-mutations.log"), "a") as m:
    m.write(" ".join(args) + "\n")
print("ok")
