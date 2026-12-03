# PLANNER_PUSH_133: R16_CLASSIFICATION_primary_r3.txt, the final classification: r2 with every PENDING row ruled (G1-G3).
import collections, sys
src, out = sys.argv[1], sys.argv[2]
MAP = {"PENDING (N1": "EXPECTED (G1, PLANNER_PUSH_133: false positive or inert quotation)",
       "PENDING (N2": "EXPECTED (G2, PLANNER_PUSH_133: hashes and paths of the pipeline's own files)",
       "PENDING (N3-N5": "EXPECTED (G3, PLANNER_PUSH_133: script maps to a permitted step or is an archived copy)"}
rows = []
for ln in open(src, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 9 and p[0].isdigit():
        for k, v in MAP.items():
            if p[8].startswith(k):
                p[8] = v
        rows.append(p)
c = collections.Counter(p[8].split(" (")[0] for p in rows)
assert not any(p[8].startswith("PENDING") for p in rows), "pending rows left"
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("R16_CLASSIFICATION_primary_r3 · FINAL CLASSIFICATION (PLANNER_PUSH_131 A1-A5, 132 F1-F5, 133 G1-G3)\n")
    f.write("Result: %d hits, %s; 0 real reads, 0 breaches of independence (planner, PLANNER_PUSH_133).\n" % (len(rows), dict(c)))
    f.write("Disclosures (PLANNER_PUSH_133 D): D1 no pre-lock allow-list in the scanner's format, hits mapped afterwards from\n")
    f.write("records; D2 src\v2_de_kernel.c in neither lock manifest, unchanged in every accepted image from G_R0.2_5 to\n")
    f.write("G_R9.1_1; D3 the full-scan cross-check pending.\n")
    f.write("N | GROUP | PATH (where) | MATCHED STRING | RULE | KIND | SCANNER CLASS | BASIS | FINAL\n")
    f.write("\n".join(" | ".join(p) for p in rows) + "\n")
print(len(rows), dict(c))
