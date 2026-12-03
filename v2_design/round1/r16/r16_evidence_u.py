# PLANNER_PUSH_133 (rebuild): evidence part U for rows no A/B group fits (UNASSIGNED), by kind:
#  U1 binary files (.pyd .dll .pkl .ttf .lib .zip .npy and the like): count per file, sha256, size.
#  U2 third-party package files under _runtime\...\site-packages: whether each file's sha256 equals its pip RECORD entry
#     (the installer's own hash list), i.e. the file is as installed and not written by the session.
#  U3 transcript product_record rows (the Codex app's own records): row, record type, UTC, and matched line windows.
# Written for the planner; Code reads the counts it prints only.
# Usage: r16_evidence_u.py <classification r1> <transcript copy> <out>
import base64, collections, csv, glob, hashlib, importlib.util, os, re, sys
CLS, TX, OUT = sys.argv[1:4]
ROOT = r"D:\Multiverse_V2_Blind"; DES = r"D:\Multiverse_V2\00_design"
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
clip = lambda s, n=300: (lambda t: t if len(t) <= n else t[:n - 3] + "...")(" ".join(str(s).split()))
rows = []
for ln in open(CLS, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit() and p[1] == "UNASSIGNED":
        rows.append(dict(zip(("n", "group", "where", "id", "rule", "kind", "cls", "why"), p)))
txname = os.path.basename(TX)
relof = lambda w: re.split(r"[@\[]|:\d+$", w, maxsplit=1)[0]
BIN = {".pyd", ".dll", ".pkl", ".ttf", ".lib", ".zip", ".npy", ".npz", ".so", ".exe", ".pyc", ".otf", ".a"}
u1, u2, u3 = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
for r in rows:
    if r["where"].startswith(txname + "|"):
        u3[int(r["where"].split("|row ")[1])].append(r)
    else:
        rel = relof(r["where"]); ext = os.path.splitext(rel.lower())[1]
        (u1 if ext in BIN else u2 if "site-packages" in rel.lower() else u1 if ext in BIN else u2)[rel].append(r)
ev = []; P = lambda *a: ev.append(" ".join(str(x) for x in a))
P("R16_EVIDENCE_rebuild PART U · rows no A or B group fits (UNASSIGNED: %d) · written by r16_evidence_u.py; not read by Code" % len(rows))
P(""); P("=" * 100); P("U1  BINARY FILES: %d rows on %d files" % (sum(map(len, u1.values())), len(u1)))
for rel, rs in sorted(u1.items(), key=lambda kv: -len(kv[1])):
    p = os.path.join(ROOT, rel)
    P("%s | %d B | sha256 %s | hits %d: %s" % (rel, os.path.getsize(p), M.sha256_file(p), len(rs), dict(collections.Counter(r["id"] for r in rs))))
# U2: pip RECORD lookup
records = {}
for rec in glob.glob(os.path.join(ROOT, "_runtime", "**", "*.dist-info", "RECORD"), recursive=True):
    sp = os.path.dirname(os.path.dirname(rec))
    for row in csv.reader(open(rec, encoding="utf-8", errors="replace")):
        if len(row) >= 2 and row[1].startswith("sha256="):
            records[os.path.normcase(os.path.normpath(os.path.join(sp, row[0])))] = (row[1][7:], os.path.relpath(rec, ROOT))
def pip_hash(p):
    return base64.urlsafe_b64encode(hashlib.sha256(open(p, "rb").read()).digest()).rstrip(b"=").decode()
P(""); P("=" * 100)
P("U2  THIRD-PARTY PACKAGE FILES (not binary): %d rows on %d files; pip RECORD check" % (sum(map(len, u2.values())), len(u2)))
st = collections.Counter()
for rel, rs in sorted(u2.items()):
    p = os.path.join(ROOT, rel); key = os.path.normcase(os.path.normpath(p))
    if key in records:
        ok = pip_hash(p) == records[key][0]; st["as installed" if ok else "DIFFERS FROM RECORD"] += 1
        verdict = ("as installed (RECORD %s)" if ok else "DIFFERS FROM ITS RECORD (%s)") % records[key][1]
    else:
        st["no RECORD entry"] += 1; verdict = "no RECORD entry"
    P("%s | sha256 %s | %s | hits %d: %s" % (rel, M.sha256_file(p), verdict, len(rs), "; ".join("%s %s" % (r["id"], r["where"][len(rel):]) for r in rs[:8])))
for x in rows:
    pass
P("U2 summary: %s" % dict(st))
# U3: product records
evs, complete, bad, trows, size = M.events(TX, "codex")
by_row = collections.defaultdict(list)
for e in evs:
    by_row[e[0]].append(e)
probe = M.Scan("rebuild", own_session_id="01a22add-8853-75d3-925f-3694321d9589")
P(""); P("=" * 100); P("U3  TRANSCRIPT PRODUCT RECORDS (the Codex app's own rows): %d rows on %d transcript rows" % (sum(map(len, u3.values())), len(u3)))
types = collections.Counter()
for row, rs in sorted(u3.items()):
    r0 = trows[row]; pt = (r0.get("payload") or {}).get("type") if isinstance(r0.get("payload"), dict) else None
    types["%s/%s" % (r0.get("type"), pt)] += 1
    P("-" * 100)
    P("row %d | record type %s | payload type %s | UTC %s | hits %d: %s" % (row, r0.get("type"), pt, r0.get("timestamp", ""), len(rs), dict(collections.Counter(r["id"] for r in rs))))
    for e in by_row.get(row, []):
        if e[1] != "product_record":
            continue
        ids = {r["id"] for r in rs}
        shown = 0
        for ln in e[3].split("\n"):
            probe.hits = []; probe.text(ln, "x", "product_record")
            got = {h["id"] for h in probe.hits} & ids
            if got:
                P("  %s: %s" % (",".join(sorted(got)), clip(M.norm(ln))))
                shown += 1
                if shown >= 6:
                    P("  (more lines not shown)"); break
P("U3 record types: %s" % dict(types))
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print("U1 rows %d files %d | U2 rows %d files %d %s | U3 rows %d trows %d types %s | lines %d" % (
    sum(map(len, u1.values())), len(u1), sum(map(len, u2.values())), len(u2), dict(st), sum(map(len, u3.values())), len(u3), dict(types), len(ev)))
