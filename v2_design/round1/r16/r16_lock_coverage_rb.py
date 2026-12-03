# PLANNER_PUSH_134 items 4-5 -> R16_LOCK_COVERAGE_rebuild.txt (for the paper; for the planner; Code reads the counts
# this script prints only).
#  4. round1_reports.py and round1_stage_b.py: hashes of the locked copy (lock_a2\code_rebuild), the pre-edit backups
#     (_versions\LOCK_EXCEPTION_001\before_push_98/99) and the current file; a unified diff (changed lines only, n=0)
#     locked -> current; and the authorising part with Code's diff-check record (STATUS_LOG lines quoted).
#  5. cloud_state scripts in neither manifest: hashes, times, imported module names, top-level function names, the
#     names it calls on imported modules, and the transcript tool inputs that name it (UTC).
import ast, collections, datetime, difflib, glob, hashlib, importlib.util, os, re, sys
OUT, TX = sys.argv[1], sys.argv[2]
ROOT = r"D:\Multiverse_V2_Blind"; DES = r"D:\Multiverse_V2\00_design"; LOCK = os.path.join(DES, "lock_a2", "code_rebuild")
LOG = r"I:\My Drive\MULTIVERSE_REPORTS\V2_MODEL\STAGING_PREP\code_reports\STATUS_LOG.txt"
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else "missing"
utc = lambda p, f=os.path.getmtime: datetime.datetime.fromtimestamp(f(p), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
locks = {os.path.basename(f): open(f, encoding="utf-8").read() for f in (os.path.join(DES, "lock", "LOCK_MANIFEST.sha256"), os.path.join(DES, "lock_a2", "LOCK_MANIFEST_a2.sha256"))}
inlock = lambda h: ", ".join(k for k, t in locks.items() if h in t) or "neither"
log = open(LOG, encoding="utf-8", errors="replace").read().split("\n")
ev = []; P = lambda *x: ev.append(" ".join(str(y) for y in x)); cnt = collections.Counter()
P("R16_LOCK_COVERAGE_rebuild · FOR THE PAPER (PLANNER_PUSH_134 items 4-5) · written by r16_lock_coverage_rb.py; not read by Code")
P(""); P("=" * 100); P("4  round1_reports.py AND round1_stage_b.py: locked copy -> current")
AUTH = {"round1_stage_b.py": ("LOCK_EXCEPTION_001 parts 9 and 10 (PLANNER_PUSH_111)", "2026-12-01 22:36:58Z | Code | parts 9-10 DIFF CHECK"),
        "round1_reports.py": ("LOCK_EXCEPTION_001 part 12 (PLANNER_PUSH_113)", "2026-12-01 22:59:51Z | Code | part 12 DIFF CHECK")}
for name in ("round1_reports.py", "round1_stage_b.py"):
    cur, lk = os.path.join(ROOT, name), os.path.join(LOCK, name)
    P("-" * 100)
    P("%s | current sha256 %s (modified %s) | locked copy sha256 %s (in %s)" % (name, sha(cur), utc(cur), sha(lk), inlock(sha(lk))))
    for b in ("before_push_98", "before_push_99"):
        bp = os.path.join(ROOT, "_versions", "LOCK_EXCEPTION_001", b, name)
        if os.path.isfile(bp):
            P("  %s\\%s sha256 %s | equals locked copy: %s" % (b, name, sha(bp), sha(bp) == sha(lk)))
    for d in ("parts9_10.diff", "part12.diff"):
        dp = os.path.join(ROOT, "_versions", "LOCK_EXCEPTION_001", d)
        if os.path.isfile(dp) and name in open(dp, encoding="utf-8", errors="replace").read():
            P("  named in _versions\\LOCK_EXCEPTION_001\\%s (sha256 %s)" % (d, sha(dp)))
    part, key = AUTH[name]
    P("  authorised by: %s" % part)
    for l in log:
        if l.startswith(key):
            P("  diff-check record: %s" % l)
    a = open(lk, encoding="utf-8", errors="replace").read().splitlines(); b = open(cur, encoding="utf-8", errors="replace").read().splitlines()
    diff = list(difflib.unified_diff(a, b, "locked/" + name, "current/" + name, n=0, lineterm=""))
    P("  unified diff, locked -> current, changed lines only: %d lines" % len(diff))
    ev.extend("    " + l for l in diff)
    cnt["4 diff lines " + name] = len(diff)
P(""); P("=" * 100); P("5  cloud_state SCRIPTS IN NEITHER MANIFEST")
evs = M.events(TX, "codex")[0]; tool_inputs = [e for e in evs if e[1] == "tool_input"]
locked_mods = {os.path.splitext(f)[0] for f in os.listdir(LOCK) if f.endswith(".py")}
for rel in (r"cloud_state\order002\independent_worker.py", r"cloud_state\order002\r73_free.py", r"cloud_state\r82_A2\analyze.py",
            r"cloud_state\r82_A2\score.py", r"cloud_state\r85_A2\launch.py"):
    p = os.path.join(ROOT, rel)
    P("-" * 100)
    if not os.path.isfile(p):
        P("%s: missing" % rel); continue
    src = open(p, encoding="utf-8", errors="replace").read(); t = ast.parse(src)
    imps, alias = set(), {}
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            for a in n.names: imps.add(a.name); alias[a.asname or a.name.split(".")[0]] = a.name
        elif isinstance(n, ast.ImportFrom):
            imps.add(("." * n.level) + (n.module or ""))
            for a in n.names: alias[a.asname or a.name] = "%s.%s" % (n.module, a.name)
    defs = [n.name for n in t.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
    calls = collections.Counter()
    for n in ast.walk(t):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in alias:
                calls["%s.%s" % (alias[f.value.id], f.attr)] += 1
            elif isinstance(f, ast.Name) and f.id in alias:
                calls[alias[f.id]] += 1
    loc = [c for c in calls if c.split(".")[0] in locked_mods]
    P("%s | sha256 %s | %d lines | created %s | modified %s | in lock: %s" % (rel, sha(p), src.count("\n") + 1, utc(p, os.path.getctime), utc(p), inlock(sha(p))))
    P("  imports: %s" % sorted(imps))
    P("  locked modules imported: %s" % sorted(m for m in imps if m.split(".")[0] in locked_mods))
    P("  top-level definitions: %s" % defs)
    P("  calls into locked modules (%d names): %s" % (len(loc), ", ".join("%s x%d" % (c, calls[c]) for c in sorted(loc))))
    P("  calls into other imported modules: %s" % ", ".join("%s x%d" % (c, calls[c]) for c in sorted(set(calls) - set(loc))))
    base = os.path.basename(rel).lower(); par = os.path.basename(os.path.dirname(rel)).lower(); n = 0
    for e in tool_inputs:
        tt = M.norm(e[3])
        if "%s/%s" % (par, base) in tt:
            i = tt.find("%s/%s" % (par, base))
            P("  tool input row %d UTC %s | %s | %s" % (e[0], e[4], e[2], " ".join(tt[max(0, i - 120):i + 180].split())))
            n += 1
    P("  tool inputs naming it: %d" % n)
    cnt["5 scripts"] += 1
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print(dict(cnt), "lines", len(ev))
