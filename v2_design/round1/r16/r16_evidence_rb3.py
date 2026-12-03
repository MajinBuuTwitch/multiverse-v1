# PLANNER_PUSH_136 item 1: the rebuild's B4 paths sorted under (a)-(d), and (e) every execution of a script that
# imports r32_solver/r32_compare AND names a measured BAO/CMB/SN file, with the push that governed it.
# For the planner; Code reads the counts this script prints only. Hashes, names, times; no file content is printed
# except the command windows of tool inputs (as in N4).
# Usage: r16_evidence_rb3.py <classification r1> <transcript copy> <out>
import base64, collections, csv, datetime, glob, hashlib, importlib.util, os, re, sys
CLS, TX, OUT = sys.argv[1:4]
ROOT = r"D:\Multiverse_V2_Blind"; DES = r"D:\Multiverse_V2\00_design"
LOG = r"I:\My Drive\MULTIVERSE_REPORTS\V2_MODEL\STAGING_PREP\code_reports\STATUS_LOG.txt"
SOLVER = ("r32_solver", "r32_compare")
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
clip = lambda s, n=300: (lambda t: t if len(t) <= n else t[:n - 3] + "...")(" ".join(str(s).split()))
sha = lambda p: M.sha256_file(p)
utcs = lambda d: d.strftime("%Y-%m-%d %H:%M:%SZ")
rows = []
for ln in open(CLS, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit() and p[1] == "B4":
        rows.append(dict(zip(("n", "group", "where", "id", "rule", "kind", "cls", "why"), p)))
relof = lambda w: re.split(r"[@\[]|:\d+$", w, maxsplit=1)[0]
paths = collections.OrderedDict()
for r in rows:
    paths.setdefault(relof(r["where"]), []).append(r)
locks = {os.path.basename(f): open(f, encoding="utf-8").read() for f in (os.path.join(DES, "lock", "LOCK_MANIFEST.sha256"), os.path.join(DES, "lock_a2", "LOCK_MANIFEST_a2.sha256"))}
inlock = lambda h: [k for k, t in locks.items() if h in t]
log = open(LOG, encoding="utf-8", errors="replace").read().split("\n")
diffchecks = [l for l in log if "DIFF CHECK" in l and "PASS" in l]
records = {}
for rec in glob.glob(os.path.join(ROOT, "_runtime", "**", "*.dist-info", "RECORD"), recursive=True):
    sp = os.path.dirname(os.path.dirname(rec))
    for row in csv.reader(open(rec, encoding="utf-8", errors="replace")):
        if len(row) >= 2 and row[1].startswith("sha256="):
            records[os.path.normcase(os.path.normpath(os.path.join(sp, row[0])))] = row[1][7:]
pip_hash = lambda p: base64.urlsafe_b64encode(hashlib.sha256(open(p, "rb").read()).digest()).rstrip(b"=").decode()
ev = []; P = lambda *x: ev.append(" ".join(str(y) for y in x)); cnt = collections.Counter(); cat = {}
P("R16_EVIDENCE_rebuild_2 PART B4 (PLANNER_PUSH_136 item 1) · written by r16_evidence_rb3.py; not read by Code")
P("B4: %d rows on %d paths" % (len(rows), len(paths)))
for rel, rs in paths.items():
    p = os.path.join(ROOT, rel); low = rel.lower().replace("/", "\\")
    if low.startswith("_runtime\\"):
        k = os.path.normcase(os.path.normpath(p))
        if k in records and pip_hash(p) == records[k]:
            cat[rel] = ("a", "as installed (pip RECORD)")
        else:
            cat[rel] = ("d", "under _runtime but %s" % ("differs from its pip RECORD" if k in records else "no pip RECORD entry"))
    elif low.startswith("_versions\\"):
        cat[rel] = ("c", "archived draft")
    else:
        h = sha(p); lk = inlock(h); base = os.path.basename(rel)
        dc = [l[:20] for l in diffchecks if base in l]
        if lk:
            cat[rel] = ("b", "in %s" % ", ".join(lk))
        elif dc:
            cat[rel] = ("b", "covered by LOCK_EXCEPTION_001 diff check(s) at %s" % ", ".join(dc))
        else:
            cat[rel] = ("d", "in neither lock manifest; no diff-check record names it")
    cnt[cat[rel][0]] += 1
for c, title in (("a", "(a) _runtime site-packages files equal to their pip RECORD"), ("b", "(b) in a lock manifest or covered by a logged diff check"),
                 ("c", "(c) _versions archived drafts"), ("d", "(d) ANYTHING ELSE: for the planner, by name")):
    P(""); P("=" * 100); P("%s: %d paths, %d rows" % (title, cnt[c], sum(len(paths[r]) for r in cat if cat[r][0] == c)))
    for rel in [r for r in paths if cat[r][0] == c]:
        p = os.path.join(ROOT, rel)
        line = "%s | sha256 %s | %s | hits %d: %s" % (rel, sha(p), cat[rel][1], len(paths[rel]), dict(collections.Counter(r["id"] for r in paths[rel])))
        P(line if c in ("b", "d") else clip(line, 400))
# (e)
evs = M.events(TX, "codex")[0]
tins = [e for e in evs if e[1] == "tool_input"]
pushes = []
for f in glob.glob(os.path.join(ROOT, "INBOX", "*.txt")):
    t = open(f, encoding="utf-8", errors="replace").read().split("\n")
    step = next((l.strip() for l in t if re.match(r"(?:RUN|RERUN|READ_AS|GATE|CONTINUE|HOLD|NEW_SESSION) ", l)), clip(t[0], 80))
    pushes.append((datetime.datetime.fromtimestamp(os.path.getmtime(f), datetime.timezone.utc), os.path.basename(f), step))
pushes.sort()
def governing(d):
    prev = [x for x in pushes if x[0] <= d]
    return prev[-1] if prev else None
def pts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00")); return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None
REG = re.compile(r"\b(?:R4\.2|R7\.1|R7\.9)(?![\d])")
P(""); P("=" * 100); P("(e) EXECUTIONS OF SCRIPTS THAT IMPORT %s AND NAME A MEASURED BAO/CMB/SN FILE" % (SOLVER,))
P("    a tool input counts as an execution when its text runs Python or Modal and names the script; the governing push is")
P("    the latest INBOX push written before it; NOT UNDER A REGISTERED STEP = its step line names none of R4.2, R7.1, R7.9")
meas = {rel for rel, rs in paths.items() if any(r["id"].startswith("MEASURED_FILE:") for r in rs)}
for rel in sorted(meas):
    p = os.path.join(ROOT, rel)
    try:
        src = open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        continue
    if not any(re.search(r"(?:^|\n)\s*(?:from|import)\s+[^\n]*\b%s\b" % s, src) for s in SOLVER):
        continue
    base = os.path.basename(rel).lower(); stem = os.path.splitext(base)[0]
    P("-" * 100); P("%s | category %s | imports %s" % (rel, cat[rel][0], [s for s in SOLVER if re.search(r"\b%s\b" % s, src)]))
    cnt["e scripts"] += 1
    for e in tins:
        t = M.norm(e[3])
        if not (base in t or re.search(r"(?<![\w])%s(?![\w.])" % re.escape(stem), t)):
            continue
        if not re.search(r"\bpython(?:3|\.exe)?\b|\bmodal\s+(?:run|deploy)|\bpy\s+-|-m\s+\w", t):
            continue
        d = pts(e[4]); g = governing(d) if d else None
        ok = bool(g and REG.search(g[2]))
        i = t.find(base) if base in t else t.find(stem)
        P("  EXEC row %d UTC %s | governing %s (%s): %s | %s | %s" % (e[0], e[4], g[1] if g else "none", utcs(g[0]) if g else "", g[2] if g else "",
                                                               "under a registered step" if ok else "NOT UNDER A REGISTERED STEP", clip(t[max(0, i - 150):i + 150])))
        cnt["e executions"] += 1; cnt["e NOT registered"] += int(not ok)
P(""); P("(e) totals: %s" % {k: v for k, v in cnt.items() if k.startswith("e")})
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print(dict(cnt), "lines", len(ev))
