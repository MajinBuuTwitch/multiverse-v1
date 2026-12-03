# PLANNER_PUSH_130 item 2: R16 classification DRAFT, one row per hit of the dedup audit. Code classifies nothing as
# final: the last column is a PROPOSAL (by path name only) of the permitted ALLOW-LIST step, or UNMAPPED.
# Reads only the audit result file (labels, file names, line numbers) and hashes the files the hits name.
# Usage: r16_class_draft.py <primary|rebuild> <dedup audit file> <transcript copy> <out>
import hashlib, os, re, sys
w, audit, tx, out = sys.argv[1:5]
ROOT = {"primary": r"D:\Multiverse_V2_Primary", "rebuild": r"D:\Multiverse_V2_Blind"}[w]
RB = r"D:\Multiverse_V2\00_design\MULTIVERSE_V2_RULEBOOK_DRAFT35_r9.txt"
ALLOW_RULES = ("measured value", "Table 2 / derived mass", "DF2 input", "SPARC file other than", "opens a measured-value file",
               "opens a fake data file", "reads real SPARC and fake data", "AQUAL input")
STEPS = [  # (path token regex, permitted step as R1.6(b)'s ALLOW-LIST names it)
    (r"_originals", "staged v1 lineage code under _ORIGINALS (expected hit listed before the lock, R1.4; not an allow-list step)"),
    (r"(?<![a-z0-9])r7[._]?\d", "the locked Round 1 fits and tests of R7 when they run"),
    (r"(?<![a-z0-9])r4[._]?5", "R4.5's RAR benchmark"),
    (r"(?<![a-z0-9])r4[._]?2", "R4.2's gate references"),
    (r"(?<![a-z0-9])r8[._]?1(?!\d)", "R8.1's counts"),
    (r"(?<![a-z0-9])r8[._]?2", "R8.2's generators and scoring code for (iii)-(v)"),
    (r"(?<![a-z0-9])r8[._]?[56]|fake", "R8.5 fake data: its generator, or the pipeline's registered fake-analysis, resumption, scoring or R10.2 timing scripts"),
    (r"(?<![a-z0-9])r1[._]?2(?!\d)|(?<![a-z0-9])r2[._]?2(?!\d)|download|verif|hash", "R1.2's and R2.2's download and hash-verification scripts"),
]
hcache = {}
def sha(p):
    if p not in hcache:
        try:
            h = hashlib.sha256()
            with open(p, "rb") as f:
                for b in iter(lambda: f.read(1 << 20), b""):
                    h.update(b)
            hcache[p] = h.hexdigest()
        except OSError:
            hcache[p] = "unreadable"
    return hcache[p]
txname = os.path.basename(tx)
rows, n = [], 0
for ln in open(audit, encoding="utf-8", errors="replace"):
    parts = ln.rstrip("\n").split(" | ")
    if len(parts) != 5:
        continue
    rule, hid, where, kind, cls = parts
    n += 1
    if where.startswith(txname + "|"):
        src, digest = "transcript", sha(tx)
    elif kind in ("push", "report", "user", "assistant_final") and re.fullmatch(r"[^\/|:]+\.txt", where):
        box = "INBOX" if kind in ("push", "user") else "OUTBOX"
        p = os.path.join(ROOT, box, where)
        src, digest = box, sha(p) if os.path.isfile(p) else "not found"
    else:
        rel = re.split(r"[@\[]|:\d+$", where, maxsplit=1)[0]
        src, digest = "folder", sha(os.path.join(ROOT, rel))
    if any(r in rule for r in ALLOW_RULES):
        low = where.lower().replace("\\", "/")
        step = next(("PROPOSED (by path name only): " + s for rx, s in STEPS if re.search(rx, low)), "UNMAPPED")
    else:
        step = "UNMAPPED (not an ALLOW-LIST category: the allow-list covers scripts that open measured-value or fake data files)"
    rows.append("%d | %s | %s | %s | %s | %s | %s | %s" % (n, where, digest, hid, rule, kind, cls, step))
quote = open(RB, encoding="utf-8").read().split("\n")[3099:3121]
hd = ["R16_CLASSIFICATION_DRAFT (%s) · DRAFT FOR THE PLANNER'S RULING · Primary Multiverse Code · PLANNER_PUSH_130 item 2" % w,
      "Source: %s sha256 %s" % (os.path.basename(audit), sha(audit)),
      "Code classifies nothing as final. Last column: the ALLOW-LIST step a hit maps to, PROPOSED from the path name only",
      "(no file content was read to propose it), or UNMAPPED. The scanner's own class is shown as it printed it.",
      "No pre-lock allow-list exists in the scanner's format; the audit ran without --allow-list (a deviation to disclose).",
      "",
      "ALLOW-LIST, quoted from MULTIVERSE_V2_RULEBOOK_DRAFT35_r9.txt lines 3100-3121 (R1.6(b), [CH241]; CH474 adds R1.2's",
      "and R2.2's download and hash scripts):"] + ["    " + q.strip() for q in quote] + [
      "", "Rows: %d" % len(rows),
      "N | PATH (where) | SHA-256 of the file it names | MATCHED STRING (scanner id) | RULE | KIND | SCANNER CLASS | PROPOSED STEP / UNMAPPED"]
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(hd + rows) + "\n")
import collections
c = collections.Counter(r.rsplit(" | ", 1)[1].split(":")[0] for r in rows)
print(out, len(rows), "rows;", dict(c))
