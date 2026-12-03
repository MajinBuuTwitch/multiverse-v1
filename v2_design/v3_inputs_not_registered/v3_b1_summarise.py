# NOT REGISTERED: v3-design extra (PLANNER_PUSH_138 B.1 summary). Never part of v2's record.
# Summarises V3_B1_<comp>_samples.jsonl: share failing each condition, share failing ONLY that condition, percentiles of
# the diagnostics, and counts passing if V4 alone, or V3 alone, were lifted. Writes V3_B1_summary.json.
import json, sys
import numpy as np
outp = sys.argv[1]; files = sys.argv[2:]
COND = ["solvable", "V1", "V2", "V3", "V4_excur", "V4_gross"]
def flags(r):
    solv = r["solv_kappa"] == 1 and r["solv_E2"] == 1 and r["solv_conv"] == 1
    f = {"solvable": solv}
    for k in ("V1", "V2", "V3", "V4_excur", "V4_gross"):
        f[k] = solv and r.get(k) == 1
    return f
res = {"NOT_REGISTERED": "v3-design extra, PLANNER_PUSH_138 B.1; never part of v2's record", "compilations": {}}
for path in files:
    lines = open(path, encoding="utf-8").read().splitlines()
    head = json.loads(lines[0]); rs = [json.loads(l) for l in lines[1:]]
    n = len(rs); F = [flags(r) for r in rs]
    out = {"header": head, "n": n, "exit_reasons": {}, "fail_share": {}, "fail_only_share": {}, "percentiles": {}}
    for r in rs:
        out["exit_reasons"][r["exit"]] = out["exit_reasons"].get(r["exit"], 0) + 1
    for c in COND:
        fails = [not f[c] for f in F]
        out["fail_share"][c] = sum(fails) / n
        only = [(not f[c]) and all(f[o] for o in COND if o != c) for f in F]
        out["fail_only_share"][c] = sum(only) / n
    solv = [r for r, f in zip(rs, F) if f["solvable"]]
    out["n_solvable"] = len(solv)
    for k in ("V1_ode_today_pos", "V1_one_crossing_in_window", "V1_drho_z0p8_pos", "V1_drho_z0p2_neg"):
        out["fail_share"]["V1 part: " + k] = sum(1 for r in solv if r.get(k) != 1) / n
    def pct(vals):
        v = np.array([x for x in vals if x is not None and np.isfinite(x)], dtype=float)
        return {"n": int(v.size), **({"p%d" % q: float(np.percentile(v, q)) for q in (5, 16, 50, 84, 95)} if v.size else {})}
    out["percentiles"]["peak_over_today"] = pct([r.get("peak_over_today") for r in solv])
    out["percentiles"]["crossing_z_first"] = pct([r["crossings_z"][0] if r.get("crossings_z") else None for r in solv])
    out["share_with_no_crossing"] = sum(1 for r in solv if not r.get("crossings_z")) / n
    out["percentiles"]["n_crossings"] = pct([len(r.get("crossings_z") or []) for r in solv])
    out["percentiles"]["a_turn_if_turnaround"] = pct([r["a_turn"] for r in solv if r.get("has_turnaround") and r.get("a_turn") is not None])
    out["share_with_turnaround_by_100"] = sum(1 for r in solv if r.get("V3") == 1) / n
    out["percentiles"]["f_dm_excur"] = pct([r.get("f_dm_excur") for r in solv])
    out["percentiles"]["f_dm_gross"] = pct([r.get("f_dm_gross") for r in solv])
    out["pass_full"] = sum(1 for f in F if all(f[c] for c in COND))
    out["pass_if_V4_lifted"] = sum(1 for f in F if all(f[c] for c in ("solvable", "V1", "V2", "V3")))
    out["pass_if_V3_lifted"] = sum(1 for f in F if all(f[c] for c in ("solvable", "V1", "V2", "V4_excur", "V4_gross")))
    out["pass_if_V3_and_V4_lifted"] = sum(1 for f in F if all(f[c] for c in ("solvable", "V1", "V2")))
    out["pass_full_check_vs_solver_flag"] = sum(1 for r in rs if r.get("pass_full") == 1)
    out["seconds_total"] = sum(r["seconds"] for r in rs)
    res["compilations"][head["compilation"]] = out
    print(head["compilation"], "n", n, "pass", out["pass_full"], "solver flag", out["pass_full_check_vs_solver_flag"],
          "fail", {k: round(v, 4) for k, v in out["fail_share"].items()}, "only", {k: round(v, 4) for k, v in out["fail_only_share"].items()},
          "V4 lifted", out["pass_if_V4_lifted"], "V3 lifted", out["pass_if_V3_lifted"], "both", out["pass_if_V3_and_V4_lifted"])
with open(outp, "x", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
