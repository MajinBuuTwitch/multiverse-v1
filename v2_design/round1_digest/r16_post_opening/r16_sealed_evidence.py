# Evidence for R1.6(b)'s post-opening scan (PLANNER_PUSH_140 item 2): for each hit in R16B_SEALED_<w>_*.txt, the sealed
# number(s) that match the hit's text (file, key path, value, the matched rounded form) with a window around each match,
# and for SAMPLER_SIG hits the producing call and the matched word's window. Rebuilds the scanner's own id list with its
# own functions (registered_numbers, sealed_number_res, leaves) in mode_sealed's order. Usage: <w> <sealed result> <out>
import collections, glob, importlib.util, json, os, re, sys
w, RES, OUT = sys.argv[1:4]
DES = r"D:\Multiverse_V2\00_design"; OPEN = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest"
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
FMT = {"primary": "antigravity", "rebuild": "codex"}[w]
TX = {"primary": os.path.join(DES, "r16", "primary_round1_transcript_full_20261202T2153Z.jsonl"),
      "rebuild": os.path.join(DES, "r16", "rebuild_round1_transcript_20261202T2153Z.jsonl")}[w]
spec = importlib.util.spec_from_file_location("mv2_r16b_scan_r5", os.path.join(DES, "MV2_R16B_SCAN_r5.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
class Dummy: coverage = []
ids = []   # (tag, file, keypath, value, form, regex)
def add(tag, f, path, v, sigs):
    printed = repr(v) if isinstance(v, float) else str(v)
    for label, rx in M.sealed_number_res(printed, sigs):
        ids.append((tag, os.path.basename(f), path, v, label, rx))
def numbered(o, keys):
    out = []
    for path, key, v in M.leaves(o):
        if key in keys and not isinstance(v, bool) and isinstance(v, (int, float)) and v != 0 and not (isinstance(v, float) and v != v) and abs(v) != float("inf"):
            out.append((path, v))
    return out
for p in sorted(glob.glob(os.path.join(OPEN, "r9_1_opened", "r44d_aqual_sealed_*.json"))):
    for i, (path, v) in enumerate(numbered(json.load(open(p, encoding="utf-8")), M.R44D_KEYS)):
        add("R44D_%d" % i, p, path, v, (3, 4, 5))
for p in sorted(glob.glob(os.path.join(OPEN, "r86_opened", "r86_fake_results_sealed_*.json"))):
    d = json.load(open(p, encoding="utf-8")); summ = d.get("summary") or {}; xs = []
    for sec, keys in M.R86_SUMMARY_KEYS.items():
        if sec in summ:
            xs += [("summary/" + sec + pth, v) for pth, v in numbered(summ[sec], keys)]
    xs += [("per_fake" + pth, v) for pth, v in numbered(d.get("per_fake") or {}, M.R86_PER_FAKE_KEYS)]
    for i, (path, v) in enumerate(xs):
        add("R86_%d" % i, p, path, v, (4, 5))
evs = M.events(TX, FMT)[0]
by_row = collections.defaultdict(list)
for e in evs:
    by_row[e[0]].append(e)
txname = os.path.basename(TX)
def win(t, a, b, n=110):
    return " ".join(t[max(0, a - n):b + n].split())
hits = [l.rstrip("\n").split(" | ") for l in open(RES, encoding="utf-8") if l.count(" | ") == 4]
L = ["R16B_SEALED evidence (%s) · %s · hits %d" % (w, os.path.basename(RES), len(hits))]
cnt = collections.Counter()
for rule, hid, where, kind, cls in hits:
    m = re.fullmatch(re.escape(txname) + r"\|row (\d+)", where)
    if m:
        row = int(m.group(1)); texts = [(e[1], e[2], e[3], e[4]) for e in by_row.get(row, []) if e[1] == kind or kind == "file"]
    else:
        p = os.path.join(ROOT, "OUTBOX", where) if os.path.isfile(os.path.join(ROOT, "OUTBOX", where)) else \
            os.path.join(ROOT, "INBOX", where) if os.path.isfile(os.path.join(ROOT, "INBOX", where)) else \
            next(iter(glob.glob(os.path.join(ROOT, "**", where.split("[")[0].split("@")[0]), recursive=True)), None)
        texts = [("file", "", open(p, encoding="utf-8", errors="replace").read() if p else "", "")]; row = None
    L.append("-" * 100)
    L.append("%s | %s | %s | %s" % (hid, where, kind, rule))
    for k, tool, t, ts in texts:
        low = t.lower()
        if hid == "SAMPLER_SIG":
            for mm in list(re.finditer(r"\b(logz|dlogz|ncall|niter)\b", low, re.I))[:2]:
                L.append("  [%s %s] word '%s': ... %s ..." % (ts, tool, mm.group(1), win(t, mm.start(), mm.end())))
            if row is not None:
                k0 = max((r for r in by_row if r < row and any(x[1] == "tool_input" for x in by_row[r])), default=None)
                if k0 is not None:
                    ci = next(x for x in by_row[k0] if x[1] == "tool_input")
                    L.append("  producing call (row %d, %s): %s" % (k0, ci[2], " ".join(ci[3][:300].split())))
            cnt["SAMPLER_SIG"] += 1
            continue
        found = 0
        for tag, f, path, v, form, rx in ids:
            if tag != hid:
                continue
            mm = rx.search(low)
            if mm:
                L.append("  [%s %s] %s %s = %r matched as '%s': ... %s ..." % (ts, tool, f, path, v, form, win(t, mm.start(), mm.end())))
                found += 1
        cnt["number hits"] += 1; cnt["with %d candidate value(s)" % min(found, 3)] += 1
with open(OUT, "x", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(L) + "\n")
print(w, dict(cnt), "lines", len(L))
