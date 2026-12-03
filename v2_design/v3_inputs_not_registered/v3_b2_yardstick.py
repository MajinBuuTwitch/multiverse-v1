# NOT REGISTERED: v3-design extra (PLANNER_PUSH_138 B.2). Never part of v2's record.
# Fit yardstick: best-fit chi^2 by optimiser (no nested sampling) for flat LCDM (3 parameters: Omega_m, h, 100 omega_b)
# and CPL (5: + w0, wa) on each Bucket 1 supernova compilation, with the PRIMARY's LOCKED likelihood code
# (lock_a2\code_primary\src\likelihoods.joint_chi2_cpl: BAO + compressed CMB + SN; imported read-only, no bytecode),
# the same data files the locked R7.9 script reads (_ORIGINALS BAO/CMB CSVs; data\pantheon_plus, data\des_dovekie), and
# the registered prior box as bounds. Multi-start L-BFGS-B and Nelder-Mead (fixed seed), best kept. Beside R7.9's best
# chi^2 (= -2 max logl of its v2 posterior, 6 parameters) from results\r79\r79_summary.json.
import json, math, sys, time
sys.dont_write_bytecode = True
LOCK = r"D:\Multiverse_V2\00_design\lock_a2\code_primary"
P = r"D:\Multiverse_V2_Primary"
sys.path.insert(0, LOCK)
import numpy as np
from scipy import optimize
from src import likelihoods as lik, v2_priors as pr
out = sys.argv[1]
bao = lik.BAOLikelihood(P + r"\_ORIGINALS\BAO_MEASURED.csv", P + r"\_ORIGINALS\BAO_TEMPLATE_COV.csv")
cmb = lik.CMBLikelihood(P + r"\_ORIGINALS\CMB_MEASURED.csv", P + r"\_ORIGINALS\CMB_TEMPLATE.csv")
sns = {"pantheon": lik.PantheonPlusLikelihood(P + r"\data\pantheon_plus\Pantheon+SH0ES.dat", P + r"\data\pantheon_plus\Pantheon+SH0ES_STAT+SYS.cov"),
       "dovekie": lik.DESDovekieLikelihood(P + r"\data\des_dovekie\DES-Dovekie_HD.csv", P + r"\data\des_dovekie\STAT+SYS.npz")}
r79 = json.load(open(P + r"\round1_freeze_primary\results\r79\r79_summary.json", encoding="utf-8"))
B = {"lcdm": [(pr.OM_LO, pr.OM_HI), (pr.H_LO, pr.H_HI), (pr.WB100_LO, pr.WB100_HI)],
     "cpl": [(pr.OM_LO, pr.OM_HI), (pr.H_LO, pr.H_HI), (pr.WB100_LO, pr.WB100_HI), (pr.W0_LO, pr.W0_HI), (pr.WA_LO, pr.WA_HI)]}
def chi2(x, model, sn):
    x = [min(max(v, lo), hi) for v, (lo, hi) in zip(x, B[model])]
    w0, wa = (x[3], x[4]) if model == "cpl" else (-1.0, 0.0)
    c = lik.joint_chi2_cpl(x[0], x[1], x[2], w0, wa, bao, cmb, sn)
    return c if math.isfinite(c) else 1e30
rng = np.random.default_rng(20261203)
res = {"NOT_REGISTERED": "v3-design extra, PLANNER_PUSH_138 B.2; never part of v2's record", "seed": 20261203, "fits": {}}
for comp, sn in sns.items():
    v2 = r79["compilations"][comp]
    v2_best = min(s["best_chi2"] for s in v2["seeds"])
    res["fits"][comp] = {"v2_r79_best_chi2": v2_best, "v2_n_params": 6}
    for model in ("lcdm", "cpl"):
        t0 = time.time(); best = (math.inf, None); n_eval = 0
        starts = [[lo + (hi - lo) * u for (lo, hi), u in zip(B[model], rng.random(len(B[model])))] for _ in range(24)]
        starts.insert(0, [0.31, 0.68, 2.24] + ([-1.0, 0.0] if model == "cpl" else []))
        for x0 in starts:
            for meth in ("L-BFGS-B", "Nelder-Mead"):
                r = optimize.minimize(chi2, x0, args=(model, sn), method=meth, bounds=B[model],
                                      options={"maxiter": 20000} if meth == "Nelder-Mead" else {"maxiter": 2000})
                n_eval += int(r.nfev)
                if r.fun < best[0]:
                    best = (float(r.fun), [float(v) for v in r.x], meth)
        res["fits"][comp][model] = {"best_chi2": best[0], "params": best[1], "method": best[2], "n_params": len(B[model]),
                                    "n_starts": len(starts), "n_evaluations": n_eval, "seconds": time.time() - t0,
                                    "param_names": ["Omega_m", "h", "100omega_b"] + (["w0", "wa"] if model == "cpl" else [])}
        print(comp, model, "best chi2 %.4f" % best[0], best[1], "%.0f s" % (time.time() - t0), flush=True)
    f = res["fits"][comp]
    f["delta_chi2_vs_lcdm"] = {"cpl": f["cpl"]["best_chi2"] - f["lcdm"]["best_chi2"], "v2_r79": v2_best - f["lcdm"]["best_chi2"]}
with open(out, "x", encoding="utf-8", newline="\n") as fh:
    json.dump(res, fh, indent=2)
print(json.dumps({c: res["fits"][c]["delta_chi2_vs_lcdm"] for c in res["fits"]}))
