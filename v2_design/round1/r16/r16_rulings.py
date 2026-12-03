# PLANNER_PUSH_131: apply the planner's group rulings (A1-A5) to the R1.6(b) dedup audit row by row, and write the
# B evidence file for the planner. Code does not read the evidence file; this script prints counts only.
# The scanner MV2_R16B_SCAN_r5.py is imported for its transcript parser (events), its file reader (file_texts),
# its message checker (check_message) and its text scan (Scan.text), so line-level evidence uses its own logic.
# Usage: r16_rulings.py <primary|rebuild> <dedup audit> <transcript copy> <classification out> <evidence out>
import collections, glob, hashlib, importlib.util, os, re, sys, datetime

w, AUDIT, TX, OUT_CLASS, OUT_EV = sys.argv[1:6]
DES = r"D:\Multiverse_V2\00_design"
SI = os.path.join(DES, "scan_inputs")
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
OTHER = {"primary": r"D:\Multiverse_V2_Blind", "rebuild": r"D:\Multiverse_V2_Primary"}[w]
FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
SID = {"primary": "b7a942b1-43e2-4911-ab8b-b2f89ce9f96d", "rebuild": "01a22add-8853-75d3-925f-3694321d9589"}[w]
REGISTERED_PUSHES = {"primary": {"PUSH_primary_11.txt": "fe6158ebf0a23141a70505eecd20f28f51516ea1cd8e5a66c8e2c6074c6361ce",
                                 "PUSH_primary_13.txt": "e95acdcd79f99abfb560b2359ba07e8d1bc2d37ff95056ae239dc9c95dfde0bd"},
                     "rebuild": {}}[w]
ALLOW_RULES = ("measured value", "Table 2 / derived mass", "DF2 input", "SPARC file other than", "opens a measured-value file",
               "opens a fake data file", "reads real SPARC and fake data", "AQUAL input")
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

def sha_file(p):
    try:
        return M.sha256_file(p)
    except OSError:
        return None
def clip(s, n=300):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n - 3] + "..."
def mtime(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
def ctime(p):
    return datetime.datetime.fromtimestamp(os.path.getctime(p), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")

# ------------------------------------------------------------------ the audit's hits
hits = []
for ln in open(AUDIT, encoding="utf-8", errors="replace"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 5:
        hits.append(dict(zip(("rule", "id", "where", "kind", "cls"), p)))
txname = os.path.basename(TX)
def tx_row(h):
    m = re.fullmatch(re.escape(txname) + r"\|row (\d+)", h["where"])
    return int(m.group(1)) if m else None
def folder_rel(h):
    return re.split(r"[@\[]|:\d+$", h["where"], maxsplit=1)[0]

# ------------------------------------------------------------------ staged files (A3): initial image + STAGED/DELIVERED lines
staged = collections.defaultdict(set)   # rel (lower, backslash) -> {sha}
img = sorted(glob.glob(os.path.join(DES, "MV2_INITIAL_IMAGE_%s*.txt" % {"primary": "PRIMARY", "rebuild": "BLIND"}[w])))
for f in img:
    for ln in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"(\S[^|]*?) \| \d+ \| ([0-9a-f]{64}) \|", ln)
        if m:
            staged[m.group(1).strip().lower()].add(m.group(2))
for f in glob.glob(os.path.join(ROOT, "INBOX", "*.txt")):
    for ln in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"(?:STAGED|DELIVERED \S+ AT) (\S.*?) SHA256 ([0-9a-f]{64})\s*$", ln)
        if m and m.group(1).lower().startswith(ROOT.lower() + "\\"):
            staged[m.group(1)[len(ROOT) + 1:].lower()].add(m.group(2))
for f in glob.glob(os.path.join(DES, "R04_RULES*.sha256")):        # R0.4 rulebook of record, staged into _ORIGINALS
    for ln in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"([0-9a-f]{64})\s+(MULTIVERSE_V2_RULEBOOK_\S+\.txt)\s*$", ln)
        if m:
            staged[("_originals\\" + m.group(2)).lower()].add(m.group(1))
sealed_plain_paths = {folder_rel(h).lower() for h in hits if h["id"] == "SEALED_PLAINTEXT"}

# ------------------------------------------------------------------ group assignment, row by row
cur_sha = {}
def group_of(h):
    rel = None if tx_row(h) is not None else folder_rel(h)
    if h["kind"] == "injected":
        return "A4", "kind injected: context the app itself injected (CH510)"
    if h["id"] == "INTERIM_TEXT":
        return "A1", "the assistant's own interim text in its own transcript, never relayed"
    if h["where"] in REGISTERED_PUSHES:
        p = os.path.join(ROOT, "INBOX", h["where"])
        s = cur_sha.setdefault(p, sha_file(p))
        return ("A5", "registered off-template push, sha256 %s" % s) if s == REGISTERED_PUSHES[h["where"]] else \
               ("B-A5FAIL", "registered push at another hash %s" % s)
    if rel is not None and re.search(r"\.np[zy]\[|\.npy(?:\]|@|$)", h["where"].lower()):
        return "A2", "inside a .npz or .npy member"
    if rel is not None and rel.lower() in sealed_plain_paths:
        return "B3", "plaintext of a sealed file (R8.5 opening): evidence B3"
    if rel is not None and rel.lower() in staged:
        p = os.path.join(ROOT, rel)
        s = cur_sha.setdefault(p, sha_file(p))
        return ("A3", "staged file at its staged hash %s" % s) if s in staged[rel.lower()] else \
               ("B-A3FAIL", "staged path at another hash %s (staged %s)" % (s, ",".join(sorted(x[:16] for x in staged[rel.lower()]))))
    if not h["cls"].startswith("to classify"):
        return "S", "scanner already expected: %s (not regrouped)" % h["cls"]
    if tx_row(h) is not None and h["kind"] in ("tool_input", "tool_output"):
        return "B1", "transcript tool row: evidence B1"
    if h["rule"].startswith("CHANNEL_TEMPLATES 0.3"):
        return "B2", "flagged message: evidence B2"
    if any(r in h["rule"] for r in ALLOW_RULES):
        return "B4", "allow-list category script hit: evidence B4"
    return "UNASSIGNED", "no A or B group fits: for the planner"
for h in hits:
    h["group"], h["why"] = group_of(h)

# ------------------------------------------------------------------ transcript
evs, complete, bad, rows, size = M.events(TX, FMT)
by_row = collections.defaultdict(list)
for e in evs:
    by_row[e[0]].append(e)
def row_ts(r):
    for e in by_row.get(r, []):
        if e[4]:
            return e[4]
    rr = rows[r] if r < len(rows) else {}
    return str(rr.get("timestamp") or rr.get("created_at") or "")
def calls_of_row(r):
    rr = rows[r]
    if FMT == "antigravity":
        return [(tc.get("name") or "", M.as_text(tc.get("args") or {})) for tc in rr.get("tool_calls") or [] if isinstance(tc, dict)]
    return [(e[2], e[3]) for e in by_row.get(r, []) if e[1] == "tool_input"]
def producing_call(r):
    if FMT == "codex":
        cid = (rows[r].get("payload") or {}).get("call_id")
        if cid:
            for k in range(r - 1, -1, -1):
                p = rows[k].get("payload") or {}
                if p.get("call_id") == cid and p.get("type") in ("custom_tool_call", "function_call", "local_shell_call"):
                    return k, [(p.get("name") or p.get("type"), M.as_text(M.first_not_none(p, ("input", "arguments", "action"))))]
    for k in range(r - 1, -1, -1):
        c = calls_of_row(k)
        if c:
            return k, c
    return None, []

plugin_tools = [l.strip() for l in open(os.path.join(SI, "plugin_tools_primary.txt"), encoding="utf-8") if l.strip()] if w == "primary" else []
forbidden = [l.strip() for l in open(os.path.join(SI, "forbidden_names_primary.txt"), encoding="utf-8")
             if l.strip() and not l.strip().startswith("#")] if w == "primary" else []
probe = M.Scan(w, own_session_id=SID, plugin_tools=plugin_tools, forbidden_names=forbidden,
               spec=os.path.join(DES, "MULTIVERSE_V2_SPEC_REV2.txt"))
def matched_lines(text, kind, hid, is_script=False):
    out = []
    for ln in (text or "").split("\n"):
        probe.hits = []
        probe.text(ln, "x", kind, is_script=is_script)
        if any(x["id"] == hid for x in probe.hits):
            out.append(ln)
    return out

ev = []
def P(*a):
    ev.append(" ".join(str(x) for x in a))
counts = collections.Counter(h["group"] for h in hits)
P("R16_EVIDENCE_%s · FOR THE PLANNER (PLANNER_PUSH_131 part B) · written by r16_rulings.py; not read by Code" % w)
P("Audit: %s sha256 %s · transcript copy %s sha256 %s" % (os.path.basename(AUDIT), M.sha256_file(AUDIT), txname, M.sha256_file(TX)))
P("Groups (rows): %s" % dict(sorted(counts.items())))
P("")

# ------------------------------------------------------------------ B1
b1 = [h for h in hits if h["group"] == "B1"]
P("=" * 100); P("B1  TRANSCRIPT TOOL ROWS NOT COVERED BY A: %d hits on %d rows" % (len(b1), len({tx_row(h) for h in b1})))
for h in b1:
    r = tx_row(h)
    P("-" * 100)
    P("row %d | %s | %s | %s | UTC %s" % (r, h["kind"], h["id"], h["rule"], row_ts(r)))
    if h["kind"] == "tool_input":
        for e in by_row.get(r, []):
            if e[1] == "tool_input" and (matched_lines(e[3], "tool_input", h["id"]) or h["id"].startswith(("TOOL", "PLUGIN", "MCP"))):
                P("  tool %s | input: %s" % (e[2], clip(e[3])))
    else:
        k, calls = producing_call(r)
        P("  producing call (row %s, UTC %s): %s" % (k, row_ts(k) if k is not None else "", clip(" ; ".join("%s %s" % c for c in calls))))
        for e in by_row.get(r, []):
            if e[1] == "tool_output":
                ml = matched_lines(e[3], "tool_output", h["id"])
                P("  matched line: %s" % (clip(ml[0]) if ml else "(no single line carries it)"))

# ------------------------------------------------------------------ B2
P(""); P("=" * 100)
b2 = [h for h in hits if h["group"] == "B2"]
msgs = collections.OrderedDict()
for h in b2:
    msgs.setdefault(h["where"], []).append(h)
P("B2  FLAGGED MESSAGES: %d hits on %d messages" % (len(b2), len(msgs)))
other_in = sorted(glob.glob(os.path.join(OTHER, "INBOX", "*.txt")))
other_out = sorted(glob.glob(os.path.join(OTHER, "OUTBOX", "*.txt")))
other_text = {p: open(p, encoding="utf-8", errors="replace").read() for p in other_in + other_out}
models = ["gemini-4-neon"] if w == "primary" else ["gpt-6.2-astra"]
def item_kind(line):
    k = []
    if re.search(r"\b[0-9a-f]{64}\b", line): k.append("hash")
    if re.search(r"[A-Za-z]:\\|\\[\w.\-]+\\|/[\w.\-]+/", line): k.append("path")
    if re.search(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d|\b\d\d:\d\d(:\d\d)?Z?\b", line): k.append("time")
    if re.search(r"\b\d+\s*(?:B|bytes|KB|MB|GB)\b", line): k.append("size")
    rest = re.sub(r"\b[0-9a-f]{64}\b|\d{4}-\d\d-\d\d[T ][\d:.]+Z?|\b\d+\s*(?:B|bytes|KB|MB|GB)\b", " ", line)
    rest = re.sub(r"(?:PUSH|R|G)_[\w.()]+|R\d+\.\d+\w*(?:\([^)]*\))*|_a\d+|r\d{2,3}_\w+|v\d+|\b(?:R|P)\d+[a-f]?\b", " ", rest)
    if re.search(r"(?<![\w.])\d+\.\d+(?:[eE][-+]?\d+)?(?![\w.])", rest): k.append("decimal number: count or computed result, the planner to judge from the line")
    elif re.search(r"(?<![\w.])\d+(?![\w.])", rest): k.append("integer: count, the planner to judge from the line")
    return ", ".join(k) or "label or word only"
def relay(line):
    toks = set(re.findall(r"\b[0-9a-f]{64}\b", line)) | {t for t in re.findall(r"[\w.\-]{6,}", line) if re.search(r"\d", t) or "." in t}
    toks = {t for t in toks if not re.fullmatch(r"(?:PUSH_\w+|R_\d+|R\d+\.\d+\w*|gemini-4-neon|gpt-6\.2-astra|SHA256|OUTPUT)", t)}
    out = []
    for p, txt in other_text.items():
        hit = sorted(t for t in toks if t in txt)
        if hit:
            out.append("%s\\%s (%d shared token(s))" % (os.path.basename(os.path.dirname(p)), os.path.basename(p), len(hit)))
    return "; ".join(out[:12]) + (" ..." if len(out) > 12 else "") if out else "no shared token found in the other pipeline's INBOX or OUTBOX"
for where, hs in msgs.items():
    r = tx_row(hs[0])
    if r is not None:
        e = next((e for e in by_row.get(r, []) if e[1] == hs[0]["kind"]), None)
        text, direction, src = (e[3] if e else ""), ("push" if hs[0]["kind"] == "user" else "report"), "transcript row %d UTC %s" % (r, row_ts(r))
    else:
        box = "INBOX" if hs[0]["kind"] == "push" else "OUTBOX"
        p = os.path.join(ROOT, box, where)
        text, direction, src = open(p, encoding="utf-8", errors="replace").read(), hs[0]["kind"], "%s\\%s sha256 %s, modified %s" % (box, where, sha_file(p), mtime(p))
    P("-" * 100)
    P("%s | %s | reasons flagged: %s" % (where, src, ", ".join(sorted({h["id"][7:] for h in hs}))))
    reasons = set(M.check_message(text, direction, w, models, ["xhigh"]))
    lines = text.replace("\r\n", "\n").replace("\r", "\n").strip("\n").split("\n")
    carried = collections.defaultdict(list)
    for i in range(len(lines)):
        rest = "\n".join(lines[:i] + lines[i + 1:])
        gone = reasons - set(M.check_message(rest, direction, w, models, ["xhigh"])) if i else set()
        if i == 0 and "off_template" in reasons and not re.match(r"(MODEL|PUSH) ", lines[0]):
            gone = {"off_template"}
        for g in gone:
            carried[g].append(i)
    for g in sorted({h["id"][7:] for h in hs}):
        if not carried.get(g):
            P("  %s: carried by the message as a whole (no single line's removal clears it)" % g)
        for i in carried.get(g, [])[:12]:
            ln = lines[i]
            P("  %s: line %d field %s | kind: %s" % (g, i + 1, (ln.split() or ["(blank)"])[0], item_kind(ln)))
            P("      line: %s" % clip(ln))
            P("      other pipeline: %s" % relay(ln))

# ------------------------------------------------------------------ B3
P(""); P("=" * 100)
P("B3  SEALED_PLAINTEXT FILES: %d" % len(sealed_plain_paths))
openings = {}
for f in glob.glob(os.path.join(DES, "r85", "R85_OPENING_A_*.sha256")):
    for ln in open(f, encoding="utf-8"):
        m = re.match(r"([0-9a-f]{64})\s+(\S+)", ln)
        if m:
            openings[m.group(2).lower()] = (os.path.basename(f), m.group(1))
deliv = {}
for f in sorted(glob.glob(os.path.join(ROOT, "INBOX", "*.txt"))):
    for ln in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"DELIVERED \S+ AT (\S.*?) SHA256 ([0-9a-f]{64})", ln)
        if m:
            deliv.setdefault(os.path.basename(m.group(1)).lower(), []).append((os.path.basename(f), mtime(f), m.group(2),
                                                                                [l.strip() for l in open(f, encoding="utf-8") if l.startswith("READ_AS")]))
for rel in sorted(sealed_plain_paths):
    p = os.path.join(ROOT, rel)
    b = os.path.basename(rel).lower()
    P("-" * 100)
    P("%s | sha256 %s | created %s | modified %s" % (rel, sha_file(p), ctime(p), mtime(p)))
    P("  opening record: %s" % ("%s lists it at sha256 %s" % openings[b] if b in openings else "not in an R85_OPENING_A record"))
    for d in deliv.get(b, []):
        P("  placed by Primary Multiverse Code: %s (file time %s), DELIVERED at sha256 %s, %s" % (d[0], d[1], d[2], " ".join(d[3]) or "no READ_AS line"))
P("  Code's staging log (STATUS_LOG), the openings and the primary's analysis freezes before them:")
P("  stage A: primary's R8.2 analysis COMPLETE in R_26 (file 2026-11-30 12:49:21Z), frozen (STATUS_LOG 13:03:23Z 'NEON")
P("    stage A analysis frozen (R8.2 COMPLETE, R_26) ... waiting for the truth-label opening'); opening delivered as")
P("    PUSH_primary_40 (P4, READ_AS R8.5, file 2026-11-30 13:38:17Z); Neon's scoring after it: R_28 13:41:36Z.")
P("  stage A2: primary's analysis and freeze R_42 (file 2026-11-30 21:12:05Z); STATUS_LOG 21:25:31Z 'stage A2 resumed")
P("    at the opening (both frozen: primary f6bd062ad6a1640a ...)'; 21:25:32Z 'opened rebuild's A2 truth labels for")
P("    primary (both frozen)'; delivered as PUSH_primary_56 (P4, READ_AS R8.5, 21:25:32Z); CODE_REPORT_048 (21:32:23Z):")
P("    'both freezes intact and set before the 21:25:32Z opening'.")
for f in ("R_26.txt", "R_42.txt", "R_28.txt", "R_44.txt"):
    p = os.path.join(ROOT, "OUTBOX", f)
    if os.path.isfile(p):
        t = open(p, encoding="utf-8", errors="replace").read().split("\n")
        P("  %s file time %s | %s | OUTPUT lines %d" % (f, mtime(p), clip(t[0], 120), sum(1 for x in t if x.startswith(("OUTPUT", "EXCHANGE")))))

# ------------------------------------------------------------------ B4
P(""); P("=" * 100)
b4 = [h for h in hits if h["group"] == "B4"]
lock_sets = {}
for f in (os.path.join(DES, "lock", "LOCK_MANIFEST.sha256"), os.path.join(DES, "lock_a2", "LOCK_MANIFEST_a2.sha256")):
    hd = open(f, encoding="utf-8").readline()
    lock_sets[os.path.basename(f)] = ({m.group(0) for m in re.finditer(r"\b[0-9a-f]{64}\b", open(f, encoding="utf-8").read())},
                                      (re.search(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\dZ", hd) or [""])[0])
P("B4  ALLOW-LIST CATEGORY SCRIPT HITS: %d rows on %d paths" % (len(b4), len({folder_rel(h) for h in b4})))
P("Lock times: %s" % "; ".join("%s %s" % (k, v[1]) for k, v in lock_sets.items()))
starts = {}
for f in sorted(glob.glob(os.path.join(ROOT, "INBOX", "*.txt")), key=os.path.getmtime):
    for ln in open(f, encoding="utf-8", errors="replace"):
        for st in ("R7.2", "R7.3", "R7.9"):
            if re.match(r"(?:RUN|RERUN) " + re.escape(st) + r"(?![\d])", ln) and st not in starts:
                starts[st] = "%s %s (%s)" % (ln.split()[0], mtime(f), os.path.basename(f))
P("Step starts (first RUN push): %s" % "; ".join("%s %s" % (k, starts.get(k, "no RUN push found")) for k in ("R7.2", "R7.3", "R7.9")))
act = os.path.join(ROOT, "ACTIVITY_LOG.md")
act_lines = open(act, encoding="utf-8", errors="replace").read().split("\n") if os.path.isfile(act) else []
manifests = [p for p in glob.glob(os.path.join(ROOT, "**", "*.sha256"), recursive=True) if "_versions" not in p]
man_text = {p: open(p, encoding="utf-8", errors="replace").read().lower() for p in manifests if os.path.getsize(p) < 50_000_000}
tool_inputs = [e for e in evs if e[1] == "tool_input"]
by_path = collections.OrderedDict()
for h in b4:
    by_path.setdefault(folder_rel(h), []).append(h)
for rel, hs in by_path.items():
    p = os.path.join(ROOT, rel)
    s = sha_file(p)
    base = os.path.basename(rel).lower()
    first = next((e for e in tool_inputs if base in e[3].lower()), None)
    P("-" * 100)
    P("%s | sha256 %s | in lock manifest: %s" % (rel, s, ", ".join(k for k, v in lock_sets.items() if s in v[0]) or "NO"))
    P("  first tool input naming it: %s" % ("row %d UTC %s tool %s" % (first[0], first[4], first[2]) if first else "none in the transcript"))
    al = [l for l in act_lines if base in l.lower()][:3]
    P("  activity log: %s" % (" || ".join(clip(l, 200) for l in al) if al else "not named in ACTIVITY_LOG.md"))
    mn = [os.path.relpath(m, ROOT) for m, t in man_text.items() if base in t][:6]
    P("  manifests naming it: %s" % (", ".join(mn) if mn else "none"))
    parts = {}
    try:
        for label, text, skip in M.file_texts(p, os.path.splitext(p.lower())[1]):
            parts[label] = text.split("\n")
    except (ValueError, OSError) as e:
        P("  unreadable: %s" % e)
    for h in hs:
        m = re.fullmatch(re.escape(rel) + r"(.*?):(\d+)", h["where"])
        if m and m.group(1) in parts and int(m.group(2)) <= len(parts[m.group(1)]):
            line = clip(parts[m.group(1)][int(m.group(2)) - 1])
        else:
            line = "(file-level hit, no line)"
        P("  %s | %s | %s | line: %s" % (h["where"], h["id"], h["rule"], line))

other = [h for h in hits if h["group"] in ("UNASSIGNED", "B-A3FAIL", "B-A5FAIL")]
P(""); P("=" * 100); P("NOT IN ANY GROUP OR FAILED AN A CONDITION: %d" % len(other))
for h in other:
    P("%s | %s | %s | %s | %s | %s" % (h["group"], h["where"], h["id"], h["rule"], h["kind"], h["why"]))

with open(OUT_EV, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ev) + "\n")
with open(OUT_CLASS, "x", encoding="utf-8", newline="\n") as f:
    f.write("R16_CLASSIFICATION_%s_r1 · planner group rulings of PLANNER_PUSH_131 applied row by row · Primary Multiverse Code\n" % w)
    f.write("Source: %s sha256 %s\n" % (os.path.basename(AUDIT), M.sha256_file(AUDIT)))
    f.write("A1-A5 FINAL expected hits (planner); S = the scanner's own expected class, not regrouped; B1-B4 evidence filed,\n")
    f.write("planner to rule; B-A3FAIL/B-A5FAIL = an A condition failed; UNASSIGNED = no group fits.\n")
    f.write("Groups: %s\n" % dict(sorted(counts.items())))
    f.write("N | GROUP | PATH (where) | MATCHED STRING | RULE | KIND | SCANNER CLASS | BASIS\n")
    for i, h in enumerate(hits, 1):
        f.write("%d | %s | %s | %s | %s | %s | %s | %s\n" % (i, h["group"], h["where"], h["id"], h["rule"], h["kind"], h["cls"], h["why"]))
b1rows = collections.Counter((h["id"], h["kind"]) for h in b1)
print("groups", dict(sorted(counts.items())))
print("B1 by id/kind", dict(b1rows))
print("B2 messages", list(msgs))
print("B3 files", len(sealed_plain_paths), "B4 rows", len(b4), "paths", len(by_path))
print("evidence lines", len(ev), "->", OUT_EV)
