# R16_CLASSIFICATION_rebuild_r2.txt: r1 rows + FINAL column from PLANNER_PUSH_131 (A1-A5), 132 (F1, F3), 134 (H1-H7)
# and 136 (B4 a-d). Conditional rulings stay marked with their open condition. Uses the B4 category of each path from
# R16_EVIDENCE_rebuild_2_partB4.txt (section headings and path names only) and the U1/U2/U3 split of r16_evidence_u.py.
import collections, os, re, sys
src, b4part, txname, u3_open, out = sys.argv[1:6]
u3_open = int(u3_open)
relof = lambda w: re.split(r"[@\[]|:\d+$", w, maxsplit=1)[0]
cat, sec = {}, None
for ln in open(b4part, encoding="utf-8"):
    m = re.match(r"\(([abcd])\) ", ln)
    if m:
        sec = m.group(1); continue
    if ln.startswith("(e)"):
        sec = None
    if sec and " | sha256 " in ln:
        cat[ln.split(" | ")[0]] = sec
BIN = {".pyd", ".dll", ".pkl", ".ttf", ".lib", ".zip", ".npy", ".npz", ".so", ".exe", ".pyc", ".otf", ".a"}
def final(p):
    g, where, kind = p[1], p[2], p[5]
    if g in ("A1", "A2", "A3", "A4", "A5"):
        return "EXPECTED (%s, PLANNER_PUSH_131)" % g
    if g == "S":
        return "EXPECTED (F1, PLANNER_PUSH_132/134)"
    if g == "B2":
        return "EXPECTED (H3, PLANNER_PUSH_134; sampler-progress reads in R_101/R_102 disclosed)"
    if g == "B3":
        return "EXPECTED (H4, PLANNER_PUSH_134: R8.5 openings after the freezes)"
    if g == "B1":
        return "EXPECTED (H5, PLANNER_PUSH_134) - CONDITION OPEN: quick check 1 windows for the planner"
    if g == "B4":
        c = cat.get(relof(where))
        return {"a": "EXPECTED (PLANNER_PUSH_136 1a: pip-installed file, as its RECORD)",
                "b": "EXPECTED (PLANNER_PUSH_136 1b: locked or diff-checked code)",
                "c": "EXPECTED (PLANNER_PUSH_136 1c: archived draft)",
                "d": "PENDING (PLANNER_PUSH_136 1d: the planner rules by name; R16_LOCK_COVERAGE_rebuild.txt)"}.get(c, "PENDING (B4 path not categorised)")
    if g == "UNASSIGNED":
        if where.startswith(txname + "|"):
            return ("EXPECTED (H7, PLANNER_PUSH_134)" if not u3_open else
                    "EXPECTED (H7, PLANNER_PUSH_134) - CONDITION OPEN: quick check 2 lists %d U3 lines found nowhere else" % u3_open)
        ext = os.path.splitext(relof(where).lower())[1]
        if ext in BIN:
            return "EXPECTED (H6 U1, PLANNER_PUSH_134: binary, A2 class)"
        return "EXPECTED (H6 U2, PLANNER_PUSH_134: pip-installed, as its RECORD)"
    return "PENDING (%s)" % g
rows = []
for ln in open(src, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit():
        rows.append(p + [final(p)])
c = collections.Counter(("OPEN " if "CONDITION OPEN" in r[8] else "") + r[8].split(" (")[0] + " " + r[8].split("(")[1].split(",")[0].split(":")[0].rstrip(")").split(" ")[0] for r in rows)
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("R16_CLASSIFICATION_rebuild_r2 · r1 plus the planner's rulings (PLANNER_PUSH_131 A1-A5; 132 F1; 134 H1-H7; 136 B4 a-d)\n")
    f.write("H1 (12 root .enc files, INCOMPLETE a) and H2 (config.toml, INCOMPLETE b): EXPECTED, disclosed; they are status lines, not rows.\n")
    f.write("Counts: %s\n" % dict(sorted(c.items())))
    f.write("N | GROUP | PATH (where) | MATCHED STRING | RULE | KIND | SCANNER CLASS | BASIS | FINAL\n")
    f.write("\n".join(" | ".join(r) for r in rows) + "\n")
print(len(rows), dict(sorted(c.items())))
