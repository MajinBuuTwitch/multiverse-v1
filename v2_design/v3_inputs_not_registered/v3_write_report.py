# NOT REGISTERED: writes V3_DIAGNOSTICS_NOT_REGISTERED.txt from V3_B1_summary.json, the per-sample files and
# V3_B2_yardstick.json (PLANNER_PUSH_138 B). Never part of v2's record.
import hashlib, json, os
import numpy as np
D = r"D:\Multiverse_V2\00_design\v3_extras_not_registered"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
S = json.load(open(os.path.join(D, "V3_B1_summary.json"), encoding="utf-8"))
Y = json.load(open(os.path.join(D, "V3_B2_yardstick.json"), encoding="utf-8"))
L = []
P = L.append
P("NOT REGISTERED · v3-design extras from R7.9 (PLANNER_PUSH_138 B) · never part of v2's record · Primary Multiverse Code, 2026-12-03")
P("")
P("Computed outside both pipelines' freezes, in D:\\Multiverse_V2\\00_design\\v3_extras_not_registered\\, on local CPU (no Modal, no cost).")
P("Code: the PRIMARY's LOCKED src (lock_a2\\code_primary\\src, LOCK_MANIFEST_a2), imported read-only; numpy 2.5.5 and scipy 1.18.1 as in")
P("its locked requirements (Python 3.14.7). No C compiler on this PC, so the shape check runs the locked pure-Python reference path")
P("(v2_dark_energy.solve_point + v2_shape_check.eval_bands_from_solution, as eval_shape_point_py with run_ev_mode=0), which the locked")
P("code documents as an exact match to its C kernel. Sanity check: 0 of 10,000 samples pass in full, as R7.9's registered 0.")
P("")
P("B.1  PER-CONDITION BREAKDOWN on a thinned subsample of each compilation's pooled R7.9 posterior (primary)")
for c, o in S["compilations"].items():
    h = o["header"]
    P("")
    P("  %s: pool results\\r79\\r79_%s_pool.npz (%d samples, shape-check background, option 2), thinned to %d with numpy" % (c, c, h["pool_size"], o["n"]))
    P("  default_rng(%d).choice(..., replace=False); per-sample file V3_B1_%s_samples.jsonl; %.0f CPU-seconds." % (h["seed"], c, o["seconds_total"]))
    P("  solver exits: %s; solvable (kappa >= 0, converged, E2 > 0): %d of %d" % (o["exit_reasons"], o["n_solvable"], o["n"]))
    P("  %-34s %10s %18s" % ("condition", "fail share", "fail-ONLY share"))
    for k in ("solvable", "V1", "V2", "V3", "V4_excur", "V4_gross"):
        P("  %-34s %10.4f %18.4f" % (k, o["fail_share"][k], o["fail_only_share"][k]))
    P("  V1's parts (fail share over all %d): Omega_de(today) > 0: %.4f; exactly one crossing in 1/1.8 <= a <= 1/1.2: %.4f;" % (
        o["n"], o["fail_share"]["V1 part: V1_ode_today_pos"], o["fail_share"]["V1 part: V1_one_crossing_in_window"]))
    P("    d rho_de/d ln a > 0 at z = 0.8: %.4f; < 0 at z = 0.2: %.4f" % (o["fail_share"]["V1 part: V1_drho_z0p8_pos"], o["fail_share"]["V1 part: V1_drho_z0p2_neg"]))
    rs = [json.loads(l) for l in open(os.path.join(D, "V3_B1_%s_samples.jsonl" % c), encoding="utf-8").read().splitlines()[1:]]
    last = np.array([r["crossings_z"][-1] for r in rs if r.get("crossings_z")], dtype=float)
    first = np.array([r["crossings_z"][0] for r in rs if r.get("crossings_z")], dtype=float)
    q = lambda v: "  ".join("p%d %.4g" % (p, np.percentile(v, p)) for p in (5, 16, 50, 84, 95))
    pc = o["percentiles"]
    fmt = lambda d: "  ".join("p%s %.4g" % (k[1:], v) for k, v in d.items() if k.startswith("p"))
    P("  distributions (solvable samples; 5/16/50/84/95%):")
    P("    peak rho_de / rho_de(today)    %s" % fmt(pc["peak_over_today"]))
    P("    crossing z, earliest (highest) %s" % q(first))
    P("    crossing z, latest (lowest)    %s   (samples with no crossing: %.4f)" % (q(last), o["share_with_no_crossing"]))
    P("    a_turn (where turnaround <= 100) %s   (turnaround by a = 100: %.4f of all)" % (fmt(pc["a_turn_if_turnaround"]), o["share_with_turnaround_by_100"]))
    P("    f_dm,excur                     %s" % fmt(pc["f_dm_excur"]))
    P("    f_dm,gross                     %s" % fmt(pc["f_dm_gross"]))
    P("  passing in full: %d; if V4 (both parts) alone were lifted: %d (%.2f%%); if V3 alone were lifted: %d (%.2f%%);" % (
        o["pass_full"], o["pass_if_V4_lifted"], 100 * o["pass_if_V4_lifted"] / o["n"], o["pass_if_V3_lifted"], 100 * o["pass_if_V3_lifted"] / o["n"]))
    P("  if V3 and V4 were both lifted: %d (%.2f%%)" % (o["pass_if_V3_and_V4_lifted"], 100 * o["pass_if_V3_and_V4_lifted"] / o["n"]))
P("")
P("B.2  FIT YARDSTICK: best-fit chi^2 by optimiser (no nested sampling), primary's LOCKED likelihoods.joint_chi2_cpl")
P("  (BAO + compressed CMB + SN; _ORIGINALS BAO/CMB CSVs and data\\pantheon_plus, data\\des_dovekie as R7.9 reads them), within the")
P("  registered prior box; %d starts each (one fiducial + random, numpy default_rng(%d)), L-BFGS-B and Nelder-Mead, best kept." % (
    Y["fits"]["pantheon"]["lcdm"]["n_starts"], Y["seed"]))
P("  v2's figure is R7.9's best chi^2 = -2 max logl over its three seeds (results\\r79\\r79_summary.json), a sampled maximum, not optimised.")
P("  %-10s %-8s %8s %12s %18s  %s" % ("comp", "model", "n_par", "best chi2", "delta vs LCDM", "best-fit parameters"))
for c, f in Y["fits"].items():
    lc = f["lcdm"]["best_chi2"]
    for m in ("lcdm", "cpl"):
        P("  %-10s %-8s %8d %12.4f %18.4f  %s" % (c, m, f[m]["n_params"], f[m]["best_chi2"], f[m]["best_chi2"] - lc,
                                                 ", ".join("%s %.5g" % kv for kv in zip(f[m]["param_names"], f[m]["params"]))))
    P("  %-10s %-8s %8d %12.4f %18.4f  (R7.9 sampled maximum)" % (c, "v2 R7.9", f["v2_n_params"], f["v2_r79_best_chi2"], f["v2_r79_best_chi2"] - lc))
P("")
P("FILES (SHA-256)")
for n in sorted(os.listdir(D)):
    p = os.path.join(D, n)
    if os.path.isfile(p) and not n.startswith("V3_DIAGNOSTICS") and not n.startswith("V3_NOT_REGISTERED_MANIFEST"):
        P("  %s  %s" % (sha(p), n))
with open(os.path.join(D, "V3_DIAGNOSTICS_NOT_REGISTERED.txt"), "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
