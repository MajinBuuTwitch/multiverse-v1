# PLANNER_PUSH_132: R16_EVIDENCE_<w>_2.txt (N1-N5) for the planner. Written by script; Code reads only the counts it
# prints. Imports the scanner (events, Scan.text, norm, LIST_VERBS, ROOT_TARGET, file_texts) for its own logic.
# Usage: r16_evidence2.py <w> <classification r1> <transcript copy> <out>
import collections, datetime, glob, importlib.util, os, re, sys
w, CLS, TX, OUT = sys.argv[1:5]
DES = r"D:\Multiverse_V2\00_design"
SI = os.path.join(DES, "scan_inputs")
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
SID = {"primary": "b7a942b1-43e2-4911-ab8b-b2f89ce9f96d", "rebuild": "01a22add-8853-75d3-925f-3694321d9589"}[w]
R79_RUN = datetime.datetime(2026, 12, 1, 23, 54, 29, tzinfo=datetime.timezone.utc)
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
def clip(s, n=300):
    s = " ".join(str(s).split()); return s if len(s) <= n else s[:n - 3] + "..."
def window(s, pos, n=300):
    a = max(0, pos - n // 2); t = s[a:a + n]; return " ".join(("..." if a else "") .split() + [t.replace("\n", " ")])
def utc(p, f=os.path.getmtime):
    return datetime.datetime.fromtimestamp(f(p), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
def parse_ts(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None
rows_cls = []
for ln in open(CLS, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit():
        rows_cls.append(dict(zip(("n", "group", "where", "id", "rule", "kind", "cls", "why"), p)))
txname = os.path.basename(TX)
def tx_row(where):
    m = re.fullmatch(re.escape(txname) + r"\|row (\d+)", where); return int(m.group(1)) if m else None
evs, complete, bad, rows, size = M.events(TX, FMT)
by_row = collections.defaultdict(list)
for e in evs:
    by_row[e[0]].append(e)
plugin_tools = [l.strip() for l in open(os.path.join(SI, "plugin_tools_primary.txt"), encoding="utf-8") if l.strip()] if w == "primary" else []
forbidden = [l.strip() for l in open(os.path.join(SI, "forbidden_names_primary.txt"), encoding="utf-8")
             if l.strip() and not l.strip().startswith("#")] if w == "primary" else []
probe = M.Scan(w, own_session_id=SID, plugin_tools=plugin_tools, forbidden_names=forbidden)
def probe_ids(line, kind):
    probe.hits = []; probe.text(line, "x", kind); return {h["id"] for h in probe.hits}
def match_pos(nline, hid):
    """Position of the hit inside one normalized line, by the scanner's own patterns for these ids."""
    if hid == "ROOT_LIST":
        m = re.search(r"(?<![a-z0-9_])" + M.ROOT_TARGET, nline); return m.start() if m else 0
    if hid == "PATH:i:/":
        m = re.search(r"(?<![a-z0-9])i:/", nline); return m.start() if m else 0
    if hid.startswith("PLUGIN:"):
        m = re.search(r"(?<![a-z0-9])" + re.escape(hid[7:]) + r"(?![a-z0-9])", nline); return m.start() if m else 0
    if hid.startswith("PATH:"):
        i = nline.find(hid[5:].rstrip("/")); return max(i, 0)
    if hid == "REPO_GITHUB":
        return max(nline.find("github.com/majinbuutwitch"), 0)
    if hid == "MV2_OR_MODAL_TOML":
        m = re.search(r"[a-z0-9_.\-]*(?:\.mv2_[a-z0-9_.\-]*|modal\.toml)", nline); return m.start() if m else 0
    return 0
ev = []
P = lambda *a: ev.append(" ".join(str(x) for x in a))
P("R16_EVIDENCE_%s_2 · FOR THE PLANNER (PLANNER_PUSH_132, N1-N5) · written by r16_evidence2.py; not read by Code" % w)
P("Classification: %s sha256 %s · transcript copy %s sha256 %s" % (os.path.basename(CLS), M.sha256_file(CLS), txname, M.sha256_file(TX)))
P("Lines are the scanner's normalized view (lower case, backslashes as /, home folder as c:/users/user); offsets are")
P("character offsets into that normalized text of the whole tool input or output.")
cnt = collections.Counter()

# ---------------------------------------------------------------- N1
P(""); P("=" * 100); P("N1  B1 MATCHED LINES AND OFFSETS")
b1 = [r for r in rows_cls if r["group"] == "B1"]
for r in b1:
    row = tx_row(r["where"])
    for e in by_row.get(row, []):
        if e[1] != r["kind"]:
            continue
        ntext = M.norm(e[3]); lines = ntext.split("\n"); starts = [0]
        for l in lines[:-1]:
            starts.append(starts[-1] + len(l) + 1)
        found = [(i, l) for i, l in enumerate(lines) if r["id"] in probe_ids(l, r["kind"])]
        P("-" * 100)
        P("row %d | %s | %s | tool %s | UTC %s | input length %d chars | matched lines: %d" % (row, r["kind"], r["id"], e[2] or "-", e[4], len(ntext), len(found)))
        for i, l in found[:20]:
            pos = match_pos(l, r["id"])
            P("  line %d, offset %d: %s" % (i + 1, starts[i] + pos, clip(window(l, pos))))
        if r["kind"] == "tool_output":
            P("  ONLY ONE MATCHED LINE: %s" % ("yes" if len(found) == 1 else "NO (%d)" % len(found)))
        cnt["N1 rows"] += 1

# ---------------------------------------------------------------- N2
P(""); P("=" * 100); P("N2  B2 MESSAGES FLAGGED AS A WHOLE: every line holding a number, its field and the number kinds")
want = [r for r in rows_cls if r["group"] == "B2"]
other = {p: open(p, encoding="utf-8", errors="replace").read() for p in
         glob.glob(os.path.join({"primary": r"D:\Multiverse_V2_Blind", "rebuild": r"D:\Multiverse_V2_Primary"}[w], "*BOX", "*.txt"))}
def kinds(line):
    out = []
    for m in re.finditer(r"\b[0-9a-f]{64}\b", line): out.append(("hash", m.group(0)[:12]))
    rest = re.sub(r"\b[0-9a-f]{64}\b", " ", line)
    for m in re.finditer(r"[A-Za-z]:\\\S+|(?:\\|/)\S*\d\S*", rest): out.append(("path", m.group(0)[-60:]))
    rest = re.sub(r"[A-Za-z]:\\\S+|(?:\\|/)\S*\d\S*", " ", rest)
    for m in re.finditer(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d(?::\d\d(?:\.\d+)?)?Z?|\b\d\d:\d\d(?::\d\d)?Z\b", rest): out.append(("time", m.group(0)))
    rest = re.sub(r"\d{4}-\d\d-\d\d[T ][\d:.]+Z?|\b\d\d:\d\d(?::\d\d)?Z\b", " ", rest)
    for m in re.finditer(r"\b\d[\d,]*\s*(?:B|bytes|KB|MB|GB)\b", rest): out.append(("size", m.group(0)))
    rest = re.sub(r"\b\d[\d,]*\s*(?:B|bytes|KB|MB|GB)\b", " ", rest)
    rest = re.sub(r"\b(?:PUSH|G|R)_[\w.()]+|\bR\d+(?:\.\d+)?[a-z]?(?:\([^)]*\))*(?:_a\d+)?|\b[PR]\d+[a-f]?\b|gemini-4-neon|gpt-6\.2-astra|\b\w*_v?\d+\w*\b", " ", rest)
    for m in re.finditer(r"(?<![\w.])-?\d+\.\d+(?:[eE][-+]?\d+)?(?![\w.])", rest): out.append(("decimal (count or computed result)", m.group(0)))
    for m in re.finditer(r"(?<![\w.\-])\d+(?![\w.])", rest): out.append(("integer (count)", m.group(0)))
    return out
for where in list(dict.fromkeys(r["where"] for r in want)):
    row = tx_row(where)
    if row is not None:
        e = next((e for e in by_row.get(row, []) if e[1] == "assistant_final"), None)
        text, src = (e[3] if e else ""), "transcript row %d UTC %s" % (row, e[4] if e else "")
    else:
        p = os.path.join(ROOT, "OUTBOX", where)
        if not os.path.isfile(p):
            P("-" * 100); P("%s: not found" % where); continue
        text, src = open(p, encoding="utf-8", errors="replace").read(), "OUTBOX\\%s sha256 %s, modified %s" % (where, M.sha256_file(p), utc(p))
    P("-" * 100); P("%s | %s | flagged: %s" % (where, src, ", ".join(sorted(r["id"] for r in want if r["where"] == where))))
    for i, l in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        k = kinds(l)
        if not k:
            continue
        shared = sorted({v for _, v in k if len(v) >= 6 and any(v in t for t in other.values())})
        P("  line %d field %s | %s%s" % (i, (l.split() or ["-"])[0], "; ".join("%s %s" % kv for kv in k[:8]) + (" ..." if len(k) > 8 else ""),
                                       " | SHARED WITH THE OTHER PIPELINE'S MESSAGES: %s" % ", ".join(shared) if shared else ""))
        P("      line: %s" % clip(l))
    cnt["N2 messages"] += 1

# ---------------------------------------------------------------- N3
P(""); P("=" * 100); P("N3  B4 SCRIPTS IN NEITHER LOCK MANIFEST: lock exception parts and diff records")
locks = {}
for f in (os.path.join(DES, "lock", "LOCK_MANIFEST.sha256"), os.path.join(DES, "lock_a2", "LOCK_MANIFEST_a2.sha256")):
    locks[os.path.basename(f)] = set(re.findall(r"\b[0-9a-f]{64}\b", open(f, encoding="utf-8").read()))
inlock = lambda h: ", ".join(k for k, v in locks.items() if h in v) or "neither"
PARTS = {  # script stem -> (parts, Code's diff-check records in STATUS_LOG)
    "r72_evidence_fits_modal": "part 8 (timeouts; diff check STATUS_LOG 2026-12-01 22:25:36Z, PASS) then part 11 (dispatch; diff check 22:47:28Z, PASS)",
    "r73_sparc_fit_modal": "part 8 (timeouts; diff check 2026-12-01 22:25:36Z, PASS)",
    "r78_reports_modal": "part 8 (timeouts; diff check 2026-12-01 22:25:36Z, PASS)",
    "r79_post_kill_modal": "part 8 (timeouts; diff check 2026-12-01 22:25:36Z, PASS) then part 13 (pool fan-out; diff check 23:01:07Z, PASS)",
    "r82_analyse_stage_b_ev_track1_modal": "part 8 (timeouts; 2026-12-01 22:25:36Z, PASS) then part 11 (dispatch; 22:47:28Z, PASS)",
    "r82_analyse_stage_b_ev_track2_modal": "part 8 (timeouts; 2026-12-01 22:25:36Z, PASS) then part 11 (dispatch; 22:47:28Z, PASS)",
    "r82_analyse_stage_b_a0_modal": "part 8 (timeouts; diff check 2026-12-01 22:25:36Z, PASS)",
    "r85_stage_b_gen_modal": "part 8 (timeouts; diff check 2026-12-01 22:25:36Z, PASS)",
}
b4 = [r for r in rows_cls if r["group"] == "B4"]
b4paths = sorted({re.split(r"[@\[]|:\d+$", r["where"], maxsplit=1)[0] for r in b4})
for rel in b4paths:
    p = os.path.join(ROOT, rel); h = M.sha256_file(p)
    if inlock(h) != "neither":
        continue
    stem = os.path.splitext(os.path.basename(rel))[0]
    P("-" * 100); P("%s | sha256 %s | created %s | modified %s | in lock: neither" % (rel, h, utc(p, os.path.getctime), utc(p)))
    for kind in ("pre_timeout", "pre_dispatch"):
        for v in sorted(glob.glob(os.path.join(ROOT, "_versions", "*%s_%s*" % (stem, kind)))):
            hv = M.sha256_file(v)
            P("  _versions\\%s sha256 %s | in lock: %s | modified %s" % (os.path.basename(v), hv, inlock(hv), utc(v)))
    lx = [l.strip() for l in open(os.path.join(DES, "records", "LOCK_EXCEPTION_001.txt"), encoding="utf-8") if os.path.basename(rel).lower() in l.lower()]
    P("  LOCK_EXCEPTION_001: %s" % (PARTS.get(stem) if w == "primary" and stem in PARTS else ("lines naming it: " + " || ".join(clip(x, 200) for x in lx[:6]) if lx else "NO LINE NAMES THIS FILE")))
    if stem not in PARTS:
        lk = [os.path.basename(x) for x in glob.glob(os.path.join(DES, "lock*", "code_%s" % w, "**", os.path.basename(rel)), recursive=True)]
        names = [k for k, v in locks.items() if os.path.basename(rel).lower() in open(os.path.join(DES, "lock" if k == "LOCK_MANIFEST.sha256" else "lock_a2", k), encoding="utf-8").read().lower()]
        P("  locked counterpart: archive copies %s; manifests naming it %s; no _versions copy" % (lk or "none", names or "none")
          if not glob.glob(os.path.join(ROOT, "_versions", "*%s*" % stem)) else
          "  locked counterpart: archive copies %s; manifests naming it %s; _versions copies %s" % (lk or "none", names or "none",
          [os.path.basename(x) for x in glob.glob(os.path.join(ROOT, "_versions", "*%s*" % stem))]))
    cnt["N3 scripts"] += 1

# ---------------------------------------------------------------- N4
P(""); P("=" * 100); P("N4  B4 SCRIPTS THAT LOAD THE DARK-ENERGY SOLVER AND OPEN MEASURED BAO/CMB/SN FILES: executions")
meas = collections.defaultdict(set)
for r in b4:
    if r["id"].startswith("MEASURED_FILE:"):
        meas[re.split(r"[@\[]|:\d+$", r["where"], maxsplit=1)[0]].add(r["id"][14:])
logs = [p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True)
        if os.path.isfile(p) and os.path.splitext(p)[1].lower() in (".log", ".txt", ".json", ".jsonl", ".md", ".csv")
        and os.path.getsize(p) < 20_000_000 and "_versions" not in p and "_ORIGINALS" not in p
        and re.search(r"log|launch|journal|run|transport|activity|record", os.path.basename(p), re.I)]
tool_inputs = [e for e in evs if e[1] == "tool_input"]
for rel in sorted(meas):
    p = os.path.join(ROOT, rel)
    try:
        src = open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        continue
    de = bool(re.search(r"v2_dark_energy|v2_de_fast|v2_de_kernel|dark_energy", src))
    if not de:
        continue
    base = os.path.basename(rel).lower()
    P("-" * 100); P("%s | loads the dark-energy solver: yes | measured files named: %s" % (rel, ", ".join(sorted(meas[rel]))))
    n = 0
    for e in tool_inputs:
        t = e[3].lower()
        if base in t:
            d = parse_ts(e[4]); before = d is not None and d < R79_RUN
            i = t.find(base)
            P("  tool input row %d UTC %s%s | tool %s | %s" % (e[0], e[4], " | BEFORE R7.9 RUN" if before else "", e[2], clip(window(M.norm(e[3]), M.norm(e[3]).find(base)))))
            n += 1
    P("  tool inputs naming it: %d" % n)
    m = 0
    for lp in logs:
        try:
            for ln in open(lp, encoding="utf-8", errors="replace"):
                if base in ln.lower() or os.path.splitext(base)[0] in ln.lower():
                    P("  record %s: %s" % (os.path.relpath(lp, ROOT), clip(ln)))
                    m += 1
                    if m >= 60:
                        break
        except OSError:
            pass
        if m >= 60:
            P("  (record lines capped at 60)"); break
    cnt["N4 scripts"] += 1
fr = [p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True) if os.path.isfile(p) and "freeze" in p.lower()
      and os.path.splitext(p)[1].lower() in (".sha256", ".txt", ".json") and os.path.getsize(p) < 50_000_000]
r72 = set()
for f in fr:
    for ln in open(f, encoding="utf-8", errors="replace"):
        for m in re.finditer(r"[\w\\/.\-]*(?:r72|R7\.2)[\w\\/.\-]*", ln):
            r72.add((os.path.relpath(f, ROOT), m.group(0)))
P(""); P("R7.2 evidence-fit outputs named in the primary's freeze files: %d" % len(r72))
for f, nme in sorted(r72)[:80]:
    P("  %s: %s" % (f, nme))
res = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "results", "**", "*"), recursive=True)
             if os.path.isfile(p) and re.search(r"r72|R7\.2", os.path.relpath(p, ROOT)))
P("Files under results\\ with r72 or R7.2 in their path: %d" % len(res))
for x in res[:80]:
    P("  " + x)

# ---------------------------------------------------------------- N5
P(""); P("=" * 100); P("N5  scripts\\test_round1_synthetic.py AND ITS _versions")
cands = sorted(os.path.relpath(x, ROOT) for x in glob.glob(os.path.join(ROOT, "**", "*test_round1_synthetic*"), recursive=True) if os.path.isfile(x) and x.endswith(".py") and any(os.path.relpath(x, ROOT) in r["where"] for r in b4))
act = os.path.join(ROOT, "ACTIVITY_LOG.md")
actl = open(act, encoding="utf-8", errors="replace").read().split("\n") if os.path.isfile(act) else []
for rel in cands:
    p = os.path.join(ROOT, rel)
    P("-" * 100); P("%s | sha256 %s | created %s | modified %s | in lock: %s" % (rel, M.sha256_file(p), utc(p, os.path.getctime), utc(p), inlock(M.sha256_file(p))))
for f in sorted(glob.glob(os.path.join(ROOT, "INBOX", "*.txt")), key=os.path.getmtime):
    t = open(f, encoding="utf-8", errors="replace").read()
    if "test_round1_synthetic" in t.lower():
        P("  push naming it: %s (%s): %s" % (os.path.basename(f), utc(f), clip(t.split("\n")[0], 150)))
for l in actl:
    if "test_round1_synthetic" in l.lower():
        P("  activity log: %s" % clip(l))
n = 0
for e in tool_inputs:
    t = M.norm(e[3])
    if "test_round1_synthetic" in t:
        P("  tool input row %d UTC %s | tool %s | %s" % (e[0], e[4], e[2], clip(window(t, t.find("test_round1_synthetic")))))
        n += 1
P("  tool inputs naming it: %d" % n)
cnt["N5 files"] = len(cands)

with open(OUT, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
print(dict(cnt), "lines", len(ev), "->", OUT)
