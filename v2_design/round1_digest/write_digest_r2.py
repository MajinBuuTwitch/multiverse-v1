# ROUND1_RESULTS_DIGEST_r2.txt (PLANNER_PUSH_139 item 1): r1 with section 7 replaced by R8's numeric rates from the
# R8.6 sealed fake-results files opened at R9.1 (r86_opened/, plaintext hashes logged), labelled as R11.2 requires.
import hashlib, json, os
G = r"D:\Multiverse_V2\00_design\r9\digest"; O = r"D:\MULTIVERSE_RELEASE\v2_design\round1_digest\r86_opened"
sha8 = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:8]
r1 = open(os.path.join(G, "ROUND1_RESULTS_DIGEST.txt"), encoding="utf-8").read().split("\n")
i7 = next(i for i, l in enumerate(r1) if l.startswith("7. R8 POWER")); i8 = next(i for i, l in enumerate(r1) if l.startswith("8. R7.9"))
F = {(s, w): os.path.join(O, "r86_fake_results_sealed_%s_%s.json" % (s, w)) for s in ("A2", "A") for w in ("primary", "rebuild")}
D = {k: json.load(open(p, encoding="utf-8")) for k, p in F.items()}
L = []; P = L.append
P("7. R8 POWER, FALSE-SINK AND RECOVERY (opened at R9.1 from R8.6's sealed fake-results files, PLANNER_PUSH_139; plaintexts in")
P("   r86_opened/ beside this digest). Stage A2 is the stage in force (the replacement lock's run; r82_combined_a3 was formed from")
P("   it); stage A, the first lock's run, is given beside it. A rate is the share of R8.2's fakes for that truth (20 per truth, or")
P("   50 where a thresholded rate needs it) on which the test returns the outcome named; completion counts follow each table.")
for s in ("A2", "A"):
    P("  STAGE %s  [P r86_opened/%s@%s; R r86_opened/%s@%s]" % (s, os.path.basename(F[(s, "primary")]), sha8(F[(s, "primary")]),
                                                         os.path.basename(F[(s, "rebuild")]), sha8(F[(s, "rebuild")])))
    rp, rr = D[(s, "primary")]["summary"], D[(s, "rebuild")]["summary"]
    f = lambda x: "null" if x is None else ("%.2f" % x)
    P("   (iii) T-d1 T4b clause, by k (R8.2: false-sink = share of v2-true fakes on which v2 returns FAIL, must be <= 10%; power = share\n         of rival-true fakes on which v2 returns FAIL, must be >= 80%):")
    P("         k:          " + " ".join("%5d" % k for k in range(1, 18)))
    for lab, r in (("P", rp), ("R", rr)):
        P("     %s power       " % lab + " ".join("%5s" % f(r["rates"]["t4b_power_k%d" % k]) for k in range(1, 18)))
        P("     %s false-sink  " % lab + " ".join("%5s" % f(r["rates"]["t4b_false_sink_k%d" % k]) for k in range(1, 18)))
    P("     k_fail = 1 (r82_combined_a3): at k = 1 power %s (P) / %s (R), false-sink %s / %s." % (
        f(rp["rates"]["t4b_power_k1"]), f(rr["rates"]["t4b_power_k1"]), f(rp["rates"]["t4b_false_sink_k1"]), f(rr["rates"]["t4b_false_sink_k1"])))
    P("   (iv) T-e (DF2): power %s (P) / %s (R) (R8.2: the share of fakes drawn about the measured value on which the rival returns FAIL;\n        the false-sink rate is analytic for this upper-bound rule)." % (f(rp["rates"]["df2_power"]), f(rr["rates"]["df2_power"])))
    P("   (v) T-g (count-based rule): false-sink %s / %s; power on rival truth h3 %s / %s, h2 %s / %s (share of rival-true fakes on which v2 returns FAIL)." % (f(rp["rates"]["tg_false_sink"]), f(rr["rates"]["tg_false_sink"]),
        f(rp["rates"]["tg_power_h3"]), f(rr["rates"]["tg_power_h3"]), f(rp["rates"]["tg_power_h2"]), f(rr["rates"]["tg_power_h2"])))
    P("   (vi) SPARC / G3: false-sink %s / %s; G3's power %s / %s, A MIRROR RATE (R8.2(vi); R11.2): the share of v2-true fakes on which the\n        RIVAL returns FAIL; it measures whether G3 rejects the rival, not whether G3 could sink v2. At R_core = 10 kpc:" % (
        f(rp["rates"]["sparc_false_sink"]), f(rr["rates"]["sparc_false_sink"]), f(rp["rates"]["sparc_power"]), f(rr["rates"]["sparc_power"])))
    P("        false-sink %s / %s, power %s / %s; at R_core = 1000 kpc: false-sink %s / %s, power %s / %s." % (
        f(rp["rates"]["sparc_rcore10_false_sink"]), f(rr["rates"]["sparc_rcore10_false_sink"]), f(rp["rates"]["sparc_rcore10_power"]), f(rr["rates"]["sparc_rcore10_power"]),
        f(rp["rates"]["sparc_rcore1000_false_sink"]), f(rr["rates"]["sparc_rcore1000_false_sink"]), f(rp["rates"]["sparc_rcore1000_power"]), f(rr["rates"]["sparc_rcore1000_power"])))
    P("   tables_2x2 (share of each cell's fakes on which the model scored returns FAIL): P %s; R %s." % (json.dumps(rp["tables_2x2"]), json.dumps(rr["tables_2x2"])))
    P("   RAR-true outcomes on row 9 (counts): P %s; R %s." % (json.dumps(rp["rar_true_outcomes"]), json.dumps(rr["rar_true_outcomes"])))
    for lab, r in (("P", rp), ("R", rr)):
        cc = r["coverage_counts"]
        P("   recovery (coverage; n inside the 20- and 50-fake intervals; None = not recorded by that pipeline) %s: %s" % (lab, "; ".join("%s inside 20/50 %s/%s of %s attempted, %s completed, %s" % (
            k, v["n_inside_20"], v["n_inside_50"], v["attempted"], v["completed"], v["status"]) for k, v in cc.items())))
        rf = r["r_factors"]
        P("   R8.4(c) r factors %s: %s" % (lab, "; ".join("%s %s (%s/%s completed)" % (k, "null" if v["value"] is None else "%.4f" % v["value"], v["completed"], v["attempted"]) for k, v in rf.items())))
    miss = {lab: sum(1 for v in r["completion_counts"].values() if v.get("missing")) for lab, r in (("P", rp), ("R", rr))}
    P("   completion: rates with any missing fake: P %d of %d, R %d of %d; stage B fields (ln_b, lcdm_projection) null, as the stage requires." % (
        miss["P"], len(rp["completion_counts"]), miss["R"], len(rr["completion_counts"])))
P("   (ii) evidence and (vii) a0 cross-check: stage B; not run on the kill path (R7.2 did not run), so no rates are formed for them.")
P("")
hdr = r1[:i7]
hdr[0] = hdr[0] + " · REVISION r2 (PLANNER_PUSH_139: section 7 from the R9.1 opening)"
out = "\n".join(hdr + L + r1[i8:])
with open(os.path.join(G, "ROUND1_RESULTS_DIGEST_r2.txt"), "x", encoding="utf-8", newline="\n") as fh:
    fh.write(out)
print("\n".join(L))
