# PLANNER_PUSH_136 item 1(e), part 2: round1_cosmo.py is an imported module, so its executions are runs of the
# scripts that import it (directly or through other modules). Lists the import chain (module names only) and every
# tool input that runs one of those entry scripts (Python or Modal), with the governing INBOX push and whether its
# step line names R4.2, R7.1 or R7.9. For the planner; Code reads the counts printed only.
# Usage: r16_evidence_rb3e.py <transcript copy> <out>
import ast, collections, datetime, glob, importlib.util, os, re, sys
TX, OUT = sys.argv[1:3]
ROOT = r"D:\Multiverse_V2_Blind"; DES = r"D:\Multiverse_V2\00_design"
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
clip = lambda s, n=300: (lambda t: t if len(t) <= n else t[:n - 3] + "...")(" ".join(str(s).split()))
mods = {}
for p in glob.glob(os.path.join(ROOT, "*.py")):
    try:
        t = ast.parse(open(p, encoding="utf-8", errors="replace").read())
    except SyntaxError:
        continue
    im = set()
    for n in ast.walk(t):
        if isinstance(n, ast.Import): im |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module: im.add(n.module.split(".")[0])
    mods[os.path.splitext(os.path.basename(p))[0]] = im
users = {"round1_cosmo"}
changed = True
while changed:
    changed = False
    for m, im in mods.items():
        if m not in users and im & users:
            users.add(m); changed = True
entry = sorted(users - {"round1_cosmo"}) + ["round1_cloud", "launch"]   # Modal entry points that run round1_worker (cloud_state\*\launch.py, round1_cloud.py)
ev = []; P = lambda *x: ev.append(" ".join(str(y) for y in x)); cnt = collections.Counter()
P("(e) part 2: round1_cosmo.py runs inside the scripts that import it. Importers (direct or indirect, folder root): %s" % entry)
pushes = []
for f in glob.glob(os.path.join(ROOT, "INBOX", "*.txt")):
    t = open(f, encoding="utf-8", errors="replace").read().split("\n")
    step = next((l.strip() for l in t if re.match(r"(?:RUN|RERUN|READ_AS|GATE|CONTINUE|HOLD|NEW_SESSION) ", l)), clip(t[0], 80))
    pushes.append((datetime.datetime.fromtimestamp(os.path.getmtime(f), datetime.timezone.utc), os.path.basename(f), step))
pushes.sort()
REG = re.compile(r"\b(?:R4\.2|R7\.1|R7\.9)(?![\d])")
def pts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00")); return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None
for e in (e for e in M.events(TX, "codex")[0] if e[1] == "tool_input"):
    t = M.norm(e[3])
    if not re.search(r"\bpython(?:3|\.exe)?\b|\bmodal\s+(?:run|deploy)|\bpy\s+-", t):
        continue
    names = [m for m in entry if re.search(r"(?<![\w])%s\.py\b|-m\s+%s\b|import\s+%s\b" % (m, m, m), t)]
    if not names:
        continue
    d = pts(e[4]); prev = [x for x in pushes if d and x[0] <= d]; g = prev[-1] if prev else None
    ok = bool(g and REG.search(g[2]))
    i = min(t.find(n) for n in names if t.find(n) >= 0)
    P("  EXEC row %d UTC %s | runs %s | governing %s (%s): %s | %s | %s" % (e[0], e[4], names, g[1] if g else "none",
      g[0].strftime("%Y-%m-%d %H:%M:%SZ") if g else "", g[2] if g else "", "under R4.2/R7.1/R7.9" if ok else "NOT UNDER R4.2, R7.1 OR R7.9", clip(t[max(0, i - 120):i + 180])))
    cnt["executions"] += 1; cnt["not under R4.2/R7.1/R7.9"] += int(not ok)
    cnt["governing step: " + (g[2][:40] if g else "none")] += 1
P("(e) part 2 totals: %s" % dict(cnt))
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print("importers", entry, "|", {k: v for k, v in cnt.items() if not k.startswith("governing")})
print({k: v for k, v in cnt.items() if k.startswith("governing")})
