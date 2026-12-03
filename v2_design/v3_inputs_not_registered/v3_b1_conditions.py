# NOT REGISTERED: v3-design extra (PLANNER_PUSH_138 B.1). Never part of v2's record.
# Per-condition breakdown of the R7.1 shape check on a thinned subsample of each compilation's pooled R7.9 posterior,
# evaluated with the PRIMARY's LOCKED solver (lock_a2\code_primary\src, imported read-only, no bytecode written),
# through its pure-Python reference path (de.solve_point + v2_shape_check.eval_bands_from_solution, the same calls
# eval_shape_point_py makes with run_ev_mode=0; no C compiler on this PC). Sample -> point mapping as the locked
# r79_post_kill_modal.py: gamma_u = exp(s[3]), Omega_coh = exp(s[4]), T_init = s[5], shape background, option 2.
# Usage: v3_b1_conditions.py <pool npz> <compilation> <n> <seed> <workers> <out jsonl>   (or: --time <pool npz> k)
import json, math, multiprocessing as mp, os, sys, time
LOCK = r"D:\Multiverse_V2\00_design\lock_a2\code_primary"
_S = {}

def _init():
    sys.dont_write_bytecode = True
    sys.path.insert(0, LOCK)
    from src import v2_dark_energy as de, v2_shape_check as sc, v2_de_fast as fast
    solver = fast.FastDESolver(spacing_div=1, so_path=None)
    _S.update(de=de, sc=sc, grid=solver.grid, bg=solver.shape_bg)

def evaluate(args):
    idx, g, c, t = args
    de, sc, grid, bg = _S["de"], _S["sc"], _S["grid"], _S["bg"]
    t0 = time.perf_counter()
    sol = de.solve_point(gamma_u=g, Omega_coh=c, T_init=t, bg=bg, grid=grid, max_passes=50, keep_full_arrays=False, variant="de_f2")
    pk, pe2, pc, mk, me2, mc = sc._fill_solv_codes_py(sol)
    rec = {"idx": idx, "gamma_u": g, "Omega_coh": c, "T_init": t, "exit": sol.exit_reason, "converged": bool(sol.converged),
           "solv_kappa": pk, "solv_E2": pe2, "solv_conv": pc, "a_turn": float(sol.a_turn) if sol.a_turn is not None else None,
           "has_turnaround": bool(getattr(sol, "has_turnaround", False)),
           "f_dm_excur": float(sol.f_dm_excur), "f_dm_gross": float(sol.f_dm_gross)}
    if sol.converged:
        b = sc.eval_bands_from_solution(sol, g, c, bg, grid, variant="de_f2")
        j1 = grid.j_1
        d = b["d_rho_past"]; lna = grid.ln_a[: j1 + 1]
        cross = []                                   # every sign change of d rho_de / d ln a, as z (same rule as V1)
        import numpy as np
        nz = np.flatnonzero(d != 0.0)
        if len(nz) >= 2:
            dn = d[nz]
            for s_ in np.flatnonzero((dn[:-1] > 0.0) != (dn[1:] > 0.0)):
                i0, i1 = int(nz[s_]), int(nz[s_ + 1])
                l = float(lna[i0]) + (-float(d[i0])) * (float(lna[i1]) - float(lna[i0])) / (float(d[i1]) - float(d[i0]))
                cross.append(1.0 / math.exp(l) - 1.0)
        rec.update(V1=b["pass_V1"], V1_ode_today_pos=int(float(sol.Omega_de_past[j1]) > 0.0), V1_one_crossing_in_window=int(b["n_cross_in_window"] == 1),
                   n_cross_in_window=int(b["n_cross_in_window"]), V1_drho_z0p8_pos=int(math.isfinite(b["d_rho_z0p8"]) and b["d_rho_z0p8"] > 0),
                   V1_drho_z0p2_neg=int(math.isfinite(b["d_rho_z0p2"]) and b["d_rho_z0p2"] < 0), crossings_z=cross,
                   V2=b["pass_V2"], peak_over_today=float(b["max_ode_ratio"]), V3=b["pass_V3"], V4_excur=b["pass_V4_excur"],
                   V4_gross=b["pass_V4_gross"], pass_full=b["pass_full"])
    else:
        rec.update(V1=-1, V2=-1, V3=-1, V4_excur=-1, V4_gross=-1, pass_full=0)
    rec["seconds"] = time.perf_counter() - t0
    return rec

def main():
    import numpy as np
    if sys.argv[1] == "--time":
        d = np.load(sys.argv[2]); s = d[[k for k in d.files][0]]
        _init()
        for i in range(int(sys.argv[3])):
            r = evaluate((i, math.exp(float(s[i][3])), math.exp(float(s[i][4])), float(s[i][5])))
            print(i, r["exit"], r.get("pass_full"), "%.2f s" % r["seconds"], flush=True)
        return
    pool_npz, comp, n, seed, workers, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    d = np.load(pool_npz); key = d.files[0]; s = d[key]
    rng = np.random.default_rng(seed)
    pick = np.sort(rng.choice(len(s), size=min(n, len(s)), replace=False))
    jobs = [(int(i), math.exp(float(s[i][3])), math.exp(float(s[i][4])), float(s[i][5])) for i in pick]
    print("NOT REGISTERED · %s: pool %s key %s, %d samples, thinned to %d with numpy default_rng(%d), %d workers" % (
        comp, os.path.basename(pool_npz), key, len(s), len(jobs), seed, workers), flush=True)
    t0 = time.time(); done = 0
    with open(out, "x", encoding="utf-8", newline="\n") as f, mp.Pool(workers, initializer=_init) as p:
        f.write(json.dumps({"NOT_REGISTERED": "v3-design extra, PLANNER_PUSH_138 B.1; never part of v2's record", "compilation": comp,
                            "pool": os.path.basename(pool_npz), "pool_key": key, "pool_size": int(len(s)), "n": len(jobs), "seed": seed}) + "\n")
        for r in p.imap_unordered(evaluate, jobs, chunksize=4):
            f.write(json.dumps(r) + "\n"); done += 1
            if done % 500 == 0:
                print("%s %d/%d %.0f s" % (comp, done, len(jobs), time.time() - t0), flush=True)
    print("%s done %d in %.0f s" % (comp, done, time.time() - t0), flush=True)

if __name__ == "__main__":
    main()
