# MULTIVERSE v2 PAPER · OUTLINE r0 (planner, 2026-12-02)

Drafted before the verdict on purpose. Everything that the registered rules fix (the model, the tests, the order of
work, the wording rules) is written before any result is read, so the results cannot shape how the method is told.

Format: Markdown with a PDF build, the same as `paper/MULTIVERSE_V1_PAPER.md`, to sit beside it in the repository.

Binding content:
- R11.2, the report template. Every item it lists is a required paragraph, table or disclosure.
- R11.1's wording rules:
  - Use "Round 1 survived", "sunk by the registered test" or "not completed".
  - Never write "passed", "falsified", "confirmed" or "validated".
  - EXPLORATORY ratios are printed only beside themselves.
- R11.3: the thread record 420–635 is published with the paper.
- `v2_design/MULTIVERSE_V2_PAPER_NOTES.txt`, the running notes, including the planned section on where single
  models failed.

Rule for every number: each figure in the paper carries a row in Appendix C's source table: the stamped file it
comes from, that file's SHA-256 prefix, and the field. A figure with no row is not printed.

---

## Front matter (unnumbered)
- Title. Working title: *Multiverse v2: a pre-registered two-pipeline test of a dark-sector exchange cosmology,
  Round 1*.
- Plain summary (about 150 words). The verdict in R11.1's words, and what it means in one paragraph.
- Honesty statement and labels:
  - tier labels;
  - the verdict vocabulary;
  - what design data can and cannot show (Entry 40 §3);
  - who did what (Gregory: ideas and decisions; Claude: planner; Gemini: primary pipeline and design partner;
    Codex/GPT: blind rebuild and inspector; Claude Code: orchestration).

## 1 Introduction
- v1's result in one paragraph, linking the v1 paper.
- Why v2:
  - Gregory's v2 ideas: frays as weight, dark energy as interactions against a baseline.
  - The charter.
  - What v2 adds over v1: two independent pipelines, one of them blind; a locked rulebook; cloud compute;
    deciding tests named in advance.
- What Round 1 is (design data only) and what Round 2 would have been (F1–F4).

## 2 The model (v2)
- 2.1 Dark energy, DE-F2:
  - the tension "tub", the pump S(a)P(t), the unwinding drain and the cohesion floor Λ_coh;
  - the closed dark-sector exchange and its history: Entry 13 Decision 2, which was the planner's simplification and
    not Gregory's (108; 109 §3.1), then DE-F1, then DE-F2 and the turnaround fix (Entry 39);
  - Options 1, 2 and 3 for the starting tension, and the Big Bang reading of Option 2 (Entry 43 §5; spec §8.4).
- 2.2 The shape conditions V1–V4, written so a lay reader can follow them, with their sources: V1 and V2 came from
  v1's CPL fits on design data that included DESI DR2 (the Entry 22 caveat); V3's deadline is a scan ceiling (spec
  §§7, 9).
- 2.3 The galaxy law: Entry 41, the AQUAL cloud, R_core and a₀.
- 2.4 Clusters and DF2: T-d1 and T-d2; T-e.
- 2.5 Regional expansion: T-g.
- 2.6 What v2 does not test (spec §10).

## 3 Pre-registration and the record
- The chain of freezes: spec freezes, the design log stamps, rulebook Draft 35 r9 locked and stamped, solver code
  hashed.
- The fences: Bucket 1 (design data), Bucket 3, and F1–F4, all unopened, now saved for v3.
- Decisions taken before any output: D6 (the whole model); D7 (shape check first); D8 (the deciding tests); Entry 51
  (Bullet Cluster κ̄ EXPLORATORY), stated prominently as R11.2 requires.
- The forecast registered before the run: Entry 43 (V4 expected to bind; bump ≈ 4%; Options 3 and 1 likeliest to
  fail; Option 2 narrowly likeliest to survive).
- Lock exceptions after the lock:
  - LOCK_EXCEPTION_001 parts 1–13: execution resources only; each diff-checked; generators seeded per seed.
  - LOCK_EXCEPTION_002: independent steps run in parallel.
  - Why none changes a computed value. Evidence: R7.1 serial merge vs fan-out, all nine output files byte-identical,
    22:08:49Z.

## 4 The tests and the order of work
- The deciding tests (i)–(vii) and the master rule (R11.1).
- R7 ORDER, and the kill path: R7.9 runs; R8.3(b), R7.2, R7.3(d)'s predicted route and R7.4 are skipped; R7.8
  runs with its Run 2 parts skipped.
- R11.2's required paragraph: which deciding tests cannot fail on design data (T-g; T-d1's T4b clause; G3) and which
  are live (the shape check, the evidence sink line, T-e, the a₀ cross-check).
- The Bullet Cluster statement (Entry 51 §§1(d), 3, 4(d), 5), placed in the summary and again here.
- Power and false-sink rates (R8).

## 5 Execution
- The two pipelines:
  - Neon, the primary pipeline: Gemini in Antigravity.
  - Astra, the blind rebuild: Codex. Its blindness rests on its standing instruction and the R1.6 audit, with no read
    isolation by the operating system (R11.2, CH541).
  - Primary Multiverse Code orchestrated both; its conduct is not audited under R1.6.
- Compute: Modal; the throughput problem and its fix (the 3.5–35-day serial estimate, the fan-out); Methodology
  Addendum B ("throughput at the lock").
- Timeline (UTC) from the lock to the verdict.
- Faults: transport faults redone and never counted; the planner's own error (pushes 108 and 109, 2 h 50 min lost);
  Code's silences; the PC restart and its checkpoint resume.
- Cost to date.

## 6 Results: the shape check (deciding test (i))
- Each pipeline's R7.1 result:
  - grid sizes (25,856 points for Options 3 and 1; 34,155,776 for Option 2) plus the bracketing search;
  - the viable region found, which was none;
  - R7.1a's kill.
- R11.2 items for this test:
  - the original grid's own outcome beside the shape check's;
  - the Entry 50 disclosure (no original-grid node in any window at Ω_coh ≈ 1.3–3);
  - the κ < 0 counts (pass 1 and later passes) and the E² ≤ 0 counts;
  - R3.1's lock counts;
  - whether the pipelines differ.
- How far from passing, in plain terms. Only figures with source-table rows.
- Entry 43's forecast against the outcome.

## 7 Results: what ran after the kill
- Each deciding or reported test that ran on the kill path, both pipelines side by side (R11.2): the number, its
  uncertainty, the pass line, the outcome, R8 rates, and convention-sensitivity flags.
  - SPARC free route (R7.3, minus the predicted route);
  - T-e (DF2);
  - T-g;
  - T-d1 (the T4b clause; κ̄ ratios printed EXPLORATORY beside themselves);
  - T-d2;
  - R7.8 (Run 2 parts skipped).
- Every EXPLORATORY and REPORT-ONLY result.
- The SPARC posterior (R_core, a₀), stamped in the Round 1 archive (R11.3) for any later version that keeps the
  galaxy law.

## 8 Model-level verdict
- R11.1's words, with the scope: what design data can and cannot show.

## 9 Independent replication
- R9.2's tolerances, and agreement test by test.
- Any R9.3 split, and how it was decided (G7).

## 10 Blindness audit and process disclosures
- R1.6's result for each pipeline.
- R11.2's "ALSO REPORTED" list, item by item:
  - plugin disclosures;
  - reader rounds;
  - the primary's Antigravity plugins;
  - the rebuild's lack of OS isolation;
  - Code not audited;
  - Modal records.
- The error ledger.

## 11 The post-kill diagnostic (R7.9; reported separately, never deciding)
- What it fits (Option 2, Bucket 1 dark-energy data, V4 off) and what it reports: the share of posterior samples
  passing R7.1's full test.
- Clearly separated and labelled NOT REGISTERED: the per-condition V1–V4 breakdown and the fit yardstick against ΛCDM
  (947 §4), produced after the verdict for v3 design.

## 12 Where single models failed (from PAPER_NOTES)
- Each family's failure modes and verified successes, with file evidence. The planner's own errors come first.
- The cross-cutting lessons.

## 13 Limitations

## 14 What v2 points to (exploratory; v3)
- The diagnosis: who pays for dark energy (the 099 algebra; 106, 108, 109, 110).
- What v3 keeps and what it replaces.
- Its costs: the four in 106 and 109.
- The fingerprint requirement.
- The integrity order: v3's equations are frozen before any v3 run. Design data can sink v3 but not confirm it;
  F1–F4 are saved for v3.

## 15 Conclusion

## Appendices
- A: Cryptographic record (stamps, hashes, Bitcoin blocks).
- B: How to verify.
- C: Source table: each figure, its file, SHA-256 prefix and field.
- D: The thread record 420–635 (R11.3), by link to the published files.
- References.
