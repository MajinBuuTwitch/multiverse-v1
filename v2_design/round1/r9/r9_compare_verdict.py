# R9.2-R9.3(b) / R11.1 ROUND 1 COMPARISON AND VERDICT (R0.2's list), Primary Multiverse Code's script.
# Reads both pipelines' r9_summary_<w>.json (each checked against the hash its reply reported) and
# r71a_stamped.json (for the stamped option alone), optionally the decrypted R8.4(c) factors (R7.4) and Code's
# record of confirmed R9.3(a) departures. Applies R9.2's agreement tolerances, R9.3(b)'s split rule and R11.1's
# master rule, flags "convention-sensitive" (R11.1 WORDING), and applies R7.4's r-scaled sigma_comb (reported
# beside, never deciding). Writes r9_verdict<suffix>.json and .txt (open(..., "x"): never overwrites) and
# prints names, outcomes and hashes. It runs no fit and reads nothing but the files named on its command line.
#
# Usage:
#   r9_compare_verdict.py --primary P SHA --rebuild P SHA --stamped P SHA [--rfactors P SHA] [--departures P SHA]
#                         --out DIR [--suffix S]
# --rfactors: JSON {"primary": {...}, "rebuild": {...}}, each with r_fit, r_pred_pantheon, r_pred_dovekie in the
#   shape of r86's r_factors entries {value, attempted, completed, missing, conditional} (from the decrypted
#   sealed files at R9.1; r9_summary does not carry them).
# --departures: JSON {"departures": [{"error_no": str, "pipeline": "primary"|"rebuild", "tests": [test keys],
#   "note": str}]}: Code's own record of the departures confirmed under R9.3(a); the reach (a judgement settled
#   by the planners and the cold reader, R9.3(a)) is already decided there, one entry per affected pipeline.
import argparse, hashlib, json, math, os, sys

COMPS = ("pantheon", "dovekie")
TESTS = (("shape_check", "(i)"), ("evidence", "(ii)"), ("td1", "(iii)"), ("te", "(iv)"), ("tg", "(v)"),
         ("sparc", "(vi)"), ("a0_crosscheck", "(vii)"))
NUM = dict(TESTS)
WORDS = {"PASS", "AGREE", "TENSION", "INCONCLUSIVE", "FAIL", "EXPLORATORY", "NOT COMPUTED", "NOT RUN"}
FAVOUR = {"PASS": 0, "AGREE": 0, "INCONCLUSIVE": 1, "TENSION": 2}   # R9.3(b): PASS or AGREE, INCONCLUSIVE, TENSION
TOP_KEYS = {"outcomes", "evidence", "r64_trigger", "sparc", "a0_crosscheck", "td1", "te", "tg",
            "sensitivity_outcomes"}
STAMP_KEYS = {"outcome", "stamped_option", "centroid_point", "other_options"}
SENS_EXCLUDED = {"NOT RUN", "NOT COMPUTED", "EXPLORATORY"}           # R11.1: raise no convention flag
BOXES_EV = ("gamma_u_half", "gamma_u_double", "omega_coh_half", "omega_coh_double", "omega_tinit_half",
            "omega_tinit_double")
BOXES_SP = ("rcore_half", "rcore_double", "a0_half", "a0_double")
sha = lambda b: hashlib.sha256(b).hexdigest()


class Stop(Exception):
    pass


def isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def g(d, *path):
    for p in path:
        if not isinstance(d, dict) or p not in d:
            return None
        d = d[p]
    return d


def mean_abs(a, b):
    return (abs(a) + abs(b)) / 2.0


# ---------------------------------------------------------------- R9.3(b) combination of two words
def combine_words(a, b, anomalies, label):
    for w in (a, b):
        if w not in WORDS:
            raise Stop("%s: outcome word %r is not one of R9.1a's words" % (label, w))
    if "EXPLORATORY" in (a, b):
        # R8.3: a test is EXPLORATORY if either pipeline's rates fail, so both are sent the same word.
        if a != b:
            anomalies.append("%s: one pipeline says EXPLORATORY and the other %s; taken as EXPLORATORY "
                             "(R8.3 combining), check the pre-lock record" % (label, b if a == "EXPLORATORY" else a))
        return "EXPLORATORY", "exploratory"
    if "FAIL" in (a, b):                                   # (b): one FAIL counts as FAIL, NOT COMPUTED beside it too
        return "FAIL", ("identical" if a == b else "split_with_fail")
    if "NOT COMPUTED" in (a, b):                           # (b): either NOT COMPUTED and neither FAIL
        return "NOT COMPUTED", ("identical" if a == b else "split_with_not_computed")
    if "NOT RUN" in (a, b):
        if a == b:
            return "NOT RUN", "identical"
        anomalies.append("%s: one pipeline NOT RUN and the other %s; taken as NOT COMPUTED" % (label, a if b == "NOT RUN" else b))
        return "NOT COMPUTED", "split_with_not_run"
    if a == b:
        return a, "identical"
    if FAVOUR[a] == FAVOUR[b]:
        anomalies.append("%s: %s against %s (same rank); kept %s" % (label, a, b, a))
        return a, "split_nonfail"
    return (a if FAVOUR[a] > FAVOUR[b] else b), "split_nonfail"   # the less favourable of the two


def r92_agree(kind):
    # R9.2 last verdict line: identical, or a split between two non-FAIL outcomes, neither NOT COMPUTED.
    return kind in ("identical", "split_nonfail", "exploratory")


# ---------------------------------------------------------------- input checks
def check_summary(w, s):
    if not isinstance(s, dict) or set(s) != TOP_KEYS:
        raise Stop("%s: r9_summary keys differ from R9.1a's: missing %s, unregistered %s"
                   % (w, sorted(TOP_KEYS - set(s)) if isinstance(s, dict) else "all",
                      sorted(set(s) - TOP_KEYS) if isinstance(s, dict) else "all"))
    o = s["outcomes"]
    if not isinstance(o, dict) or set(o) != set(NUM):
        raise Stop("%s: outcomes keys differ from R9.1a's" % w)
    for k, v in o.items():
        if v not in WORDS:
            raise Stop("%s: outcomes.%s = %r is not an R9.1a word" % (w, k, v))


def check_stamped(st):
    if not isinstance(st, dict) or set(st) != STAMP_KEYS:
        raise Stop("r71a_stamped.json keys differ from R9.1a's")
    if st["outcome"] not in ("viable", "kill", "split", "not_computed"):
        raise Stop("r71a_stamped outcome %r" % (st["outcome"],))
    if st["outcome"] == "viable":
        if st["stamped_option"] not in (1, 2, 3) or not isinstance(st["other_options"], list) \
                or st["stamped_option"] in st["other_options"] or not all(o in (1, 2, 3) for o in st["other_options"]):
            raise Stop("r71a_stamped: a viable outcome needs a stamped option and other_options (1, 2, 3)")
    elif st["stamped_option"] is not None or st["centroid_point"] is not None or st["other_options"] != []:
        raise Stop("r71a_stamped: on kill, split and not_computed, option and point are null and the list empty")


# ---------------------------------------------------------------- R9.2 comparisons
class Rows:
    def __init__(self):
        self.rows = []

    def add(self, test, qty, a, b, tol, exploratory=False, note=""):
        ok = isnum(a) and isnum(b) and isnum(tol)
        within = None if not ok else (abs(a - b) <= tol)
        self.rows.append({"test": test, "quantity": qty, "primary": a, "rebuild": b,
                          "diff": (a - b) if ok else None, "tolerance": tol if isnum(tol) else None,
                          "within": within, "exploratory": exploratory, "note": note})


def opt_list(st):
    return ([st["stamped_option"]] + list(st["other_options"])) if st["outcome"] == "viable" else []


def compare_numbers(S, st, anomalies):
    P, B = S["primary"], S["rebuild"]
    R = Rows()
    opts = opt_list(st)
    # ln Z and ln B(v2 vs LCDM): within the quadrature sum of the adopted uncertainties and at most 0.5 (R9.2).
    for comp in COMPS:
        for m in ["lcdm", "cpl", "ccbh"] + ["v2_run2_opt%d" % k for k in opts]:
            a, b = g(P, "evidence", comp, m), g(B, "evidence", comp, m)
            if isinstance(a, dict) and isinstance(b, dict) and a.get("status") == "computed" == b.get("status") \
                    and isnum(a.get("sigma_adopted")) and isnum(b.get("sigma_adopted")):
                quad = math.hypot(a["sigma_adopted"], b["sigma_adopted"])
                R.add("evidence", "ln_z %s %s" % (comp, m), a.get("ln_z"), b.get("ln_z"), min(quad, 0.5),
                      note="tolerance = min(quadrature sum, 0.5)")
            else:
                R.add("evidence", "ln_z %s %s" % (comp, m), None, None, None, note="not computed in a pipeline or absent")
        for k in opts:
            a, b = g(P, "evidence", comp, "ln_b_opt%d" % k), g(B, "evidence", comp, "ln_b_opt%d" % k)
            if not (isinstance(a, dict) and isinstance(b, dict)):
                R.add("evidence", "ln_b %s opt%d" % (comp, k), None, None, None, note="absent")
                continue
            sig = []
            for w, s_, e in (("primary", P, a), ("rebuild", B, b)):
                v2 = g(s_, "evidence", comp, "v2_run2_opt%d" % k, "sigma_adopted")
                lc = g(s_, "evidence", comp, "lcdm", "sigma_adopted")
                if isnum(v2) and isnum(lc):
                    sg = math.hypot(v2, lc)
                    if isnum(e.get("sigma_ln_b")) and abs(sg - e["sigma_ln_b"]) > 1e-6 * max(1.0, sg):
                        anomalies.append("%s: sigma_ln_b %s opt%d differs from sqrt(sigma_v2^2 + sigma_lcdm^2)" % (w, comp, k))
                else:
                    sg = e.get("sigma_ln_b")
                sig.append(sg)
            tol = min(math.hypot(sig[0], sig[1]), 0.5) if isnum(sig[0]) and isnum(sig[1]) else None
            R.add("evidence", "ln_b %s opt%d" % (comp, k), a.get("ln_b"), b.get("ln_b"), tol,
                  note="tolerance = min(quadrature sum of adopted ln B uncertainties, 0.5)")
    # SPARC: held-out medians within 0.05; the G3 interval ends within 0.05 B_RAR.
    pa, pb = g(P, "sparc"), g(B, "sparc")
    if isinstance(pa, dict) and isinstance(pb, dict) and pa.get("status") == "computed" == pb.get("status"):
        R.add("sparc", "held_out_median", pa.get("held_out_median"), pb.get("held_out_median"), 0.05)
        ba, bb = pa.get("b_rar"), pb.get("b_rar")
        if isnum(ba) and isnum(bb):
            if abs(ba - bb) > 1e-9 * max(1.0, abs(ba)):
                anomalies.append("sparc.b_rar differs between the pipelines (it is stamped once, R4.5); used the mean")
            br = (ba + bb) / 2.0
            R.add("sparc", "g3_l95", pa.get("g3_l95"), pb.get("g3_l95"), 0.05 * br, note="tolerance = 0.05 x B_RAR")
            R.add("sparc", "g3_u95", pa.get("g3_u95"), pb.get("g3_u95"), 0.05 * br, note="tolerance = 0.05 x B_RAR")
        else:
            R.add("sparc", "g3 interval ends", None, None, None, note="b_rar absent")
    else:
        R.add("sparc", "sparc", None, None, None, note="not computed in a pipeline")
    # a0 cross-check: Delta within 0.2 x the smaller sigma_comb.
    for comp in COMPS:
        for k in opts:
            key = "%s_opt%d" % (comp, k)
            a, b = g(P, "a0_crosscheck", key), g(B, "a0_crosscheck", key)
            if isinstance(a, dict) and isinstance(b, dict) and a.get("status") == "computed" == b.get("status") \
                    and isnum(a.get("sigma_comb")) and isnum(b.get("sigma_comb")):
                for w, e in (("primary", a), ("rebuild", b)):
                    if isnum(e.get("sigma_pred")) and isnum(e.get("sigma_fit")) and \
                            abs(math.hypot(e["sigma_pred"], e["sigma_fit"]) - e["sigma_comb"]) > 1e-6 * max(1.0, e["sigma_comb"]):
                        anomalies.append("%s: a0 %s sigma_comb is not sqrt(sigma_pred^2 + sigma_fit^2)" % (w, key))
                R.add("a0_crosscheck", "delta %s" % key, a.get("delta"), b.get("delta"),
                      0.2 * min(a["sigma_comb"], b["sigma_comb"]), note="tolerance = 0.2 x smaller sigma_comb")
            else:
                R.add("a0_crosscheck", "delta %s" % key, None, None, None, note="not computed in a pipeline or absent")
    # T-d1 ratios (EXPLORATORY: reported, never a split): within 2% or 0.01, whichever is larger.
    ta, tb = g(P, "td1"), g(B, "td1")
    for q in ("ratio_main", "ratio_sub"):
        a, b = (ta or {}).get(q), (tb or {}).get(q)
        tol = max(0.02 * mean_abs(a, b), 0.01) if isnum(a) and isnum(b) else None
        R.add("td1", q, a, b, tol, exploratory=True,
              note="EXPLORATORY: not a test result; tolerance = max(2% of mean |ratio|, 0.01)")
    # T-e predicted masses within 2%.
    ea, eb = g(P, "te"), g(B, "te")
    for q in ("m_pred_2p7", "m_pred_3p1"):
        a, b = (ea or {}).get(q), (eb or {}).get(q)
        tol = 0.02 * mean_abs(a, b) if isnum(a) and isnum(b) else None
        R.add("te", q, a, b, tol, note="tolerance = 2% of mean |mass|")
    # T-g: chi2_het within 0.05; p within 0.01, or within 5% of itself when p < 0.02.
    ga, gb = g(P, "tg"), g(B, "tg")
    R.add("tg", "chi2_het", (ga or {}).get("chi2_het"), (gb or {}).get("chi2_het"), 0.05)
    pa_, pb_ = (ga or {}).get("p_het"), (gb or {}).get("p_het")
    if isnum(pa_) and isnum(pb_):
        low = min(pa_, pb_)
        tol = 0.05 * low if low < 0.02 else 0.01
    else:
        tol = None
    R.add("tg", "p_het", pa_, pb_, tol, note="tolerance = 0.01, or 5% of the smaller p when either p < 0.02")
    return R.rows


# ---------------------------------------------------------------- R11.1 convention-sensitive flags
def convention_flags(S, st):
    flags = []
    if st["outcome"] != "viable":
        return flags
    k = st["stamped_option"]
    for w, s in S.items():
        so = s["sensitivity_outcomes"]
        reg = s["outcomes"]

        def reg_ev(comp):
            return g(s, "evidence", comp, "ln_b_opt%d" % k, "outcome")

        def reg_a0(comp):
            return g(s, "a0_crosscheck", "%s_opt%d" % (comp, k), "outcome")

        pairs = []   # (test, run, sensitivity word, registered word, option named?)
        for comp in COMPS:
            for box in BOXES_EV:
                e = g(so, "ev_%s_%s" % (comp, box))
                if isinstance(e, dict):
                    pairs.append(("evidence", "ev_%s_%s" % (comp, box), e.get("evidence"), reg_ev(comp), True))
                    pairs.append(("a0_crosscheck", "ev_%s_%s" % (comp, box), e.get("a0_crosscheck"), reg_a0(comp), True))
        for box in BOXES_SP:
            e = g(so, "sparc_%s" % box)
            if isinstance(e, dict):
                pairs.append(("sparc", "sparc_%s" % box, e.get("sparc"), reg["sparc"], False))
                for comp in COMPS:
                    pairs.append(("a0_crosscheck", "sparc_%s" % box, e.get("a0_%s" % comp), reg_a0(comp), True))
        for comp in COMPS:
            e = g(so, "swap_%s" % comp)
            if isinstance(e, dict):
                pairs.append(("sparc", "swap_%s" % comp, e.get("sparc"), reg["sparc"], True))
                pairs.append(("te", "swap_%s" % comp, e.get("te"), reg["te"], True))
                pairs.append(("a0_crosscheck", "swap_%s" % comp, e.get("a0_crosscheck"), reg_a0(comp), True))
        for test, run, sw, rw, named in pairs:
            if sw is None or rw is None or sw in SENS_EXCLUDED or rw in SENS_EXCLUDED:
                continue
            if sw != rw:
                flags.append({"pipeline": w, "test": test, "run": run, "sensitivity_word": sw,
                              "registered_word": rw, "stamped_option": k if named else None})
    return flags


# ---------------------------------------------------------------- R7.4 r-scaled sigma_comb
def usable(f):
    return isinstance(f, dict) and isnum(f.get("value"))


def is_cond(f):
    return bool(f.get("conditional")) or (isnum(f.get("missing")) and f.get("missing") > 0)


def d10_word(delta, sigma):
    a = abs(delta)
    return "AGREE" if a <= 2 * sigma else ("FAIL" if a > 3 * sigma else "TENSION")


def apply_r74(S, st, rf):
    if rf is None:
        return {"status": "NOT SUPPLIED: R8.4(c)'s r_pred and r_fit are in the sealed r86 files, not in r9_summary"}
    if st["outcome"] != "viable":
        return {"status": "NOT APPLICABLE: no stamped option (a0 cross-check not run or not computed)"}
    out = {"status": "applied", "rows": []}
    # each R8.4(c) factor is the larger of the two pipelines' (R8.4(c); COMBINING)
    for comp in COMPS:
        fk = "r_pred_" + comp
        fa, fb = rf["primary"].get(fk), rf["rebuild"].get(fk)
        ra, rb = rf["primary"].get("r_fit"), rf["rebuild"].get("r_fit")
        nc = not (usable(fa) and usable(fb) and usable(ra) and usable(rb))
        cond = (usable(fa) and is_cond(fa)) or (usable(fb) and is_cond(fb))
        comb_pred = max(fa["value"], fb["value"]) if not nc else None
        comb_fit = max(ra["value"], rb["value"]) if not nc else None
        for k in opt_list(st):                      # the stamped option's factors on every option (R7.4)
            key = "%s_opt%d" % (comp, k)
            row = {"key": key, "label": ("NOT COMPUTED" if nc else ("conditional on completion" if cond else "registered")),
                   "by_pipeline": {}}
            for w, fp, fr in (("primary", fa, ra), ("rebuild", fb, rb)):
                a0 = g(S[w], "a0_crosscheck", key)
                if not (isinstance(a0, dict) and all(isnum(a0.get(x)) for x in ("delta", "sigma_pred", "sigma_fit"))):
                    row["by_pipeline"][w] = "a0 not computed"
                    continue
                if nc:
                    row["by_pipeline"][w] = "NOT COMPUTED"
                    continue
                res = {}
                for name, rp_, rf_ in (("own", fp["value"], fr["value"]), ("combined", comb_pred, comb_fit)):
                    sc = math.hypot(max(1.0, rp_) * a0["sigma_pred"], max(1.0, rf_) * a0["sigma_fit"])
                    res[name] = {"r_pred": rp_, "r_fit": rf_, "sigma_comb_scaled": sc,
                                 "outcome_would_give": d10_word(a0["delta"], sc)}
                row["by_pipeline"][w] = res
            out["rows"].append(row)
    return out


# ---------------------------------------------------------------- the verdict
def run(S, stamped, rfactors=None, departures=None):
    """S: {"primary": r9_summary, "rebuild": r9_summary}. Returns the result dict (nothing is written)."""
    anomalies = []
    for w in ("primary", "rebuild"):
        check_summary(w, S[w])
    check_stamped(stamped)
    sout = stamped["outcome"]
    shape_word = {"viable": "PASS", "kill": "FAIL", "split": "FAIL", "not_computed": "NOT COMPUTED"}[sout]
    nonrun = {"viable": None, "kill": "NOT RUN", "split": "NOT RUN", "not_computed": "NOT COMPUTED"}[sout]
    raw = {}
    for w in S:
        r = dict(S[w]["outcomes"])
        if r["shape_check"] != shape_word:
            anomalies.append("%s: outcomes.shape_check %s differs from r71a_stamped's %s; the stamped word is used"
                             % (w, r["shape_check"], shape_word))
            r["shape_check"] = shape_word
        if nonrun and r["evidence"] != nonrun:
            anomalies.append("%s: evidence is %s; R9.1a gives %s on a stamped %s" % (w, r["evidence"], nonrun, sout))
        if nonrun and r["a0_crosscheck"] != nonrun:
            anomalies.append("%s: a0_crosscheck is %s; R9.1a gives %s on a stamped %s" % (w, r["a0_crosscheck"], nonrun, sout))
        raw[w] = r
    # consistency of the least-favourable-option rule (R7.1a, R7.4): the pipeline's word should be the worst per option
    if sout == "viable":
        for w, s in S.items():
            for test, getter, order in (
                    ("evidence", lambda c, k: g(s, "evidence", c, "ln_b_opt%d" % k, "outcome"),
                     ["PASS", "INCONCLUSIVE", "TENSION", "FAIL"]),
                    ("a0_crosscheck", lambda c, k: g(s, "a0_crosscheck", "%s_opt%d" % (c, k), "outcome"),
                     ["AGREE", "TENSION", "FAIL"])):
                ws = [getter(c, k) for c in COMPS for k in opt_list(stamped)]
                if all(x in order for x in ws) and raw[w][test] in order:
                    worst = max(ws, key=order.index)
                    if worst != raw[w][test]:
                        anomalies.append("%s: outcomes.%s is %s but the least favourable option/compilation word is %s"
                                         % (w, test, raw[w][test], worst))
    # R9.3(a): departures confirmed -> every product in the reach is NOT COMPUTED in that pipeline
    eff = {w: dict(raw[w]) for w in raw}
    applied = []
    for d in (departures or {}).get("departures", []):
        if d.get("pipeline") not in eff:
            raise Stop("departure %s: pipeline must be primary or rebuild" % d.get("error_no"))
        for t in d.get("tests", []):
            if t not in NUM:
                raise Stop("departure %s: unknown test %r" % (d.get("error_no"), t))
            if eff[d["pipeline"]][t] != "NOT RUN":
                eff[d["pipeline"]][t] = "NOT COMPUTED"
            applied.append({"error_no": d.get("error_no"), "pipeline": d["pipeline"], "test": t})
    tests, items = {}, []
    for t, num in TESTS:
        rcomb, rkind = combine_words(raw["primary"][t], raw["rebuild"][t], [], t)   # before (a): which items exist
        comb, kind = combine_words(eff["primary"][t], eff["rebuild"][t], anomalies, t)
        if comb == "NOT RUN" and shape_word != "FAIL":
            anomalies.append("%s: NOT RUN in both pipelines without a stamped kill or split; taken as NOT COMPUTED" % t)
            comb, kind = "NOT COMPUTED", "not_run_unexpected"
        is_item = (rcomb != "EXPLORATORY" and rcomb != "NOT RUN" and
                   (raw["primary"][t] != raw["rebuild"][t] or "NOT COMPUTED" in (raw["primary"][t], raw["rebuild"][t])))
        if is_item:
            items.append(t)
        tests[t] = {"number": num, "primary": eff["primary"][t], "rebuild": eff["rebuild"][t],
                    "primary_as_reported": raw["primary"][t], "rebuild_as_reported": raw["rebuild"][t],
                    "combined": comb, "kind": kind, "r92_verdicts_agree": r92_agree(kind),
                    "deciding": comb not in ("EXPLORATORY", "NOT RUN"), "r93a_item": is_item,
                    "convention_sensitive": []}
    rows = compare_numbers(S, stamped, anomalies)
    misses = []
    for r in rows:
        if r["within"] is False:
            tt = tests[r["test"]]
            misses.append(dict(r, verdicts_agree=tt["r92_verdicts_agree"],
                               consequence=("reported only (EXPLORATORY)" if r["exploratory"] else
                                            ("reported with both values; never sinks v2" if tt["r92_verdicts_agree"]
                                             else "verdicts differ: handled under R9.3"))))
    flags = convention_flags(S, stamped)
    for fl in flags:
        tests[fl["test"]]["convention_sensitive"].append(fl)
    # master rule (R11.1): FAIL sinks; else any NOT COMPUTED -> NOT COMPLETED; else survived
    deciding = [t for t, _ in TESTS if tests[t]["deciding"]]
    fails = [t for t in deciding if tests[t]["combined"] == "FAIL"]
    ncs = [t for t in deciding if tests[t]["combined"] == "NOT COMPUTED"]
    verdict = "sunk" if fails else ("not_completed" if ncs else "survived")
    names = lambda ts: ", ".join("%s %s" % (NUM[t], t) for t in ts)
    sens = sorted({"%s %s (%s%s)" % (NUM[f["test"]], f["run"], f["pipeline"],
                                      ", stamped option %d" % f["stamped_option"] if f["stamped_option"] else "")
                   for f in flags})
    if verdict == "sunk":
        sentence = "Round 1 sunk by the registered test: FAIL on %s." % names(fails)
    elif verdict == "not_completed":
        sentence = ("Round 1 not completed: v2 has neither survived nor sunk; NOT COMPUTED: %s." % names(ncs))
    else:
        sentence = "Round 1 survived the registered test."
    if sens:
        sentence = sentence[:-1] + "; convention-sensitive: " + "; ".join(sens) + "."
    for t, _ in TESTS:
        d = tests[t]
        d["headline"] = "%s %s: %s (primary %s, rebuild %s)" % (d["number"], t, d["combined"], d["primary"], d["rebuild"])
        if d["convention_sensitive"]:
            d["headline"] += "; convention-sensitive: " + "; ".join(
                "run %s%s (%s)" % (f["run"], ", stamped option %d" % f["stamped_option"] if f["stamped_option"] else "", f["pipeline"])
                for f in d["convention_sensitive"])
    r74 = apply_r74(S, stamped, rfactors)
    # R11.2: T-d1's kappa-bar ratios are labelled, never in a verdict sentence
    exploratory = {w: {"ratio_main": g(S[w], "td1", "ratio_main"), "ratio_sub": g(S[w], "td1", "ratio_sub"),
                       "label": "EXPLORATORY: not a test result"} for w in S}
    return {"stamped_outcome": sout, "stamped_option": stamped["stamped_option"],
            "other_options": stamped["other_options"], "tests": tests, "r93a_items": items,
            "departures_applied": applied, "comparisons": rows, "numeric_misses": misses,
            "convention_sensitive_flags": flags, "r74_scaled_sigma_comb": r74,
            "td1_ratios_exploratory": exploratory,
            "master": {"verdict": verdict, "sentence": sentence, "fail_tests": fails, "not_computed_tests": ncs},
            "anomalies": anomalies}


def text_report(res):
    L = ["ROUND 1 COMPARISON AND VERDICT (R9.2, R9.3(b), R11.1)", "", res["master"]["sentence"], "",
         "stamped outcome: %s, option %s, other options %s" % (res["stamped_outcome"], res["stamped_option"], res["other_options"]), ""]
    for t, _ in TESTS:
        d = res["tests"][t]
        L.append(d["headline"] + ("  [verdicts agree under R9.2: %s]" % d["r92_verdicts_agree"]) +
                 ("  [R9.3(a) item]" if d["r93a_item"] else ""))
    L += ["", "R9.3(a) items (words differ or NOT COMPUTED before any departure): %s" % (res["r93a_items"] or "none")]
    L += ["departures applied: %s" % (res["departures_applied"] or "none"), "", "NUMBERS OUTSIDE R9.2 TOLERANCE:"]
    for m in res["numeric_misses"]:
        L.append("  %s %s: primary %r, rebuild %r, tolerance %r; %s" % (m["test"], m["quantity"], m["primary"], m["rebuild"],
                                                                      m["tolerance"], m["consequence"]))
    if not res["numeric_misses"]:
        L.append("  none")
    L += ["", "T-d1 kappa-bar ratios (EXPLORATORY: not a test result): " + json.dumps(res["td1_ratios_exploratory"]), "",
          "R7.4 r-scaled sigma_comb (reported beside, never deciding): " + json.dumps(res["r74_scaled_sigma_comb"]), "",
          "ANOMALIES (%d): %s" % (len(res["anomalies"]), "; ".join(res["anomalies"]) or "none")]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- files
def load_checked(path, h, what):
    with open(path, "rb") as f:
        b = f.read()
    if sha(b) != h:
        raise Stop("%s differs from the hash its reply reported" % what)
    return json.loads(b.decode("utf-8"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    for n in ("primary", "rebuild", "stamped", "rfactors", "departures"):
        ap.add_argument("--" + n, nargs=2, metavar=("PATH", "SHA256"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--suffix", default="")
    a = ap.parse_args(argv)
    try:
        if not (a.primary and a.rebuild and a.stamped):
            raise Stop("--primary, --rebuild and --stamped are required")
        S = {"primary": load_checked(*a.primary, "primary r9_summary"), "rebuild": load_checked(*a.rebuild, "rebuild r9_summary")}
        st = load_checked(*a.stamped, "r71a_stamped.json")
        rf = load_checked(*a.rfactors, "r-factors file") if a.rfactors else None
        dp = load_checked(*a.departures, "departures file") if a.departures else None
        if rf is not None and not (isinstance(rf, dict) and set(rf) == {"primary", "rebuild"}):
            raise Stop("r-factors file needs exactly the keys primary and rebuild")
        res = run(S, st, rf, dp)
    except Stop as e:
        sys.exit("STOP: %s" % e)
    os.makedirs(a.out, exist_ok=True)
    jtext = json.dumps(res, indent=2) + "\n"
    ttext = text_report(res)
    for name, text in (("r9_verdict%s.json" % a.suffix, jtext), ("r9_verdict%s.txt" % a.suffix, ttext)):
        with open(os.path.join(a.out, name), "x", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("%s | %d B | %s" % (name, len(text.encode()), sha(text.encode())))
    for t, _ in TESTS:
        print(res["tests"][t]["headline"])
    print("R9.3(a) items:", res["r93a_items"] or "none")
    print("numbers outside tolerance:", len(res["numeric_misses"]), "| convention flags:", len(res["convention_sensitive_flags"]),
          "| anomalies:", len(res["anomalies"]))
    print(res["master"]["sentence"])


if __name__ == "__main__":
    main()
