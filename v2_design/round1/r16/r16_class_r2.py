# PLANNER_PUSH_132: R16_CLASSIFICATION_primary_r2.txt = r1 rows + the planner's final rulings (F1-F5); the rest PENDING.
import collections, re, sys
src, out = sys.argv[1], sys.argv[2]
F5 = {"row 282", "row 915", "row 1149", "row 1150", "row 8014", "R_16.txt", "R_34.txt", "R_48.txt", "R_81.txt"}
rows, head = [], []
for ln in open(src, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 8 and p[0].isdigit():
        rows.append(p)
    else:
        head.append(ln.rstrip("\n"))
def final(p):
    g, where = p[1], p[2]
    if g in ("A1", "A2", "A3", "A4", "A5"):
        return "EXPECTED (%s, PLANNER_PUSH_131%s)" % (g, "; F2, PLANNER_PUSH_132" if g == "A3" and re.search(r"cosmology\.py|local_h0_t6\.py", where) else "")
    if g == "S":
        return "EXPECTED (F1, PLANNER_PUSH_132)"
    if g == "UNASSIGNED":
        return "EXPECTED (F3, PLANNER_PUSH_132: compiled bytecode, class of A2)"
    if g == "B3":
        return "EXPECTED (F4, PLANNER_PUSH_132: R8.5 opening, registered under R1.6(c))"
    if g == "B2":
        key = where.split("|")[-1] if "|row" in where else where
        return "EXPECTED (F5, PLANNER_PUSH_132)" if key in F5 else "PENDING (N2, R16_EVIDENCE_primary_2.txt)"
    if g == "B1":
        return "PENDING (N1, R16_EVIDENCE_primary_2.txt)"
    if g == "B4":
        return "PENDING (N3-N5, R16_EVIDENCE_primary_2.txt)"
    return "PENDING (%s)" % g
c = collections.Counter()
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("R16_CLASSIFICATION_primary_r2 · r1 plus the planner's final rulings (PLANNER_PUSH_131 A1-A5; PLANNER_PUSH_132 F1-F5)\n")
    f.write("Source: R16_CLASSIFICATION_primary_r1.txt; every r1 column kept, one FINAL column added.\n")
    rest = []
    for p in rows:
        fi = final(p); c[fi.split(" (")[0] + " " + fi.split("(")[1].split(",")[0].split(":")[0].rstrip(")")] += 1
        rest.append(" | ".join(p + [fi]))
    f.write("Counts: %s\n" % dict(sorted(c.items())))
    f.write("N | GROUP | PATH (where) | MATCHED STRING | RULE | KIND | SCANNER CLASS | BASIS | FINAL\n")
    f.write("\n".join(rest) + "\n")
print(dict(sorted(c.items())), sum(c.values()))
