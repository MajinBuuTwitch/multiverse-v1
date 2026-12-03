# ROUND1_RESULTS_DIGEST.txt writer (PLANNER_PUSH_138 A): bookkeeping from the stamped archive (v2_design/round1/,
# R113_ROUND1_ARCHIVE.sha256 7ed465ea), both pipelines side by side; every number carries its file and SHA-256 prefix.
import hashlib, json, os
A = r"D:\MULTIVERSE_RELEASE\v2_design\round1"
G = r"D:\Multiverse_V2\00_design\r9\digest"
def S(rel):
    p = rel if os.path.isabs(rel) else os.path.join(A, rel)
    return "%s@%s" % (os.path.relpath(p, A).replace("\\", "/") if p.startswith(A) else p, hashlib.sha256(open(p, "rb").read()).hexdigest()[:8])
J = lambda rel: json.load(open(os.path.join(A, rel), encoding="utf-8"))
L = []; P = L.append
P1 = "primary_freeze/"; R1 = "rebuild_freeze/"
r71log = J(P1 + "logs/r71_shape_check_log.json"); r73 = J(P1 + "results/r73/r73_summary.json"); r75 = J(P1 + "results/r75/r75_summary.json")
r76 = J(P1 + "results/r76/r76_summary.json"); r77 = J(P1 + "results/r77/r77_summary.json"); r78 = J(P1 + "results/r78/r78_summary.json")
r79 = J(P1 + "results/r79/r79_summary.json"); s9p = J(P1 + "r9_summary_primary.json"); s9r = J(R1 + "r9_summary_rebuild.json")
gc = json.load(open(os.path.join(G, "r71_grid_counts.json"), encoding="utf-8")); dn = json.load(open(os.path.join(G, "digest_numbers.json"), encoding="utf-8"))
pk = J(R1 + "R7.9/postkill.json"); tdr = J(R1 + "R7.5_free/td1.json"); ter = J(R1 + "R7.6/te.json"); fld = J(R1 + "R7.6/field.json")
tgr = J(R1 + "R7.7/tg.json"); t6r = J(R1 + "R7.7/t6.json"); rep = J(R1 + "R7.8/reports.json"); gal = J(R1 + "R7.3_free/galaxies.json")["free"]
maps = J(R1 + "R7.5_free/maps.json"); verdict = json.load(open(r"D:\Multiverse_V2\00_design\r9\r9_verdict.json", encoding="utf-8"))
P("ROUND1_RESULTS_DIGEST · MULTIVERSE v2 Round 1 · both pipelines side by side · Primary Multiverse Code · 2026-12-03")
P("Bookkeeping from the stamped archive (repository v2_design/round1/, R113_ROUND1_ARCHIVE.sha256 7ed465ea, commit 1bb14c3); no new")
P("computation except percentiles and counts over frozen files (scripts r71_grid_counts.py, digest_numbers.py beside this file).")
P("Each number is followed by [file@first 8 hex of its SHA-256]. P = primary (Neon), R = rebuild (Astra).")
P("VERDICT (r9_compare_verdict.py, locked): %s" % verdict["master"]["sentence"])
P("")
P("1. R7.1 SHAPE CHECK, per option (spacing_div 1)")
gkey = {k.split("\\")[-1]: v for k, v in gc.items()}
srcP = {1: r"D:\Multiverse_V2_Primary\exchange\r71_grid_opt1.csv", 2: r"D:\Multiverse_V2_Primary\exchange\r71_grid_opt2.csv", 3: r"D:\Multiverse_V2_Primary\exchange\r71_grid_opt3.csv"}
for o in (1, 2, 3):
    st = r71log["options"]["opt%d" % o]["stats"]
    gp = gc.get(srcP[o]); gr = gkey.get("r71_grid_opt%d_a2.csv" % o)
    P("  Option %d" % o)
    for lab, g in (("P", gp), ("R", gr)):
        if not g:
            P("    %s: grid counts not available" % lab); continue
        c = g["columns"]; f = lambda k, v: c.get(k, {}).get(v, 0)
        src = ("exchange/r71_grid_opt%d.csv (primary exchange; frozen in ROUND1_FREEZE_primary_R7.1)" % o) if lab == "P" else ("rebuild_freeze/R7.1_a2_part7/r71_grid_opt%d_a2.csv" % o)
        P("    %s: grid %d points (refined %d + added %d by grid_type 0/1); pass_full 1: %d; solvability fails: kappa %d, E2 %d, conv %d;" % (
            lab, g["rows"], g["grid_type"].get("0", 0), g["grid_type"].get("1", 0), f("pass_full", "1"), f("pass_solv_kappa", "0"), f("pass_solv_E2", "0"), f("pass_solv_conv", "0")))
        P("       V1 fail %d, V2 fail %d, V3 fail %d, V4_excur fail %d, V4_gross fail %d (of converged); rows with any R9.2 margin flag %d;" % (
            f("pass_V1", "0"), f("pass_V2", "0"), f("pass_V3", "0"), f("pass_V4_excur", "0"), f("pass_V4_gross", "0"), g["rows_with_any_margin_flag"]))
        P("       ORIGINAL grid (rows with orig_i_gamma >= 0): %d nodes, %d passing -> the original grid's own outcome: FAIL [%s@%s]" % (
            g["original_grid"]["nodes"], g["original_grid"]["pass_full"], src, g["sha256"][:8]))
    P("    P solver log: n_converged %d, n_not_converged %d, n_non_finite %d, kappa<0 on pass 1 %d, later %d, E2<=0 %d; locks taken (shape) %d, releases %d," % (
        st["n_converged"], st["n_not_converged"], st["n_non_finite"], st["n_kappa_neg_pass1"], st["n_kappa_neg_later"], st["n_e2_nonpos"], st["n_lock_taken_shape"], st["n_lock_releases_shape"]))
    P("      locks (evidence) %d, releases %d; bracketing pairs searched %d, skipped %d, failed mid %d, found %d [%s]" % (
        st["n_lock_taken_ev"], st["n_lock_releases_ev"], st["pairs_searched"], st["pairs_skipped"], st["pairs_failed_mid"], st["pairs_found"], S(P1 + "logs/r71_shape_check_log.json")))
    P("    R bracketing: r71_bracketed_opt%d_a2.csv holds its header only, 0 pairs found [%s]; the rebuild's searched/skipped and lock counts are in its" % (o, S(R1 + "R7.1_a2_part7/r71_bracketed_opt%d_a2.csv" % o)))
    P("      run logs (r71_run_opt%d.jsonl.gz), not in a frozen summary file." % o)
    P("    Passing points: 0 in both (P results/r71/r71_passing_detail_opt%d.json = [] [%s])." % (o, S(P1 + "results/r71/r71_passing_detail_opt%d.json" % o)))
P("  R7.1a stamped outcome: kill, no option [r9/inputs/r71a_stamped.json@9b1fbfed]. R7.1a Stage 1 requests 0 [P logs/r71_shape_check_log.json].")
P("")
P("2. R7.3 SPARC, free-a0 route (deciding test (vi))")
sp, sr = dn["sparc_primary"], dn["sparc_rebuild"]; fr = r73["fits"]["sparc_free"]
for lab, s in (("P", sp), ("R", sr)):
    rc, a0 = s["R_core_kpc"], s["a0_ms2"]
    P("  %s: R_core median %.1f kpc, 16/84 %.1f/%.1f, 2.5/97.5 %.1f/%.1f; a0 median %.4e, 16/84 %.4e/%.4e, 2.5/97.5 %.4e/%.4e m s^-2 [%s@%s, %d samples]" % (
        lab, rc["50"], rc["16"], rc["84"], rc["2.5"], rc["97.5"], a0["50"], a0["16"], a0["84"], a0["2.5"], a0["97.5"], s["file"].replace("\\", "/"), s["sha12"][:8], s["n"]))
    P("     R_core >= 900 kpc: %.3f of samples; >= 990 kpc: %.3f; the densest of 40 ln R_core bins on [10, 1000] kpc is the top one (ratio %.2f)" % (
        s["share_R_core_ge_900"], s["share_R_core_ge_990"], s["lnRcore_hist40_top_bin_over_max"]))
P("  PRIOR EDGE: in both pipelines R_core's posterior presses on the prior's upper edge (log-uniform [10, 1000] kpc, spec §1.3): its")
P("  density is highest in the top bin and its 97.5th percentile is 997 kpc. Spec §6.6's boundary rule (the rulebook has no R6.6; the")
P("  rule is spec REV2 §6.6) covers a marginal with density at its LOWER edge, reported as a one-sided 95% upper limit, and names γ_u and")
P("  k; it says nothing of an upper edge, so neither pipeline applied any boundary treatment to R_core, and no verdict depends on")
P("  R_core's interval (G3 uses the posterior median). The median, 927.6 kpc, is therefore partly set by the prior's edge; a one-sided")
P("  statement would be R_core > 740 kpc (2.5th percentile) in both. R6.5's rcore_double box moves the median to %.0f kpc and keeps PASS [%s]." % (
    r73["fits"]["sparc_box_rcore_double"]["medians"]["R_core_kpc"], S(P1 + "results/r73/r73_summary.json")))
ho = fr["held_out"]
P("  Held-out median reduced chi^2 (87 galaxies, at the posterior median): P %.6f [r73_summary.json], R %.6f [r9_summary_rebuild.json %s];" % (
    ho["held_out_median_chi2_red"], s9r["sparc"]["held_out_median"], S(R1 + "r9_summary_rebuild.json")))
P("     B_RAR (the RAR benchmark's held-out median) P %.6f, R %.6f." % (ho["b_rar"], s9r["sparc"]["b_rar"]))
P("  G3 (median of Delta_g = chi2_red,g(v2) - chi2_red,g(RAR), 95%% bootstrap interval): P median %.5f, [%.5f, %.5f]; R median %.5f, [%.5f, %.5f]." % (
    ho["g3_median_delta"], ho["g3_l95"], ho["g3_u95"], gal["delta_median"], s9r["sparc"]["g3_l95"], s9r["sparc"]["g3_u95"]))
P("  The line (R7.3(e)): 'PASS if U95 <= 0.25 B_RAR; FAIL if L95 > B_RAR; TENSION otherwise.' 0.25 B_RAR = %.4f; U95 %.4f (P) and %.4f (R) are" % (
    0.25 * ho["b_rar"], ho["g3_u95"], s9r["sparc"]["g3_u95"]))
P("  below it: PASS in both. R7.3(e)'s disclosure: the FAIL line is effectively out of v2's reach on design data, a0 being free.")
cr = ho.get("outer_curve_creep", {})
P("  Outer-curve creep (R7.3(f), reported, never deciding):")
for b, v in (cr.get("r_bins") or {}).items():
    P("     P r %-8s n %3d  delta_RAR median %.4f  delta_obs median %.4f  z median %.3f" % (b, v["count"], v["delta_rar"]["median"], v["delta_obs"]["median"], v["z_resid"]["median"]))
P("     P outer quarter (r >= 0.75 r_max), per-galaxy medians of delta_obs: %s" % json.dumps(cr.get("outer_quarter_summary")))
for i, v in enumerate(gal["creep"]):
    P("     R bin %d  n %3d  delta_RAR 16/50/84 %.4f/%.4f/%.4f  delta_obs %.4f/%.4f/%.4f [R7.3_free/galaxies.json %s]" % (
        i, v["n"], v["delta_rar"][0], v["delta_rar"][1], v["delta_rar"][2], v["delta_obs"][0], v["delta_obs"][1], v["delta_obs"][2], S(R1 + "R7.3_free/galaxies.json")))
P("     R outer (r >= 0.75 r_max) median and IQR: %s, %s" % (json.dumps(gal.get("outer")), json.dumps(gal.get("outer_iqr"))))
P("  Sensitivity boxes (R6.5, primary r73_summary): " + "; ".join("%s median R_core %.1f, a0 %.4e, U95 %.4f -> %s" % (
    k, v["medians"]["R_core_kpc"], v["medians"]["a0_ms2"], v["held_out"]["g3_u95"], v["held_out"]["outcome"]) for k, v in r73["fits"].items() if k != "sparc_free"))
P("")
P("3. R7.6 T-e, NGC 1052-DF2 (deciding test (iv))")
P("  M_pred(<2.7 kpc): P %.4e, R %.4e M_sun; M_pred(<3.1 kpc): P %.4e, R %.4e [%s; %s]" % (
    r76["m_pred_2p7"], ter["m_pred_2p7"], r76["m_pred_3p1"], ter["m_pred_3p1"], S(P1 + "results/r76/r76_summary.json"), S(R1 + "R7.6/te.json")))
P("  Lines (spec REV2 §5.4, lines 830-831): PASS if M_pred(<2.7) <= 2.9e8 and M_pred(<3.1) < 3.2e8; FAIL if M_pred(<2.7) > 3.7e8;")
P("  otherwise TENSION. Both pipelines: 6.4-6.5e8 > 3.7e8 -> FAIL, at the free-route SPARC median (R_core %.1f kpc, a0 %.4e)." % (r76["r_core_kpc"], r76["a0_ms2"]))
ad = r76["adopted_aqual_run"]
P("  P checks: R3.5(b) resolution h 0.3 vs 0.15 kpc max rel diff %.2e; R3.5(c) box L 600 vs 1200 %.4f (missed), then 1200 vs 2400 %.2e (met," % (
    r76["r35b_resolution_checks"][0]["max_rel_diff"], r76["r35c_box_checks"][0]["max_rel_diff"], r76["r35c_box_checks"][1]["max_rel_diff"]))
P("     adopted L 1200 kpc, grid %s); Lebedev %d points, pair max rel diff %.2e; AQUAL vs QUMOND rel diff %.4f (R3.5(d)); solve converged in %d" % (
    ad["grid_shape"], ad["lebedev"]["points_used"], ad["lebedev"]["pair_max_rel_diff"], r76["r35d_aqual_vs_qumond_rel_diff"], ad["solve_info"]["nl_iters"]))
P("     nonlinear iterations, rel residual %.1e." % ad["solve_info"]["rel_res"])
P("  R checks [%s]: %s; quadrature upper order %d (Lebedev), changes %s, shortfall %s; mesh %s." % (
    S(R1 + "R7.6/field.json"), "; ".join("test %s trial %d rel %s meets %s" % (c["test"], c["trial"], ["%.2e" % x for x in c["relative"]], c["meets"]) for c in fld["checks"]),
    fld["details"]["quadrature"]["upper_order"], ["%.2e" % x for x in fld["details"]["quadrature"]["changes"]], fld["details"]["quadrature"]["shortfall"],
    {k: v for k, v in fld["details"]["mesh"].items() if k != "nodes"}))
P("     The rebuild's frozen files hold no AQUAL-QUMOND figure for T-e.")
P("")
P("4. R7.7 T-g (deciding test (v))")
P("  chi2_het: P %.4f, R %.6f; p_het: P %.8f, R %.9f; dof 8, 9 retained regions [%s; %s]." % (
    r77["chi2_het"], tgr["chi2_het"], r77["p_het"], tgr["p_het"], S(P1 + "results/r77/r77_summary.json"), S(R1 + "R7.7/tg.json")))
P("  Line: v2 PASS if p_het > 0.00270, else FAIL (the locked scripts/r77_tg.py line 52: outcome = \"PASS\" if p_het > 0.00270 else \"FAIL\").")
P("  WHY r77_summary's detail says \"verdict\": \"FAIL\" (\"p_het = 0.347838 > 0.3173\"): R7.7 runs v1's T6 code of each pipeline's own lineage")
P("  unchanged (R1.4), and that code scores v1's hypothesis, which predicted regional H0 heterogeneity. _ORIGINALS/v1_ropewalk/scripts/")
P("  local_h0_t6.py line 289: 'if n_pix >= 2 and p_het > 0.3173:' then line 290 'verdict = \"FAIL\"' (comment line 284: '1. FAIL: N_pix >= 2")
P("  and p_het > 0.3173 (< 1-sigma heterogeneity)'). v2 predicts no heterogeneity, so its registered outcome reads the same p_het the other")
P("  way: PASS. The rebuild's t6.json carries the same v1 verdict ('FAIL') beside its PASS [%s]. Both v1 words are v1's, not v2's." % S(R1 + "R7.7/t6.json"))
P("")
P("5. R7.5 T-d1 (deciding test (iii), its T4b clause) and T-d2")
P("  k_fail = %d (r82_combined, R8.2) [%s]." % (r75["t4b"]["k_fail"], S(R1 + "R9.1/prior_records/r82_combined_a3.json")))
st, le = r75["t4b"]["strict"], r75["t4b"]["lenient"]
P("  Strict table (P): n_gal %d, n_gas %d, n_unres %d -> %s; row 13 MACS J0025.4-1222, delta_d %.3f arcmin, sigma %.3f, gal." % (
    st["n_gal"], st["n_gas"], st["n_unres"], st["outcome"], st["rows"][0]["delta_d_arcmin"], st["rows"][0]["sigma_diff_arcmin"]))
P("  Lenient table (P): n_gal %d, n_gas %d, n_unres %d -> %s; unresolved: %s [%s]." % (
    le["n_gal"], le["n_gas"], le["n_unres"], le["outcome"], ", ".join(r["cluster_name"] for r in le["rows"] if r["class"] == "unres"), S(P1 + "results/r75/r75_summary.json")))
P("  R: the same assignments row for row (strict row 13 gal; lenient 13 gal, rows 4, 8 and 16 unres) [R7.5_free/maps.json t4b_assignments %s];" % S(R1 + "R7.5_free/maps.json"))
P("     outcomes strict %s, lenient %s, combined %s [%s]." % (tdr["t4b_strict_outcome"], tdr["t4b_lenient_outcome"], tdr["t4b_combined_outcome"], S(R1 + "R7.5_free/td1.json")))
P("  EXPLORATORY kappa-bar ratios (not a test result): P ratio_main null, ratio_sub null; R ratio_main %.4f, ratio_sub %.4f." % (tdr["ratio_main"], tdr["ratio_sub"]))
P("  WHY THE PRIMARY HAS NONE: its R7.5 ran without --run_bullet_aqual, so scripts/r75_clusters_modal.py took the branch at line 300-307,")
P("  'Gregory's Decision (14): real-data Bullet Cluster AQUAL calculations (D1-D9) deferred until v2 passes F1 or F2', writing status")
P("  \"deferred_decision_14\" and null ratios [r75_summary.json bullet_aqual]. Its ACTIVITY_LOG.md (entry 2026-12-01T08:56:44Z, PUSH_primary_76)")
P("  says the same. The rebuild computed the ratios. R11.2 must report this difference: one pipeline deferred an EXPLORATORY")
P("  computation under Decision (14), the other ran it; the deciding T4b clause is identical in both.")
P("  T-d2 and Option A (R7.5(e), reported): R free_A_1.0_5.36 ratios %s; free_B variants (cloud ratio, a0 scale): %s." % (
    ["%.4f" % x for x in maps["free_A_1.0_5.36"]["values"]], "; ".join("%s %s%s" % (k, ["%.4f" % x for x in maps[k]["values"]], (" (hypothetical %s)" % maps[k]["hypothetical"]) if maps[k].get("hypothetical") else "")
    for k in maps if k.startswith("free_B"))))
P("     posterior share above 3 sigma: %s; ratio limits %s. P: none (deferred, as above)." % (maps["posterior_share"].get("above_3sigma"), json.dumps(maps["ratio_limits"])))
P("")
P("6. R7.8 REPORTS (not deciding; Run 2 parts skipped on the kill path)")
P("  P: centroid dates and collapse not run (centroid point null); run2_compilations empty; cloud-ratio swap not run (R7.2 did not run);")
P("     swap outcomes NOT RUN [%s]." % S(P1 + "results/r78/r78_summary.json"))
P("  R: risk context only: %s [%s]." % (json.dumps(rep["risk_context"]), S(R1 + "R7.8/reports.json")))
P("")
P("7. R8 POWER, FALSE-SINK AND RECOVERY (stage A2 fakes, the deciding tests that ran)")
cl = J(R1 + "R9.1/prior_records/r82_combined_a3.json")
P("  Combined pass flags (r82_combined_a3, both pipelines' scoring combined) [%s]:" % S(R1 + "R9.1/prior_records/r82_combined_a3.json"))
P("     (iii) T-d1 T4b: k_fail %d; power pass %s; false-sink pass %s (17 entries each)" % (cl["t4b_k_fail"], cl["t4b_power_pass"], cl["t4b_false_sink_pass"]))
P("     (iv) T-e (DF2): power pass %s | (v) T-g: power %s, false-sink %s | (vi) SPARC: power %s, false-sink %s, recovery %s" % (
    cl["df2_power_pass"], cl["tg_power_pass"], cl["tg_false_sink_pass"], cl["sparc_power_pass"], cl["sparc_false_sink_pass"], cl["sparc_recovery_pass"]))
P("  The numeric rates and recovery counts (R8.6's rates and tables_2x2) are inside the sealed r86_fake_results_sealed_A2_<w>.json.enc")
P("  files (P 85aa4991..., R 71953ef7...). Opening them needs R8.5's private key, which is outside Code's fences; they are not in this")
P("  digest. (ii) evidence and (vii) a0 cross-check: not run on the kill path.")
P("")
P("8. R7.9 POST-KILL DIAGNOSTIC (both pipelines; non-deciding)")
for comp in ("pantheon", "dovekie"):
    c = r79["compilations"][comp]; rr = dn["r79_rebuild_" + comp]
    P("  %s: P ln Z %.3f, sigma %.3f, seeds %s; best chi2 %.4f (min over seeds); pool %d; passing %d (share 0) [%s]" % (
        comp, c["ln_z"], c["sigma_adopted"], [s["seed"] for s in c["seeds"]], min(s["best_chi2"] for s in c["seeds"]), c["shape_check_on_posterior"]["n_pool"],
        c["shape_check_on_posterior"]["n_passing"], S(P1 + "results/r79/r79_summary.json")))
    P("  %s: R ln Z %.3f, sigma %.3f, seeds %s; best chi2 %.4f (-2 max logl over its seed posteriors); pool %d (N_eff %.0f); passing 0 (share 0) [%s; %s]" % (
        comp, pk[comp]["fit"]["ln_z"], pk[comp]["fit"]["sigma_adopted"], [s["seed"] for s in pk[comp]["fit"]["seeds"]], min(v["best_chi2"] for v in rr["seeds"].values()),
        rr["pool_size"], rr["N_eff"], S(R1 + "R7.9/postkill.json"), rr["pool_file"].replace("\\", "/") + "@" + rr["sha12"][:8]))
P("  (R7.9 is not compared under R9.2; the two pipelines' ln Z differ by up to 0.7, larger than their sigmas, reported as found.)")
P("")
P("9. R9 TABLE (r9_verdict.json@60608a55): all seven deciding words identical; every compared number within its R9.2 tolerance;")
for c in verdict["comparisons"]:
    if c["primary"] is None and c["rebuild"] is None:
        continue
    fmt = lambda x: "null" if x is None else "%.6g" % x
    P("  %-14s %-18s P %-12s R %-12s diff %-11s tol %-10s %s" % (c["test"], c["quantity"], fmt(c["primary"]), fmt(c["rebuild"]), fmt(c["diff"]), fmt(c["tolerance"]),
                                                              "EXPLORATORY" if c.get("exploratory") else ("within" if c["within"] else "OUTSIDE")))
with open(os.path.join(G, "ROUND1_RESULTS_DIGEST.txt"), "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
