# PAPER_FACTS_r1 item 1 (PLANNER_PUSH_141): from the frozen R7.1 grid CSVs, per option and pipeline: solvable nodes
# (pass_solv_kappa = pass_solv_E2 = pass_solv_conv = 1) failing ONLY V3 (V1, V2, V4_excur, V4_gross all 1), failing ONLY V4
# (both V4 parts 0, V1 V2 V3 1), failing ONLY V1; the same on the original grid (orig_i_gamma >= 0); and for the V3-only
# nodes the index ranges, converted to gamma_u, Omega_coh and T_init with the primary's locked index maps
# (v2_shape_check.gamma_from_i_gamma, coh_from_i_coh, tinit_from_i_tinit; bookkeeping, no solve). The CSVs carry no peak/today
# column and no shape-check f_dm (only ev_f_dm_* from the evidence-fit pass): reported as missing.
import csv, json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\Multiverse_V2\00_design\lock_a2\code_primary")
from src import v2_shape_check as sc
out = sys.argv[1]; jobs = sys.argv[2:]          # entries "label=option=path"
res = {}
for j in jobs:
    label, opt, path = j.split("=", 2); opt = int(opt)
    c = {"solvable": 0, "only_V3": 0, "only_V4": 0, "only_V1": 0, "orig_solvable": 0, "orig_only_V3": 0, "orig_only_V4": 0, "orig_only_V1": 0}
    rng = {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.reader(f); h = next(rd); ix = {k: i for i, k in enumerate(h)}
        g = lambda r, k: r[ix[k]]
        for r in rd:
            if not (g(r, "pass_solv_kappa") == "1" and g(r, "pass_solv_E2") == "1" and g(r, "pass_solv_conv") == "1"):
                continue
            v1, v2, v3, v4e, v4g = (g(r, k) == "1" for k in ("pass_V1", "pass_V2", "pass_V3", "pass_V4_excur", "pass_V4_gross"))
            orig = g(r, "orig_i_gamma") != "-1"
            c["solvable"] += 1; c["orig_solvable"] += orig
            k3 = (not v3) and v1 and v2 and v4e and v4g
            k4 = (not v4e) and (not v4g) and v1 and v2 and v3
            k1 = (not v1) and v2 and v3 and v4e and v4g
            c["only_V3"] += k3; c["only_V4"] += k4; c["only_V1"] += k1
            c["orig_only_V3"] += orig and k3; c["orig_only_V4"] += orig and k4; c["orig_only_V1"] += orig and k1
            if k3:
                for key, val in (("i_gamma", g(r, "i_gamma")), ("i_coh", g(r, "i_coh")), ("i_Tinit", g(r, "i_Tinit"))):
                    v = float(val); lo, hi = rng.get(key, (v, v)); rng[key] = (min(lo, v), max(hi, v))
    conv = {}
    if rng:
        conv["gamma_u"] = [sc.gamma_from_i_gamma(rng["i_gamma"][0]), sc.gamma_from_i_gamma(rng["i_gamma"][1])]
        conv["Omega_coh"] = [sc.coh_from_i_coh(rng["i_coh"][0]), sc.coh_from_i_coh(rng["i_coh"][1])]
        if rng["i_Tinit"][1] >= 0:
            conv["T_init_index_range"] = list(rng["i_Tinit"])
    res[label] = {"option": opt, "file": path, "counts": c, "only_V3_index_ranges": rng, "only_V3_value_ranges": conv,
                  "missing_columns": ["peak/today (max rho_de / rho_de(today))", "shape-check f_dm,excur (only ev_f_dm_excur, evidence pass)"]}
    print(label, c, conv, flush=True)
with open(out, "x", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
