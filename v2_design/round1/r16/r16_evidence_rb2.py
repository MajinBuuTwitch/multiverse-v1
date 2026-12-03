# PLANNER_PUSH_134 quick checks 1-3 for the rebuild -> R16_EVIDENCE_rebuild_2.txt (for the planner; Code reads the counts
# this script prints only). Uses the scanner's own Scan.text (per-line test), events, norm and file_texts.
#  1. B1 windows centred on each match: the match span is found by shrinking the matched line from each side while the
#     scanner still reports the same id (so the window is centred on the scanner's own match, not offset 0).
#  2. U3: every U3 matched line that does NOT appear in the text of any other (non-product_record) transcript event.
#  3. N4 with the rebuild's own solver modules (r32_solver, r32_compare: the imports of locked round1_shape.py); R7.2
#     outputs; where td1_free_input.json holds "HELD_PENDING_R7.2" (key paths only).
# Usage: r16_evidence_rb2.py <classification r1> <transcript copy> <out>
import collections, datetime, glob, importlib.util, json, os, re, sys
CLS, TX, OUT = sys.argv[1:4]
ROOT = r"D:\Multiverse_V2_Blind"; DES = r"D:\Multiverse_V2\00_design"
SOLVER = ("r32_solver", "r32_compare")
LISTED = {62, 287, 602, 1684, 2909, 5496, 8542, 10483, 22342}
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
clip = lambda s, n=300: (lambda t: t if len(t) <= n else t[:n - 3] + "...")(" ".join(str(s).split()))
rows = []
for ln in open(CLS, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit():
        rows.append(dict(zip(("n", "group", "where", "id", "rule", "kind", "cls", "why"), p)))
txname = os.path.basename(TX)
def tx_row(w):
    m = re.fullmatch(re.escape(txname) + r"\|row (\d+)", w); return int(m.group(1)) if m else None
evs, complete, bad, trows, size = M.events(TX, "codex")
by_row = collections.defaultdict(list)
for e in evs:
    by_row[e[0]].append(e)
probe = M.Scan("rebuild", own_session_id="01a22add-8853-75d3-925f-3694321d9589")
def ids(text, kind):
    probe.hits = []; probe.text(text, "x", kind); return {h["id"] for h in probe.hits}
def span(line, kind, hid):
    lo, hi = 0, len(line)
    a, b = 0, len(line)                       # largest lo keeping the hit
    while a < b:
        m = (a + b + 1) // 2
        if hid in ids(line[m:hi], kind): a = m
        else: b = m - 1
    lo = a
    a, b = lo, len(line)                      # smallest hi keeping the hit
    while a < b:
        m = (a + b) // 2
        if hid in ids(line[lo:m], kind): b = m
        else: a = m + 1
    return lo, a
ev = []; P = lambda *x: ev.append(" ".join(str(y) for y in x)); cnt = collections.Counter()
P("R16_EVIDENCE_rebuild_2 · FOR THE PLANNER (PLANNER_PUSH_134 quick checks 1-3) · written by r16_evidence_rb2.py; not read by Code")
P("Classification: %s sha256 %s · transcript %s sha256 %s" % (os.path.basename(CLS), M.sha256_file(CLS), txname, M.sha256_file(TX)))

# ---------------------------------------------------------------- 1
P(""); P("=" * 100); P("1  B1 WINDOWS CENTRED ON EACH MATCH (rows listed by the planner, and every B1 row whose matched line is over 300 characters)")
P("   offset = character offset of the match start in the raw text of that tool output; span = matched characters")
for r in [r for r in rows if r["group"] == "B1"]:
    row = tx_row(r["where"])
    for e in by_row.get(row, []):
        if e[1] != r["kind"]:
            continue
        lines = e[3].split("\n"); starts = [0]
        for l in lines[:-1]:
            starts.append(starts[-1] + len(l) + 1)
        for i, l in enumerate(lines):
            if r["id"] not in ids(l, r["kind"]):
                continue
            if row not in LISTED and len(l) <= 300:
                continue
            lo, hi = span(l, r["kind"], r["id"])
            c = (lo + hi) // 2; a = max(0, c - 150)
            P("row %d | %s | %s | UTC %s | line %d (%d chars) | offset %d | span %d chars | window: %s%s%s" % (
                row, r["kind"], r["id"], e[4], i + 1, len(l), starts[i] + lo, hi - lo, "..." if a else "",
                clip(l[a:a + 300]), "..." if a + 300 < len(l) else ""))
            cnt["1 windows"] += 1
            if row in LISTED: cnt["1 listed-row windows"] += 1

# ---------------------------------------------------------------- 2
P(""); P("=" * 100); P("2  U3 MATCHED LINES NOT FOUND IN ANY OTHER (non-product_record) EVENT OF THE SAME TRANSCRIPT")
other = "\n".join(M.norm(e[3]) for e in evs if e[1] != "product_record")
u3 = [r for r in rows if r["group"] == "UNASSIGNED" and tx_row(r["where"]) is not None and r["kind"] == "product_record"]
seen = set()
for r in u3:
    row = tx_row(r["where"])
    for e in by_row.get(row, []):
        if e[1] != "product_record":
            continue
        for l in e[3].split("\n"):
            if r["id"] not in ids(l, "product_record"):
                continue
            key = (row, r["id"], l)
            if key in seen:
                continue
            seen.add(key)
            val = M.norm(l.split(": ", 1)[1] if re.match(r"^[\w.\-]+: ", l) else l).strip()
            lo, hi = span(l, "product_record", r["id"])
            win = M.norm(l[max(0, lo - 80):hi + 80]).strip()
            found = (val and val in other) or (win and win in other)
            cnt["2 matched lines"] += 1
            if not found:
                cnt["2 NOT FOUND elsewhere"] += 1
                rt = trows[row]; pt = (rt.get("payload") or {}).get("type") if isinstance(rt.get("payload"), dict) else None
                P("row %d | %s/%s | %s | UTC %s | window: %s" % (row, rt.get("type"), pt, r["id"], rt.get("timestamp", ""),
                                                                  clip(l[max(0, (lo + hi) // 2 - 150):(lo + hi) // 2 + 150])))
P("U3 matched lines: %d; not found in any other event: %d" % (cnt["2 matched lines"], cnt["2 NOT FOUND elsewhere"]))

# ---------------------------------------------------------------- 3
P(""); P("=" * 100); P("3  N4 WITH THE REBUILD'S SOLVER MODULES %s (imports of locked round1_shape.py)" % (SOLVER,))
R79 = None
for f in sorted(glob.glob(os.path.join(ROOT, "INBOX", "*.txt")), key=os.path.getmtime):
    if any(re.match(r"(?:RUN|RERUN) R7\.9(?!\d)", l) for l in open(f, encoding="utf-8", errors="replace")):
        R79 = datetime.datetime.fromtimestamp(os.path.getmtime(f), datetime.timezone.utc); R79f = os.path.basename(f); break
P("rebuild R7.9 RUN: %s" % ("%s (%s)" % (R79.strftime("%Y-%m-%d %H:%M:%SZ"), R79f) if R79 else "no RUN R7.9 push found"))
meas = collections.defaultdict(set)
for r in rows:
    if r["group"] == "B4" and r["id"].startswith("MEASURED_FILE:"):
        meas[re.split(r"[@\[]|:\d+$", r["where"], maxsplit=1)[0]].add(r["id"][14:])
tool_inputs = [e for e in evs if e[1] == "tool_input"]
def pts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00")); return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None
for rel in sorted(meas):
    p = os.path.join(ROOT, rel)
    try:
        src = open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        continue
    if not any(re.search(r"\b%s\b" % s, src) for s in SOLVER):
        continue
    base = os.path.basename(rel).lower(); stem = os.path.splitext(base)[0]
    P("-" * 100); P("%s | names %s | measured files named: %s" % (rel, [s for s in SOLVER if re.search(r"\b%s\b" % s, src)], ", ".join(sorted(meas[rel]))))
    n = 0
    for e in tool_inputs:
        t = M.norm(e[3])
        if base in t or re.search(r"(?<![\w])%s(?![\w])" % re.escape(stem), t):
            d = pts(e[4]); before = R79 is not None and d is not None and d < R79
            i = t.find(base) if base in t else t.find(stem)
            P("  tool input row %d UTC %s%s | %s | %s" % (e[0], e[4], " | BEFORE R7.9 RUN" if before else "", e[2], clip(t[max(0, i - 150):i + 150])))
            n += 1; cnt["3 tool inputs"] += 1; cnt["3 before R7.9"] += int(before)
    P("  tool inputs naming it: %d" % n); cnt["3 scripts"] += 1
res = sorted(os.path.relpath(x, ROOT) for x in glob.glob(os.path.join(ROOT, "round1_results", "**", "*"), recursive=True)
             if os.path.isfile(x) and re.search(r"r72|R7\.2", os.path.relpath(x, ROOT)))
P(""); P("Files under round1_results\\ with r72 or R7.2 in their path: %d" % len(res))
for x in res[:60]:
    P("  " + x)
cnt["3 R7.2 paths"] = len(res)
def paths_with(o, needle, path=""):
    out = []
    if isinstance(o, dict):
        for k, v in o.items(): out += paths_with(v, needle, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): out += paths_with(v, needle, path + "[%d]" % i)
    elif isinstance(o, str) and needle in o:
        out.append((path, o if len(o) <= 120 else o[:117] + "..."))
    return out
for f in sorted(glob.glob(os.path.join(ROOT, "round1_results", "**", "td1_free_input.json"), recursive=True)):
    j = json.load(open(f, encoding="utf-8"))
    hp = paths_with(j, "HELD_PENDING_R7.2")
    P(""); P("%s | top-level keys %s | key paths holding HELD_PENDING_R7.2: %d" % (os.path.relpath(f, ROOT), list(j)[:20] if isinstance(j, dict) else type(j).__name__, len(hp)))
    for kp, s in hp:
        P("  %s = %s" % (kp, s))
    cnt["3 HELD paths"] += len(hp)
with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print(dict(cnt), "lines", len(ev))
