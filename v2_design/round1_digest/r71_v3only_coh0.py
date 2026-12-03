# PLANNER_PUSH_142 item 2: of the Option 2 nodes failing ONLY V3 (solvable; V1, V2, V4_excur, V4_gross all 1; V3 0), how many have
# i_coh = 0 (Omega_coh = 0) and how many i_gamma at gamma_u = 0 (the locked index map gives gamma_u from i_gamma; its minimum is
# 1e-3, so none can be 0). The grid CSV's columns are listed so that the absence of any turnaround column is shown.
import csv, json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\Multiverse_V2\00_design\lock_a2\code_primary")
from src import v2_shape_check as sc
out = sys.argv[1]; res = {}
for label, path in (("P_opt2", sys.argv[2]), ("R_opt2", sys.argv[3])):
    c = {"only_V3": 0, "only_V3_coh0": 0, "only_V3_gamma0": 0, "only_V3_coh0_by_i_gamma": {}}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.reader(f); h = next(rd); ix = {k: i for i, k in enumerate(h)}
        for r in rd:
            if not (r[ix["pass_solv_kappa"]] == "1" and r[ix["pass_solv_E2"]] == "1" and r[ix["pass_solv_conv"]] == "1"):
                continue
            if r[ix["pass_V3"]] == "0" and all(r[ix[k]] == "1" for k in ("pass_V1", "pass_V2", "pass_V4_excur", "pass_V4_gross")):
                c["only_V3"] += 1
                if r[ix["i_coh"]] == "0":
                    c["only_V3_coh0"] += 1
                if sc.gamma_from_i_gamma(float(r[ix["i_gamma"]])) == 0.0:
                    c["only_V3_gamma0"] += 1
    c["columns"] = h
    c["turnaround_columns"] = [k for k in h if "turn" in k.lower() or "a_t" in k.lower()]
    res[label] = c
    print(label, {k: v for k, v in c.items() if k not in ("columns", "only_V3_coh0_by_i_gamma")}, flush=True)
res["gamma_u_min_on_grid"] = sc.gamma_from_i_gamma(0.0)
with open(out, "x", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
