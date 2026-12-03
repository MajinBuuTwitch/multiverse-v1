# R16B_SEALED_CLASSIFICATION_DRAFT.txt (PLANNER_PUSH_140 item 2): every hit of the post-opening scan, with a DRAFT group from the
# evidence files (Code drafts; the planner rules under R1.6(c), as before).
import os, re, sys
R = r"D:\Multiverse_V2\00_design\r16"
GROUPS = {
 "S1": "coincidental number: a 3- or 4-significant-figure form of a sealed number matching an unrelated quantity (R4.4 convergence"
       " percentages 0.0918% / 0.0937%; background task ids 'task-3344' and the like, and a UUID fragment '-3468-', read with the hyphen"
       " as a minus sign)",
 "S2": "sampler word in code, settings, rulebook or library text (a quotation or listing, not a fake-fit command output)",
 "S3": "sampler numbers in a non-fake-fit output: the primary reading its own pre-lock R4.2 gate-reference logs (rows 275, 776;"
       " real-data gate references, a permitted step) and a synthetic dynesty environment check (row 1298); no fake-fit output",
}
S3_ROWS = {("primary", 275), ("primary", 776), ("primary", 1298)}
out = ["R16B_SEALED_CLASSIFICATION_DRAFT · R1.6(b) post-opening scan · DRAFT for the planner's ruling (R1.6(c)) · Primary Multiverse Code",
       "Sources: R16B_SEALED_primary_20261203T072741Z.txt, R16B_SEALED_rebuild_20261203T073222Z.txt; evidence R16B_SEALED_EVIDENCE_<w>.txt",
       "Groups:"] + ["  %s %s" % kv for kv in GROUPS.items()] + ["", "W | N | GROUP | ID | WHERE | KIND"]
counts = {}
for w, f in (("primary", "R16B_SEALED_primary_20261203T072741Z.txt"), ("rebuild", "R16B_SEALED_rebuild_20261203T073222Z.txt")):
    for i, l in enumerate([l for l in open(os.path.join(R, f), encoding="utf-8") if l.count(" | ") == 4], 1):
        rule, hid, where, kind, cls = l.rstrip("\n").split(" | ")
        m = re.search(r"\|row (\d+)$", where); row = int(m.group(1)) if m else None
        g = "S1" if hid.startswith(("R44D", "R86", "R85")) else ("S3" if (w, row) in S3_ROWS else "S2")
        counts[(w, g)] = counts.get((w, g), 0) + 1
        out.append("%s | %d | %s | %s | %s | %s" % (w, i, g, hid, where, kind))
out.insert(3 + len(GROUPS), "Counts: " + ", ".join("%s %s %d" % (w, g, n) for (w, g), n in sorted(counts.items())))
with open(os.path.join(R, "R16B_SEALED_CLASSIFICATION_DRAFT.txt"), "x", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(out) + "\n")
print(counts)
