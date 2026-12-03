# ROUND1_RESULTS_DIGEST helper (bookkeeping from the stamped archive; percentiles of frozen pools, no new fit):
# SPARC free-route posterior percentiles of R_core and a0 in both pipelines, the density at R_core's prior edges
# (log-uniform [10, 1000] kpc, spec §1.3), and the rebuild's R7.9 pool sizes and best chi^2 (= -2 max logl, as the
# primary's records it) from its per-seed posteriors and pooled file.
import glob, hashlib, json, math, os, sys
import numpy as np
A = r"D:\MULTIVERSE_RELEASE\v2_design\round1"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]
out = {}
def sparc(path, key, cols_are_ln):
    d = np.load(path); s = d[key]
    rc = np.exp(s[:, 0]) if cols_are_ln else s[:, 0]
    a0 = np.exp(s[:, 1]) if cols_are_ln else s[:, 1]
    q = lambda v: {str(p): float(np.percentile(v, p)) for p in (2.5, 16, 50, 84, 97.5)}
    lr = np.log(rc); edges = np.linspace(math.log(10), math.log(1000), 41)
    h, _ = np.histogram(lr, bins=edges, density=True)
    return {"file": os.path.relpath(path, A), "sha12": sha(path), "n": int(len(s)), "R_core_kpc": q(rc), "a0_ms2": q(a0),
            "share_R_core_ge_900": float(np.mean(rc >= 900)), "share_R_core_ge_990": float(np.mean(rc >= 990)),
            "lnRcore_hist40_top_bin_over_max": float(h[-1] / h.max()), "lnRcore_hist40_bottom_bin_over_max": float(h[0] / h.max()),
            "R_core_max_sample": float(rc.max())}
p = os.path.join(A, r"primary_freeze\results\r73\pools\sparc_free.npz")
out["sparc_primary"] = sparc(p, "pool", True)
r = glob.glob(os.path.join(A, r"rebuild_freeze\R7.3_free\free\equal_weight_*.npz"))[0]
d = np.load(r); med0 = float(np.median(d["samples"][:, 0]))
out["sparc_rebuild"] = sparc(r, "samples", med0 < 50)      # columns in ln units if the median is small
out["sparc_rebuild"]["columns_were_ln"] = med0 < 50
for comp in ("pantheon", "dovekie"):
    f = glob.glob(os.path.join(A, r"rebuild_freeze\R7.9\%s\equal_weight_*.npz" % comp))[0]
    e = np.load(f)
    seeds = {}
    for sp in sorted(glob.glob(os.path.join(A, r"rebuild_freeze\R7.9\%s\2026112*\start_1600\posterior.npz" % comp))):
        z = np.load(sp); seeds[sp.split("\\")[-3]] = {"max_logl": float(z["logl"].max()), "best_chi2": float(-2 * z["logl"].max()),
                                                     "logz": float(z["logz"]), "logzerr": float(z["logzerr"]), "n_weighted": int(len(z["logl"])), "sha12": sha(sp)}
    out["r79_rebuild_" + comp] = {"pool_file": os.path.relpath(f, A), "sha12": sha(f), "pool_size": int(len(e["samples"])),
                                   "pool_max_logl": float(e["max_logl"]), "pool_best_chi2": float(-2 * e["max_logl"]),
                                   "N_eff": float(e["N_eff"]), "seeds": seeds}
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1)[:6000])
