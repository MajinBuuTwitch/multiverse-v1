# PAPER_FACTS_r1.txt (PLANNER_PUSH_141): bookkeeping over frozen and stamped files; each figure with [file@first 8 hex of
# its SHA-256]. No new computation of any model quantity.
import hashlib, json, os
G = r"D:\Multiverse_V2\00_design\r9\digest"; A = r"D:\MULTIVERSE_RELEASE\v2_design"
LOG = r"I:\My Drive\MULTIVERSE_REPORTS\V2_MODEL\STAGING_PREP\code_reports\STATUS_LOG.txt"
FRZ = r"I:\My Drive\MULTIVERSE_REPORTS\V2_MODEL\STAGING_PREP\round1_freezes"
def s8(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:8]
def ref(p, label=None):
    return "[%s@%s]" % (label or os.path.basename(p), s8(p))
v3 = json.load(open(os.path.join(G, "r71_v3only.json"), encoding="utf-8"))
L = []; P = L.append
P("PAPER_FACTS_r1 · MULTIVERSE v2 Round 1 · for paper draft r1 · Primary Multiverse Code · 2026-12-03 (PLANNER_PUSH_141)")
P("Each figure carries [file@first 8 hex of its SHA-256]. Bookkeeping only: counts over frozen CSVs, stamp proofs, logs.")
P("")
P("1. V3-ONLY NODES IN THE R7.1 GRIDS (Argon 954 R1: did the kill come from V3's scan ceiling?)")
P("   Solvable = pass_solv_kappa, pass_solv_E2 and pass_solv_conv all 1. 'Only X' = fails X and passes every other V condition.")
P("   counted by r71_v3only.py over each pipeline's frozen grid CSV [r71_v3only.json@%s]; the two pipelines are identical in every count." % s8(os.path.join(G, "r71_v3only.json")))
for o in (1, 3, 2):
    p, r = v3["P_opt%d" % o], v3["R_opt%d" % o]
    c = p["counts"]; same = p["counts"] == r["counts"]
    P("   Option %d: solvable %d; ONLY V3 %d; ONLY V4 (both parts) %d; ONLY V1 %d | original grid: solvable %d, only V3 %d, only V4 %d, only V1 %d%s" % (
        o, c["solvable"], c["only_V3"], c["only_V4"], c["only_V1"], c["orig_solvable"], c["orig_only_V3"], c["orig_only_V4"], c["orig_only_V1"],
        "" if same else "  (REBUILD DIFFERS: %s)" % r["counts"]))
    P("      [P %s; R %s]" % (ref(p["file"]), ref(r["file"])))
o2 = v3["P_opt2"]["only_V3_value_ranges"]; ir = v3["P_opt2"]["only_V3_index_ranges"]
P("   The 172,141 Option 2 nodes failing ONLY V3 (none on the original grid; none in Options 1 and 3) span gamma_u %.4g to %.4g," % tuple(o2["gamma_u"]))
P("   Omega_coh %.1f to %.1f, and T_init index %d to %d of 1,320, i.e. T_init / (Omega_coh + 3) from %.3f to %.3f (index maps of the locked" % (
    o2["Omega_coh"][0], o2["Omega_coh"][1], ir["i_Tinit"][0], ir["i_Tinit"][1], ir["i_Tinit"][0] / 1320, ir["i_Tinit"][1] / 1320))
P("   v2_shape_check: gamma_from_i_gamma, coh_from_i_coh = i/10, tinit_from_i_tinit = i/1320 x (Omega_coh + 3) for Option 2).")
P("   MISSING COLUMNS: the grid CSVs carry no peak/today column and no shape-check f_dm,excur (only ev_f_dm_excur from the evidence pass,")
P("   filled only where the evidence pass ran), so those ranges cannot be given from the CSVs; nothing was re-solved.")
P("   READING: on Option 2, V3's scan ceiling (turnaround by a = 100) is the ONLY failed condition at 172,141 solvable nodes")
P("   (1.26% of its 13,708,633 solvable nodes): with V3 lifted, exactly those 172,141 nodes would pass the full shape check, so for")
P("   that region of Option 2 the kill comes from V3 alone. None of them is on the original grid. Options 1 and 3 have no V3-only")
P("   node: their kill does not rest on V3 (their single-condition failures are V4: 1,597 and 3,881). V1 is never the only")
P("   failure. Counts of nodes passing with V4 lifted are the 'only V4' figures above (2,216,000 on Option 2).")
P("")
P("2. APPENDIX A, THE CRYPTOGRAPHIC RECORD (OpenTimestamps; proofs upgraded on COPIES in 00_design\\r9\\digest\\ots_work\\, the stamped")
P("   .ots files untouched; block times from the block headers, via blockstream.info's public API, by height)")
BT = {973965: "2026-10-31 10:26:50Z", 973973: "2026-10-31 12:06:42Z", 974006: "2026-10-31 18:29:40Z", 974008: "2026-10-31 18:36:38Z",
      974019: "2026-10-31 20:09:51Z", 974206: "2026-11-02 03:25:26Z", 974212: "2026-11-02 04:57:29Z", 974225: "2026-11-02 06:53:55Z",
      974730: "2026-11-05 23:31:44Z", 974808: "2026-11-06 12:12:25Z", 978028: "2026-11-29 05:33:22Z", 978242: "2026-11-30 21:30:56Z",
      978307: "2026-12-01 08:52:09Z"}
ROWS = [("MULTIVERSE_V2_SPEC_FREEZE_v1.sha256", [974730]), ("MULTIVERSE_V2_SPEC_FREEZE_v2.sha256", [974808]),
        ("MULTIVERSE_V2_SPEC_FREEZE_v3.sha256", [978028]), ("MULTIVERSE_V2_DE_FREEZE_F1.sha256", [974006, 974008, 974019]),
        ("MULTIVERSE_V2_DE_FREEZE_F2.sha256", [974206, 974212, 974225]), ("MULTIVERSE_V2_FENCE_v1.sha256", [973965, 973973, 974019]),
        ("MULTIVERSE_V2_DESIGN_LOG_e51.sha256", [978028]), ("R04_RULES_r9.sha256", [978307]), ("LOCK_MANIFEST.sha256", [978242]),
        ("LOCK_MANIFEST_a2.sha256", [978307]), ("R113_ROUND1_ARCHIVE.sha256", []), ("V3_NOT_REGISTERED_MANIFEST.sha256", [])]
W = os.path.join(G, "ots_work")
for n, hs in ROWS:
    p = os.path.join(W, n)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    att = "; ".join("block %d at %s" % (x, BT[x]) for x in hs) if hs else "PENDING (calendar commitment only; not yet in a block at upgrade time)"
    P("   %-38s sha256 %s | %s%s" % (n, h, att, " (earliest attestation first)" if len(hs) > 1 else ""))
P("   MULTIVERSE_V2_DESIGN_LOG_e1: none exists; the design log's stamps start at e2.")
P("")
P("3. TIMELINE (UTC; push times are the INBOX file times, freezes the Drive round1_freezes headers, the rest STATUS_LOG lines)")
TL = [
 ("rulebook r9 (amendment after the lock, records only) committed", "2026-11-30 21:56:34Z", "release repo commit a14b8e3; stamp block 978307, 2026-12-01 08:52:09Z"),
 ("a2 lock (LOCK_MANIFEST_a2, replacement lock)", "2026-11-30 21:52:53Z", "its header; stamp block 978307"),
 ("R7.1 start: P PUSH_primary_68 / R PUSH_rebuild_74 (R's re-sends 78-88, 97)", "2026-11-30 22:44:47Z / 22:37:07Z", "INBOX"),
 ("R7.1 freeze: P / R", "2026-12-01 23:35:16Z / 23:33:00Z", "ROUND1_FREEZE_<w>_R7.1.sha256"),
 ("R7.1a Stage 1 start: P PUSH_primary_86 / R PUSH_rebuild_100", "2026-12-01 23:37:28Z / 23:37:30Z", "INBOX"),
 ("R7.1a Stage 1 freeze: P / R; stamped option (kill) frozen", "2026-12-01 23:53:53Z / 23:42:17Z; 23:54:26Z", "ROUND1_FREEZE_*_R7.1a*"),
 ("R7.3 start: P PUSH_primary_72 / R PUSH_rebuild_90", "2026-12-01 08:00:48Z / 07:37:29Z", "INBOX"),
 ("R7.3 freeze: P / R (free-a0)", "2026-12-01 08:45:49Z / 08:21:56Z", "freezes"),
 ("R7.7 start: P PUSH_primary_74 / R PUSH_rebuild_91", "2026-12-01 08:20:42Z / 08:22:02Z", "INBOX"),
 ("R7.7 freeze: P / R", "2026-12-01 10:28:17Z / 08:33:48Z", "freezes"),
 ("R7.5 start: P PUSH_primary_76 / R PUSH_rebuild_92 (and 93)", "2026-12-01 08:50:40Z / 08:33:48Z (10:56:22Z)", "INBOX"),
 ("R7.5 freeze: P / R (R7.5_a2 10:58:08Z)", "2026-12-01 10:28:18Z / 10:56:22Z", "freezes"),
 ("R7.6 start: P PUSH_primary_78 / R PUSH_rebuild_94", "2026-12-01 11:20:36Z / 10:58:08Z", "INBOX"),
 ("R7.6 freeze: P / R", "2026-12-01 11:40:54Z / 11:06:39Z", "freezes"),
 ("R7.9 start: P PUSH_primary_89 / R PUSH_rebuild_101", "2026-12-01 23:54:29Z / 23:54:30Z", "INBOX"),
 ("R7.9 freeze: P / R", "2026-12-02 01:27:00Z / 21:27:29Z", "freezes"),
 ("R7.8 start: P PUSH_primary_91 / R PUSH_rebuild_108", "2026-12-02 01:48:46Z / 21:27:32Z", "INBOX"),
 ("R7.8 freeze: P / R", "2026-12-02 02:02:16Z / 21:30:59Z", "freezes"),
 ("R9.1 freeze: P / R", "2026-12-02 02:16:16Z / 21:51:42Z", "freezes"),
 ("R1.6 start (transcripts located and copied)", "2026-12-02 21:54:29Z", "STATUS_LOG"),
 ("R1.6 end: primary FINAL (PLANNER_PUSH_133) / rebuild FINAL (PLANNER_PUSH_137)", "2026-12-03 02:39:07Z / 05:30:14Z", "push file times"),
 ("R9 verdict computed and logged (r9_verdict.json 60608a55)", "2026-12-03 05:34:25Z", "STATUS_LOG"),
 ("R11.3 stamp and push (commit 1bb14c3)", "2026-12-03 05:41:18Z", "commit time; STATUS_LOG 05:45:32Z"),
 ("R9.1 opening 1: R8.6 sealed fake-results (4 files)", "2026-12-03 06:53:30Z", "STATUS_LOG"),
 ("R9.1 opening 2: r44d (9 files) and R8.5 predictions (4 files)", "2026-12-03 07:27:22Z", "STATUS_LOG"),
]
for a, b, c in TL:
    P("   %-80s %s  (%s)" % (a, b, c))
P("   The verdict (R9) was computed and reported BEFORE the R9.1 openings of the sealed fake-results and prediction files: a disclosure")
P("   (PLANNER_PUSH_140), not a fault; none of the opened files enters the verdict.")
P("")
P("4. COUNTS")
P("   R1.6 transcript rows: primary 8,015, rebuild 22,376 [R16B_AUDIT_DEDUP_primary_20261203T002002Z.txt@%s; ..._rebuild_...]." % s8(r"D:\Multiverse_V2\00_design\r16\R16B_AUDIT_DEDUP_primary_20261203T002002Z.txt"))
P("   FAULT reports (template R4, class 'other') redone, never counted as results (R10.3 ruling, PLANNER_PUSH_079):")
P("     Neon: 0 FAULT reports in its OUTBOX. Astra: 15 in all; in Round 1 proper (after the lock) 4, all R7.1 transport/infrastructure")
P("     faults (R7.1 re-sent as PUSH_rebuild_78, 80, 82, 84, 86, 88 and 97, under LOCK_EXCEPTION_001's execution-only parts); before the")
P("     lock 11 (R0.2 1, R4.2 2, R4.4 1, R8.2 3, R8.5 2, R10.2 1, R10.4 1) [rebuild OUTBOX 'FAULT' lines].")
P("   MODAL COST: no total is recorded anywhere in the record. What it holds, all ESTIMATES at Modal list price (CPU USD 0.0000131/core-s,")
P("   memory USD 0.00000222/GiB-s, about USD 0.0791/h per 1-core 4-GiB container), all for the rebuild's R7.1: hourly cost-to-finish")
P("   projections of USD 28-117 for its fanned-out 96-container run on 2026-12-01, after a serial projection of about USD 4,833 that led to")
P("   the fan-out (STATUS_LOG 2026-12-01). A USD 29.04 credit alarm was dropped because Modal bills past the credit to Gregory's card")
P("   (STATUS_LOG 2026-12-01 02:45:16Z). The rebuild's R7.5 Bullet call: not recorded (about 2 h 16 min of wall time). Everything else:")
P("   not recorded. Modal's billing pages for workspaces mv2-primary and mv2-blind hold the actual figures.")
with open(os.path.join(G, "PAPER_FACTS_r1.txt"), "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
