# R16_CLASSIFICATION_rebuild_r3.txt, the FINAL rebuild classification: r2 with PLANNER_PUSH_137's rulings on every
# open or pending row (H5 and H7 conditions met; B4(d) EXPECTED as unlocked orchestration, disclosed).
import collections, sys
src, out = sys.argv[1], sys.argv[2]
rows = []
for ln in open(src, encoding="utf-8"):
    p = ln.rstrip("\n").split(" | ")
    if len(p) == 9 and p[0].isdigit():
        f = p[8]
        if "CONDITION OPEN" in f and f.startswith("EXPECTED (H5"):
            f = "EXPECTED (H5, PLANNER_PUSH_134; condition met, PLANNER_PUSH_137: inert quotations, none fetched)"
        elif "CONDITION OPEN" in f and f.startswith("EXPECTED (H7"):
            f = "EXPECTED (H7, PLANNER_PUSH_134; condition met, PLANNER_PUSH_137: written by the app)"
        elif f.startswith("PENDING (PLANNER_PUSH_136 1d"):
            f = "EXPECTED (PLANNER_PUSH_137: unlocked orchestration calling only locked computation; disclosed)"
        p[8] = f
        rows.append(p)
assert not any(r[8].startswith("PENDING") or "CONDITION OPEN" in r[8] for r in rows)
c = collections.Counter(r[8].split(" (")[0] for r in rows)
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("R16_CLASSIFICATION_rebuild_r3 · FINAL CLASSIFICATION (PLANNER_PUSH_131 A1-A5; 132 F1; 134 H1-H7; 136 B4 a-c; 137)\n")
    f.write("Result: %d hits, %s; 0 real reads, 0 breaches of independence (planner, PLANNER_PUSH_137).\n" % (len(rows), dict(c)))
    f.write("Disclosures (PLANNER_PUSH_137): H1 the runner registered only sealed\\*.enc (the 12 root .enc files listed as\n")
    f.write("unsupported, each at its recorded hash); H2 .codex\\config.toml rewritten at relaunch after the freeze; the\n")
    f.write("sampler-progress reads in R_101 and R_102; the unlocked cloud_state launchers and dispatchers; the post-lock edits\n")
    f.write("to round1_reports.py (part 12) and round1_stage_b.py (parts 9-10), each traced to a pre-edit backup byte-identical\n")
    f.write("to its locked copy. The full-scan cross-check (PUSH_130 1d) for the rebuild is recorded separately.\n")
    f.write("N | GROUP | PATH (where) | MATCHED STRING | RULE | KIND | SCANNER CLASS | BASIS | FINAL\n")
    f.write("\n".join(" | ".join(r) for r in rows) + "\n")
print(len(rows), dict(c))
