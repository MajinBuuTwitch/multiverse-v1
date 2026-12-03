---
title: "A Pre-Registered Two-Pipeline Test of a Dark-Sector Exchange Cosmology"
subtitle: "The Mandarano Model, version 2: Round 1 on design data, with a blind independent rebuild"
author: "Gregory Mandarano (WickedAI)"
date: "Version 1.0 · 3 December 2026"
geometry: margin=1in
fontsize: 11pt
mainfont: "DejaVu Serif"
sansfont: "DejaVu Sans"
monofont: "DejaVu Sans Mono"
mathfont: "Latin Modern Math"
colorlinks: true
linkcolor: "blue"
urlcolor: "blue"
numbersections: true
header-includes:
  - \usepackage{booktabs}
  - \usepackage{longtable}
  - \usepackage{amsmath}
  - \usepackage{float}
  - \setlength{\emergencystretch}{3em}
  - \usepackage{xurl}
  - \urlstyle{tt}
---

<!-- MULTIVERSE v2 PAPER · FINAL · planner (Doctore), 3 December 2026. Reviewed in three rounds by Argon (957, 961, 963:
21 + 11 notes, all applied; 963 no BLOCKING) and the Physics Inspector (089–093). Every figure has a row in Appendix C. -->

# Plain summary {.unnumbered}

**Round 1 sunk by the registered test: FAIL on (i) the shape check and (iv) T-e.**

Version 2 of the Mandarano Model pays for its dark energy out of dark matter. Before any run, its designers showed
with algebra that this would probably cap the dark-energy bump the data suggest, and registered that forecast.
Two independent pipelines, built by different AI families and one of them blind, then ran the locked tests on
design data. Neither found any setting of the dark-energy dials, among 34 million, whose history had the
registered shape. Most settings moved dark matter by more than the 5% allowed. In one corner, about 1% of the
settings for the option in which the Big Bang winds the rope (166,395 of them), the only failure was that the
expansion did not turn around before the point where the scan stops, which is a limit of the scan, not a measured
fact. That part of the failure belongs to the test's design, and the paper says so (Section 6.4). The galaxy law fitted the SPARC
rotation curves about as well as the empirical relation it approximates, but predicted about twice the mass the
galaxy NGC 1052-DF2 is observed to have, a failure that does not depend on the dark-energy result. The
pipelines agreed on every deciding result. The four fenced datasets were never opened and are saved for the next version.

The Bullet Cluster lensing ratio, which the specification calls the discriminating part of the cluster test, was
made EXPLORATORY by the author's decision before any version 2 output existed (Section 4.4). The Bullet Cluster is
the best-known observational challenge to models of this kind.

# Honesty statement and labels {.unnumbered}

1. **Who wrote this.** The author is a screenwriter, not a physicist. Version 2 of the model is his picture of
   the multiverse, turned into equations with the help of AI systems. The design, the analysis, the independent
   rebuild and the reviews were carried out by AI systems under his direction (Section 5.1). Every design
   decision was his, and every decision is recorded with his words in a public, timestamped log.
2. **What it is.** A speculative model, not a theory. Not peer reviewed. Nothing in it claims that established
   physics is wrong.
3. **What Round 1 can show.** Round 1 uses only *design data*, data the model's authors had already seen while
   building it. On design data a model can be sunk, or it can survive to face unseen data. It cannot be
   confirmed (design log Entry 40 §3). The unseen data, four fenced datasets F1–F4, were never opened.
4. **The words used for the verdict are fixed in advance** (rulebook R11.1). The verdict is worded "sunk by the
   registered test", "Round 1 survived" or "Round 1 not completed", and never "falsified", "confirmed" or
   "validated". A test that could not be computed is no result for the model and none against it.

Every claim carries a label: **T1**, established measurement or standard physics; **T2**, published speculation
by others; **MODEL**, version 2's own untested proposal. Further labels: **RULE** (a part of the model that is
stated, not derived); **[algebra]** (a symbolic consequence of the frozen equations, with no numerical model
run); **EXPLORATORY** (a registered test that is run and reported but cannot decide anything); **TENSION** (the
zone between a deciding test's pass and fail lines, which never sinks the model); **REPORT-ONLY** (computed and
shown, with no pass or fail); **UNTESTABLE** (interpretation no data can check).

# Introduction

Version 1 of the Mandarano Model was tested in October 2026 under a pre-registered protocol, and it failed
(Mandarano 2026, DOI 10.5281/zenodo.23868218). Its prediction for how galaxies rotate fitted only 6 of 87
held-out galaxies, and its core assumption, that ordinary matter is one part in nineteen of the universe, sat
about 3.9σ above the measured value.

Version 2 is a redesign, built in the open over November 2026 under a written charter. It drops v1's
nineteen-strand numerology. It keeps the picture of our universe as one timeline among many, and replaces v1's
mechanisms with two new ideas of the author's (design log, Entries 1–13):

- **Dark matter is the weight of "frays".** These are quantum branchings too weak to become timelines of their
  own, whose weight is still felt by their neighbours.
- **Dark energy measures interactions that matter.** It is tension wound into the structure of time by events
  that leave lasting records, driven in practice by star formation. It rises while the universe is most active,
  then falls back as activity fades.

This paper reports Round 1 of version 2's test. The design of that test differs from v1's in four ways:

1. **The whole rulebook was locked before any computation.** Every test, threshold, prior, sampler setting and
   order of work, for both rounds and every part of the model, was locked and timestamped, and the solver code
   was hashed, before the first model output existed (Section 3).
2. **Two independent pipelines from different AI model families.** One of them was a blind rebuild, which
   implemented the analysis from the frozen rulebook alone without seeing the other's code or results. Both
   froze their results before any comparison (Sections 5 and 9).
3. **The deciding tests and their order were fixed in advance.** That includes what runs, and what does not run,
   if an early test sinks the model (Section 4).
4. **Fenced data.** Four datasets the model was never fitted to (F1–F4) were set aside before design began. They
   were to be opened only if the model survived Round 1, and they were never opened (Section 3.2).

Before the run, the planner and the design partner worked out from the frozen equations, with algebra and no
model run, that the model's own bookkeeping might keep its dark energy from taking the shape the data suggest.
They registered that forecast in writing (design log Entry 43; Section 3.4). Section 6 compares it with what
happened.

# The model (version 2)

Version 2's equations are frozen in its specification (`MULTIVERSE_V2_SPEC`, revision 2,
as amended through design-log Entry 51; the last freeze is SPEC_FREEZE_v3, 29 November 2026). This section
summarises them; the specification is the authority.

## Dark energy as wound tension (DE-F2)

**The reservoir.** *[MODEL]* Dark energy is the part of a tension reservoir $\rho_T$ that lies above a constant
cohesion floor $\Lambda_{\rm coh}$:
$$\frac{d\rho_T}{dt} = -3H_0\,\gamma_u\,\rho_T + Q(t), \qquad \rho_{\rm de} = \rho_T - \Lambda_{\rm coh}.$$
Tension unwinds ("drains") at a constant rate $3H_0\gamma_u$ in cosmic time, and is wound ("pumped") at a rate
$Q(t)$. The bare tension has $w=-1$. While $\rho_{\rm de}>0$, dark energy's effective equation of state is
$w_{\rm eff}<-1$ while the reservoir fills, exactly $-1$ at its peak, and above $-1$ afterwards; the signs reverse
where $\rho_{\rm de}<0$, and $w_{\rm eff}$ is formally singular where $\rho_{\rm de}$ crosses zero *[algebra]*.

**The pump.** *[MODEL]* $Q(t) = \kappa\,S(a)\,P(t)$, with three factors:
- $S(a)$ is the shape of the cosmic star-formation history (Madau & Dickinson 2014, eq. 15) *[T1]*. It stands
  for every interaction that leaves a lasting record.
- $P(t)$ is the *forward causal reach*: proportional to the odds that a record made now reaches something it can
  influence before the expansion turns around (a forward optical depth, with its normalisation folded into
  $\kappa$),
  $P(a)=\int_a^{a_{\rm turn}} a'^{-4}/E(a')\,da'$.
- $\kappa\ge0$ is not a free dial. It is solved at every point so that today's dark energy matches its measured
  share.

Because $P$ depends on the future expansion, and the future depends on $\rho_{\rm de}$, each point is solved as
one self-consistent loop.

**The closed dark sector.** *[MODEL]* What tension gains, dark matter loses, and the reverse:
$$\dot\rho_{\rm dm}+3H\rho_{\rm dm} = -\frac{d\rho_T}{dt}.$$
Total dark-sector energy is therefore conserved locally (covariantly:
$\dot\rho_{\rm dm}+\dot\rho_{\rm de}=-3H\rho_{\rm dm}$), and comoving dark matter is no longer constant. It thins slightly
faster than $a^{-3}$ before dark energy's peak and slightly slower after it. The identity used throughout is
$d(\Omega_{\rm dm}a^3)/da = -a^3\,d\Omega_{\rm de}/da$ *[algebra]*. Every unit of dark energy gained late in
cosmic history is paid for in dark matter.

**Where the closed sector came from.** In Entry 13 the author's own wording was that dark energy's tension comes
from "a mixture of sources, ultimately driven by the ability of interactions in the present (wherever that present
is) to produce frays". He did not say where the energy comes from. Paying for it out of dark matter alone was the
planner's suggestion, marked in the log as "planner's suggestion (not Gregory's)", because it added no unseen
reservoir. He approved it. The first formulation (DE-F1) drained dark matter one way. That broke energy
conservation at turnaround, where the expansion stops (Entry 38, finding F-A). DE-F2 made the trade two-way so
that general relativity holds through turnaround (Entry 39). Section 14 returns to this choice.

**The starting tension.** Integration starts at $a_*=10^{-3}$. There are three nested options for the tension
there:
- **Option 3**, $T_{\rm init}=\Lambda_{\rm coh}$: dark energy starts at zero.
- **Option 1**, $T_{\rm init}=0$: dark energy starts at $-\Lambda_{\rm coh}$, so the stars must make all of it.
- **Option 2**, $T_{\rm init}$ free: the Big Bang winds the rope. This option adds one dial.

The author reads Option 2's starting tension as wound by the previous cycle's collapse (Entry 43 §5). A rule that
would carry the end-of-cycle tension through the bounce, and so fix it, is noted as a candidate for a later
version (spec §8.4).

**Dials.** Beyond ΛCDM, version 2's cosmology adds:
- $\gamma_u$, log-uniform on $[10^{-3},2]$;
- $\Omega_{\rm coh}$, log-uniform on $[0.1,10]$;
- for Option 2, the starting tension $\Omega_{T,\rm init}$, uniform on $[0,\Omega_{\rm coh}+3]$.

## The shape conditions V1–V4

Before any likelihood is touched, each option is scanned for settings whose dark-energy history has the
registered shape (spec §2.7). A setting passes only if all four conditions hold:

| | Condition | In plain words |
|---|---|---|
| V1 | $\rho_{\rm de}$(today) $>0$, and exactly one sign change of $d\rho_{\rm de}/d\ln a$ in $0.2\le z\le0.8$ | dark energy is positive today, and peaked once, between redshifts 0.2 and 0.8 |
| V2 | $\max_{\rm past}\,\rho_{\rm de}/\rho_{\rm de}(\text{today}) \le 1.15$ | the peak is at most 15% above today's value |
| V3 | turnaround by $a=100$ | the expansion stops within the scan's horizon |
| V4 | $f_{\rm dm,excur}<0.05$ and $f_{\rm dm,gross}<0.05$ | dark matter's history is disturbed by under 5%, both in its largest swing and in the total it pays into tension |

**Where the conditions come from.**
- **V1 and V2** were set from version 1's CPL fits on its design data, which included DESI DR2. So the check is
  lightly data-informed (Entry 22 caveat). Those fits crossed $w=-1$ near $z\approx0.4$, with dark energy about
  7–9% above today's value there (spec §2.7).
- **V4** protects the dark-matter history that the cosmic microwave background and galaxies see.
- **V3**'s deadline is a scan ceiling, not a measured fact. For any $\gamma_u>0$ and $\Lambda_{\rm coh}>0$ the
  model turns around eventually *[algebra]*. The specification therefore requires this paper to say so if the
  model is killed at this gate (spec §2.7; Entry 45 §3).

**The cascade.** Option 3 is chosen if any of its points passes; otherwise Option 1; otherwise Option 2. If no
option passes, the dark-energy design fails on design data. That is the *kill switch*, registered before any run
(Entry 21).

**How the scan was made.**
- The grid: 256 values of $\gamma_u$ (zero and 255 log-spaced values), and 101 values of $\Omega_{\rm coh}$ from 0
  to 10. For Option 2 it adds 1,321 values of the starting tension.
- Between neighbouring failing points, a registered bracketing search looks for passing windows narrower than the
  grid spacing.
- The original, coarser grid of specification revision 1 is also run. Its own outcome is reported beside the
  refined grid's (spec §2.7; Entry 50).

## The galaxy law

*[MODEL]* In galaxies, fresh branches of our own matter stay in step with us briefly and then fade. The number of
extra branches in step is $a_0/g_{\rm tot}$, so the pull is boosted by $1+a_0/g_{\rm tot}$. That gives an AQUAL
(MOND-type) gravity law with interpolating function $\mu(x)=x/(1+x)$
(spec §4.2; Entry 41). Every bound system also carries a cored cloud of loose frays, with one universal core
radius $R_{\rm core}$ and the cosmic dark-to-ordinary mass ratio, Planck's 5.36, as a registered input.

The model ties the galaxy scale to the cosmology by a stated rule *[RULE]*:
$$a_0 = \frac{cH_0}{2\pi}\sqrt{\Omega_{\rm coh}}.$$
That rule is checked against galaxies in the a₀ cross-check (Section 4).

## Clusters, a galaxy with little dark matter, and regional expansion

- **T-d1 and T-d2** test the Bullet Cluster's lensing map (Clowe et al. 2006) against the model's clouds (spec
  §5.3).
- **T-e** tests whether NGC 1052-DF2's low enclosed mass is reproduced in its host's external field (spec §5.4).
- **T-g** tests for regional variation in the expansion rate. The model predicts none: version 2's dark energy
  depends on cosmic time only (spec §5.1).

## What version 2 does not test

Version 2 has no structure-formation code and no relativistic action of its own (spec §10). It makes no claim on
today's dark-to-ordinary ratio. It does not derive $a_0$. The dates of turnaround and collapse, and the new
cycle, are predictions no data can check *[UNTESTABLE]*.

# Pre-registration and the record

## The chain of freezes

Every design-log entry was hashed and timestamped with OpenTimestamps, which anchors the hash in a Bitcoin block,
as it was stamped. The fence was anchored on 31 October 2026, before design began. The dark-energy design was frozen
twice (F1 on 31 October, F2 on 2 November), and the specification three times (5 and 6 November, and 29 November
with the design log through Entry 51). The rulebook and the solver code were then locked. The first lock, written
at 15:40 UTC on 30 November and anchored by 21:30, fixed the rules, thresholds, priors and data manifests. Its code
could not run Round 1, so a replacement lock (a2), written at 21:52 the same evening under the same rules, re-bound
the code, and the pre-lock checks and the fake-universe stage A2 were re-run under it; rulebook r8 and r9 amended
records only. Appendix A lists every block, and says plainly what the blocks do and do not prove. No version 2 fit
to real data, and no deciding result, existed before the lock; the pre-lock gates and fake universes ran before it
(Section 4.5). The rule that nothing in v2, not even the shape
check, would be computed before the second video of the series was published (Entry 38) was kept.

## The data and the fence

- **Bucket 1, design data**, used in Round 1:
  - DESI DR2 baryon acoustic oscillations, with the joint Lyman-α BAO and AP ratios of DESI 2026;
  - the compressed Planck 2018 CMB likelihood (Chen, Huang & Wang 2019). Its sound horizon uses two constants
    inherited from version 1's code, $\omega_r=1/24185$ and $\omega_\gamma=2.4728\times10^{-5}$, kept so that the
    gates reproduce version 1's reference results. They are not the e-print's printed coefficients, which would
    shift $r_s(z_*)$ by −0.115% and $\ell_A$ by +0.35 (3.8σ) at the fiducial point. Sharing them across models does
    not make differences between models independent of them (R4.1; spec §3.2). The evidence fits did not run, but
    the post-kill diagnostic used this likelihood;
  - two supernova compilations, Pantheon+ and DES-Dovekie, each forming its own track;
  - SPARC rotation curves;
  - Clowe et al. 2006;
  - NGC 1052-DF2 data from v1's T5c;
  - v1's T6 data.
- **Bucket 3** held published material that was not to be used quantitatively.
- **The fence, F1–F4**, held data never used in design:
  - F1: KiDS-1000 weak-lensing radial acceleration relation;
  - F2: LITTLE THINGS / MHONGOOSE rotation curves;
  - F3: Euclid DR1;
  - F4: the next DESI and CMB releases.

  They were to be opened only after a Round 1 survival, and only once the model's predictions for them had been
  locked and stamped. Under decision D6 ("whole model"), if Round 1 sinks the model, the fence stays closed.
  Every fenced dataset is then saved, unspent, for the next version (design-log thread 109 §2(c)). That is what
  happened. No fenced file was opened by any pipeline, planner or reviewer.

## Decisions taken before any output

- **D6, whole model:** version 2 sinks or survives as a whole. A failing dark-energy side is not rescued by a
  surviving galaxy side, and no part goes on to the fence alone.
- **D7, shape check first:** the dark-energy fake universes need a viable dark-energy setting, which only the
  shape check can supply (planning thread 114).
- **D8, the deciding tests (i)–(vii):** Section 4.
- **Entry 51, the Bullet Cluster lensing ratio is EXPLORATORY:** this was decided by the author before any version
  2 output existed. Section 4.4 states it in full, as R11.2 requires.

## The forecast registered before the run

In planning thread 099 (3 November 2026) the planner worked through the closed sector's bookkeeping with algebra
only: no equation solved, no dial fitted, no grid run. The design partner checked it independently (thread 100).
The result was registered as design log Entry 43:

- A dark-energy history copying the shape version 1's fits suggested would move dark matter by about 14–16%,
  against V4's 5%. The largest late bump V4 allows is about 4% above today, roughly half of what the data hint at.
- Turning around by $a=100$ (V3) needs a drain whose past activity adds up to about 9–12% of today's dark matter.
  That has to be covered within V4's limits, before the cost of filling the reservoir is counted.
- Options 3 and 1, which fill the reservoir from empty or from below zero, pay that filling cost on top and were
  the likeliest to fail. Option 2, pre-filled by the Big Bang, was narrowly the likeliest to survive.

The planner's written reading at the time was that "the shape check, not the fits, is now the most likely place
v2 dies". The response chosen was to change nothing that was frozen and to register the expectation before the
run, so that the run would turn the forecast into a measured result (threads 099 and 108; Entry 43). Loosening V4
after seeing the algebra would have been a redesign after a preview, which the kill switch forbids.

## Changes after the lock

The lock fixed what is computed. Two kinds of later change were allowed, and both are disclosed here.

- **LOCK_EXCEPTION_001, parts 1–13, covered execution resources only.** These parts split long jobs across many
  cloud workers instead of one. They covered:
  - the shape check's merge;
  - the evidence fits per fit and seed;
  - the fake universes per model;
  - the post-kill diagnostic per seed and per batch of 32.

  Each part was checked by diff against the locked code. Each seed keeps its own registered random generator.
  - *Why this was needed:* run in series as written, the remaining work would have taken 3.5–35 days (Section 5.2).
  - *Evidence that it changed no computed value:* in the rebuild, the shape check's serial merge folder and its
    split replacement's folder hold the same nine output files, byte-for-byte identical (SHA-256; status log,
    2 December 2026, 22:08:49 UTC). That evidence is weaker than it looks: the same log line says the serial run had
    not finished by its 24-hour limit, and the record does not say how its folder came to hold the nine files.
    Reported as found. The independent agreement of the two pipelines on every node (Section 9) does not depend
    on it.
- **LOCK_EXCEPTION_002** let independent steps run in parallel rather than wait on an unrelated step's order.

No threshold, prior, dataset, equation, seed or scoring rule changed after the lock.

# The tests and the order of work

## The deciding tests

Version 2 sinks if any of seven deciding tests returns FAIL (rulebook R11.1). TENSION, INCONCLUSIVE, EXPLORATORY
and REPORT-ONLY results never sink it.

| | Test | Data | Sinks version 2 if |
|---|---|---|---|
| (i) | The shape check (spec §2.7) | none: the equations alone | no setting of any option passes V1–V4 (the kill switch) |
| (ii) | The evidence sink line (spec §§3.3, 6.1) | BAO, compressed CMB, each supernova compilation | $\ln B$(v2 vs ΛCDM) $\le-5.0$ on either compilation |
| (iii) | T-d1, where the lensing sits (spec §5.3) | 16 merging clusters, two tables | the T4b clause returns FAIL: $N_{\rm gas}\ge k_{\rm fail}$ on either table |
| (iv) | T-e, NGC 1052-DF2 (spec §5.4) | v1's T5c data | $M_{\rm pred}(<2.7\,{\rm kpc})>3.7\times10^8\,M_\odot$ |
| (v) | T-g, no regional variation (spec §5.1) | v1's T6 data | $p_{\rm het}\le0.0027$ |
| (vi) | SPARC galaxies, free $a_0$ (rulebook R7.3) | SPARC, 87 held-out galaxies | G3's lower 95% bound exceeds the RAR benchmark: $L_{95}>B_{\rm RAR}$ |
| (vii) | The $a_0$ cross-check (spec §4.4; D10) | the evidence fit and the SPARC fit | predicted and fitted $\ln a_0$ differ by more than $3\sigma_{\rm comb}$ |

Each test also has a pass line, and the zone between pass and fail is TENSION. Version 2 survives Round 1 only if
every deciding test is completed and none returns FAIL.

## What could and could not fail on design data

As R11.2 requires, this paragraph says which deciding tests can and cannot fail on design data:
- **Cannot fail:** T-g, T-d1 (whose only deciding part is now the T4b clause) and G3. Each is disclosed as such.
- **Live:** the shape check, the evidence sink line, T-e and the a₀ cross-check.

## The order of work, and the kill path

The rulebook fixes the order (R7 ORDER). The shape check runs first, in both pipelines, before any likelihood. If
it finds no viable setting in any option, the model is sunk at the kill switch (R7.1a), and the order changes as
follows:

- **Does not run:** the evidence fits (R7.2), the dark-energy fake universes (R8.3(b)), the SPARC test's predicted
  route (R7.3(d)) and the a₀ cross-check (R7.4). Each of these needs a viable dark-energy setting.
- **Still runs:** the galaxy and cluster tests. Their results are reported in full, and the SPARC galaxy posterior
  is stamped in the Round 1 archive whatever the verdict (R11.3). A later version that keeps the galaxy law can
  then show that its galaxy numbers were fixed before F1 or F2 was opened.
- **Also runs:** R7.8's risk-context report (its centroid-date, collapse and cloud-ratio-swap parts are skipped,
  because they need a surviving option or R7.2's posterior), and the post-kill diagnostic (R7.9).
  The diagnostic is a continuous fit of the dark-energy equations to the design data with V4 switched off. It is
  registered as a diagnostic for the next version, and it cannot change the verdict (Section 11).

## The Bullet Cluster statement

R11.2 requires this statement in the summary and beside T-d1.

The Bullet Cluster lensing ratio $\bar\kappa$, which the specification calls T-d1's discriminating part, is
**EXPLORATORY** by the author's decision of thread 638 (Entry 51). That decision was taken before any version 2
output existed.

- **The figure disclosed beside that statement.** On 8 November 2026 a planning log printed an unchecked
  back-of-envelope far-field convergence scaling from the cluster's registered masses at
  $a_0=1.2\times10^{-10}$ m s⁻²: about 0.0014 at 4,500 kpc and 0.003–0.005 at 1,400–1,980 kpc, which would shift
  the paper's ratios by about 0.001 at most. It used no fitted version 2 value, gave no ratio for version 2, and
  entered no rule and not the decision (Entry 51 §5; spec §9.4). Also disclosed beside it: on 19 November 2026 a
  sealed cold reader of rulebook round 14, outside its brief, integrated a reduced late-time form of the
  closed-sector equations at five corners of the parameter boxes and a one-step $E^2$ at three. Each was the size of
  a numerical term and none an observable (round 14 audit note; spec §9.4).
- **The reason.** The paper's two-profile fit does not fix its own answer: a constant moved from one profile to the
  other leaves the fitted map unchanged and moves the two means in opposite directions. The paper does not state
  its procedure, so version 2's map and the published ratios could not be shown to be compared by the same
  operator (Entry 51 §1(a)–(c)).
- **The route that was declined.** A forward comparison through the 2006 released shear catalogue was piloted on
  synthetic skies (2 dollars; no catalogue value read). Qualifying it as a deciding test was priced by the planner
  at about 700–1,100 dollars, with "no qualified decider" a possible ending. The author declined it and confirmed
  the decision twice (Entry 51 §1(d), APPROVAL).

Section 7.4 prints the ratios version 2 would have returned. They are beside themselves only.

Because the ratio is not deciding, a large-$R_{\rm core}$ escape from G3 (R7.3e) is no longer caught by any
deciding cluster test. The Bullet Cluster is the best-known observational challenge to models of this kind, and a
reader is entitled to weigh any Round 1 survival accordingly.

## Power and false-sink rates

Before the lock, each pipeline ran every deciding test on fake universes built with a known truth (R8). Its
predictions and fake-universe results were computed before the lock and sealed (R8.6). For each
test that is the *false-sink rate*, the share of v2-true fakes on which v2 returns FAIL, which must be at most 10%;
and its *power*, the share of rival-true fakes on which v2 returns FAIL, which must be at least 80%. The results
were sealed and opened only at R9.1, after the verdict (Section 10). Stage A2, the replacement lock's run, is the
stage in force:

| Test | False-sink (P / R) | Power (P / R) |
|---|---|---|
| (iii) T-d1, T4b clause at $k_{\rm fail}=1$ | 0.00 / 0.02 | 1.00 / 1.00 |
| (iv) T-e | analytic, Φ(−3) = 0.135% | 0.95 / 0.90 (see below) |
| (v) T-g | 0.00 / 0.00 | 1.00 / 1.00 on each rival truth |
| (vi) SPARC, G3 | 0.00 / 0.00 | 1.00 / 1.00, **a mirror rate**: the share of v2-true fakes on which the rival fails |

(ii) and (vii) belong to stage B, which needs a viable dark-energy setting; on the kill path their fakes were never
made and they have no rates. The T4b clause's power falls below 80% from $k=11$ in stage A2 (from $k=10$ in the
primary's stage A); Appendix C has the full tables, stage A beside A2.

T-e's rates are defined differently, because its rule is one-sided. Its false-sink rate is analytic: the chance
that noise alone puts the measurement more than 3σ below version 2's prediction, 0.135%, whatever version 2
predicts. Its power is the share of fakes drawn about the measured value on which the fixed rival
($5.0\times10^8\,M_\odot$) returns FAIL. That rival lies 4.6σ above the measured value, so the power is about 95% by
construction: the check shows the rule sinks its fixed rival, nothing more (R8.2(iv); CH257).

# Execution

## The two pipelines

- **The primary pipeline, "Neon"**, was Gemini 4 Neon running in Google Antigravity on the author's PC, folder
  `D:\Multiverse_V2_Primary`.
- **The blind rebuild, "Astra"**, was OpenAI Codex (GPT family) running in the Codex app, folder
  `D:\Multiverse_V2_Blind`. It wrote its own code from the frozen specification and rulebook. It never saw the
  primary's code, logs or results. Its blindness rests on its standing instruction, its session's settings and
  the R1.6 audit (Section 10), with no read isolation by the operating system: the registered isolation profile
  failed at setup on the author's PC, and he withdrew it by decision before the rebuild received the
  specification (R11.2; CH541).
- **Primary Multiverse Code** (Claude Code, Anthropic) orchestrated both. It relayed every push and reply through
  registered templates, ran the gates, froze and hashed each result before anyone opened it, and kept the status
  log. Its own conduct rests on its standing instruction and logged record; it is not audited under R1.6.
- **The planner** (Claude Opus 5.5, as "Doctore") wrote the rules and the pushes, and decided procedural
  questions under the author's standing decisions. **The Physics Inspector** (GPT 6.2) reviewed independently and
  held nothing up. **Argon** (Gemini 4 Neon), the rulebook-design seat, checked the planner's readings.

The two pipelines ran on separate Modal cloud workspaces, each with its own token, and neither ever held the
other's.

## Compute, and the throughput problem

Every heavy step ran on Modal. Three weeks of rule-writing had sized every threshold and no runtime. The first
measurement after the lock showed the serial plan would take 3.5–35 days for the post-kill diagnostic alone. The
fix split the work across cloud workers under LOCK_EXCEPTION_001 (Section 3.5), with no change to any computed
value (Section 3.5 gives the evidence and its one gap). The lesson, "size the work
before you lock it", is Methodology Addendum B.

## Timeline

All times UTC. P = primary, R = rebuild; starts are the push times, freezes the freeze-manifest headers.

| Event | When |
|---|---|
| First lock (LOCK_MANIFEST) | 30 Nov, anchored by 21:30 |
| Replacement lock (a2) | 30 Nov 21:52 |
| Rulebook r9 committed (an amendment of records only) | 30 Nov 21:56 |
| Shape check (R7.1) starts | R 30 Nov 22:37; P 22:44 |
| SPARC (R7.3) frozen | R 1 Dec 08:21; P 08:45 |
| T-g (R7.7) frozen | R 1 Dec 08:33; P 10:28 |
| Clusters (R7.5) frozen | P 1 Dec 10:28; R 10:56 |
| DF2 (R7.6) frozen | R 1 Dec 11:06; P 11:40 |
| Shape check (R7.1) frozen | R 1 Dec 23:33; P 23:35 |
| Kill stamped (R7.1a) | 1 Dec 23:54 |
| Post-kill diagnostic (R7.9) frozen | P 2 Dec 01:27; R 21:27 |
| R7.8 frozen | P 2 Dec 02:02; R 21:30 |
| Blindness audit (R1.6) | 2 Dec 21:54 to 3 Dec 05:30 |
| Verdict computed (R9) | 3 Dec 05:34 |
| Round 1 archive stamped and pushed (R11.3) | 3 Dec 05:41 |
| Sealed fake-universe results opened (R9.1) | 3 Dec 06:53 |
| Sealed predictions opened; post-opening scan (R9.1; R1.6(b)) | 3 Dec 07:27; scan 07:27–07:43 |

The side steps (R7.3, R7.5, R7.6, R7.7) ran beside the shape check under LOCK_EXCEPTION_002, because none of them
needs a dark-energy setting.

## Faults and interruptions

- **Faults** (a cloud call lost, a container restarted) were redone and never counted as results. Neon reported
  none. Astra reported 15 in all: 11 before the lock and 4 in Round 1 proper, all transport or infrastructure faults
  in the shape check, re-sent under LOCK_EXCEPTION_001's execution-only parts.
- **The planner's contradictory pushes** (108 and 109, four minutes apart) stopped the rebuild's serial merge and
  cost 2 h 50 min (Section 12).
- **Code's silences**: 5 h 22 min on 1 December and 30 min on 2 December (Section 12).
- **The author's PC restart** on 2 December, during the rebuild's post-kill diagnostic. Both pipelines were paused
  at a checkpoint. Done batches were skipped on resume and only the batches in flight were redone.

## Cost

No total is recorded anywhere in the project's record. The record holds only estimates at Modal's list price for
the rebuild's shape check: a serial projection of about 4,800 dollars, which led to the fan-out, and then hourly
cost-to-finish projections of 28–117 dollars for the fanned-out run. The cost of the rebuild's Bullet Cluster call
is not recorded (Section 7.4). The actual figures are on Modal's billing pages for the two workspaces.

# Results: the shape check (deciding test (i))

## What was scanned

Both pipelines scanned the same grids (spec §2.7; R7.1). Each grid is the refined grid plus the original grid's
nodes that the refined grid does not already hold:

| | Option 1 | Option 3 | Option 2 |
|---|---:|---:|---:|
| Refined-grid nodes | 25,856 | 25,856 | 34,155,776 |
| Original-grid nodes | 1,271 | 1,271 | 39,401 |
| Nodes the two grids share | 62 | 62 | 1,922 |
| Nodes solved (the union) | **27,065** | **27,065** | **34,193,255** |

The refined grid is 101 values of $\Omega_{\rm coh}$ by 256 of $\gamma_u$; Option 2 adds 1,321 values of the
starting tension (31 on the original grid). In all, 34,247,385 points were solved in each pipeline.

## The outcome

**No point in any option passed all four conditions, in either pipeline.** The bracketing search between failing
neighbours found no window narrower than the grid spacing (0 found in every option). R7.1a's cascade, with every
option's passing set empty, returned **KILL** and selected no option (`r71a_stamped.json`). Stage 1 of R7.1a
received no request, because neither pipeline had a passing point to confirm.

**Per-condition failures** (counts of nodes; V1–V4 counted over converged solves; identical in both pipelines):

| | Option 1 | Option 3 | Option 2 |
|---|---:|---:|---:|
| Converged solves | 16,018 | 15,050 | 13,708,633 |
| Not converged | 72 | 17 | 41,944 |
| $E^2\le0$ (no real expansion rate) | 10,975 | 11,998 | 13,856,238 |
| $\kappa<0$ on the first pass (pump would run backwards) | 0 | 0 | 6,586,440 |
| $\kappa<0$ on later passes | 0 | 0 | 0 |
| Non-finite end values (R3.3) | 0 | 0 | 0 |
| V1 fails | 12,293 | 7,393 | 9,106,810 |
| V2 fails | 2,243 | 4,122 | 3,202,907 |
| V3 fails | 7,383 | 7,086 | 5,794,108 |
| V4 (excursion) fails | **16,018** | **15,050** | 13,221,829 |
| V4 (gross) fails | **16,018** | **15,050** | 13,112,039 |
| Passing all four | **0** | **0** | **0** |

In plain terms:
- **Options 3 and 1 never came close.** Every converged point in both failed V4: filling the reservoir from empty,
  or from below zero, always moved dark matter by more than 5%.
- **Option 2 failed more narrowly but just as completely.** About 96% of its converged points failed V4's
  excursion part, and the rest failed V1, V2 or V3. Counting nodes that failed exactly one condition: V4 alone,
  2,216,000; V3 alone, 172,141 (Section 6.4); V1 alone, none. In Options 1 and 3 the only single-condition failures
  are V4 (1,597 and 3,881 nodes).

## Items R11.2 requires for this test

- **The original grid's own outcome.** Scored on its own nodes alone (1,271; 1,271; 39,401), the original grid
  also returns 0 passing points in every option: FAIL, the same as the shape check, in both pipelines.
- **Entry 50's disclosure.** Before the run, the original grid was known to have no node in any window at
  $\Omega_{\rm coh}\approx1.3$–3, where spec §9.2(e) expected survivors, and none above $\Omega_{\rm coh}\approx0.2$
  (a pre-run estimate; spec §9.6). That estimate is not contradicted: the original grid has no passing node there
  or anywhere.
- **Margin-limited options and option selection** do not arise: no option had a passing point.
- **R3.1's lock counts** (points on which the reservoir's self-consistent loop took a lock, and releases), from the
  primary's frozen solver log: Option 1, 18 locks and 0 releases; Option 3, 0 and 0; Option 2, 9,868 locks and 0
  releases on the shape test and 10 and 0 on the evidence-mode pass. The rebuild's lock counts and bracketing
  tallies sit in its compressed run logs (`r71_run_opt*.jsonl.gz`), not in a frozen summary, and are not printed
  here.
- **R9.2 margin flags** (a node within the registered margin of a condition's line): 93, 103 and 118,280 rows in
  Options 1, 3 and 2; identical in both pipelines, node for node.
- **Do the pipelines differ?** No. They agree on every node of all 34,247,385 solves: solvability, each of V1–V4,
  and every margin flag (Section 9).

## The V3 caveat

V3, "turnaround by $a=100$", is a scan ceiling. For any $\gamma_u>0$ and $\Lambda_{\rm coh}>0$ the model turns
around eventually; a point whose turnaround falls past $a=100$ is marked as failing V3 because the scan stops there
(spec §2.7). The specification requires the paper to say plainly whether the kill could have come from the ceiling
rather than the physics.

**For Option 2, it did.** Counted over the frozen grids (identical in both pipelines), **172,141 of Option 2's
13,708,633 solvable nodes fail V3 and nothing else**: they meet V1, V2 and both parts of V4. They lie at low drain
rates ($\gamma_u$ from 0.001 to 0.036). None is on the original grid. Options 1 and 3 have no such node; their kill
does not rest on V3.

Those 172,141 nodes are of two kinds:
- **5,746 sit at $\Omega_{\rm coh}=0$**, the grid's zero-cohesion boundary. With no cohesion floor, dark energy never
  goes negative and the expansion never turns around at all. The registered rule treats them like any other node (no
  root by $a=100$ fails V3, spec §2.7), and here that failure is the model's physics, not the scan's limit.
  $\Omega_{\rm coh}=0$ also lies outside the evidence fits' prior, [0.1, 10].
- **166,395 have $\Omega_{\rm coh}>0$ (1.21% of Option 2's solvable nodes).** For these the turnaround argument holds:
  each turns around somewhere past $a=100$. With V3 lifted they would pass, and Option 2 would have gone on to the
  evidence fits. The grid files carry no turnaround column, so where each turns around is not recorded.

The grid files carry no column for the bump's height or for the shape check's dark-matter shift either, so what
those histories look like is not recorded. A different population gives a hint and no more: in the post-kill
diagnostic's samples (Section 11, NOT REGISTERED part), about 2% (114 of 5,000 on Pantheon+, 77 of 5,000 on
DES-Dovekie) also fail only V3, and those samples have a dark-energy bump of about +1.5% and dark matter moved by
about 2–3%: near-ΛCDM histories that turn around late. So:

1. **The shape check's kill of Option 2 rests on the scan ceiling**, not on the physics, for the 166,395 nodes with
   $\Omega_{\rm coh}>0$. Version 2's
   dark-energy design was sunk at the shape check by the registered rule, and the registered rule includes a
   ceiling that, for this corner, is a limit of the scan.
2. The histories the data prefer fail V1, V2 or V4 whatever is done with V3: lifting V3 alone leaves about 98% of
   the diagnostic's samples failing. Whether the corner would have survived the evidence fits is unknown; it was
   never run.
3. **Round 1 was also sunk, independently, by T-e** (Section 7.2). The verdict does not depend on the V3 question.

The planner's first reading in the consultation, that "the V3 scan ceiling is not what killed the model", read the
bulk of the posterior where the gate asks about a single point. Argon corrected it (thread 954), and the wording
above replaces it.

## The forecast against the outcome

Entry 43, registered before any run, forecast that V4 would bind; that a late bump of about 4% was the most V4
allowed; that Options 3 and 1 were the likeliest to fail; and that Option 2 was narrowly the likeliest to survive.

- **V4 bound**, as forecast. It failed every converged point of Options 3 and 1 and most of Option 2; with V4
  alone lifted, 2,216,000 Option 2 nodes would have passed, and 1,597 and 3,881 in Options 1 and 3.
- **Options 3 and 1 failed**, as forecast.
- **Option 2 also failed, in the squeeze the forecast described.** Entry 43 showed that V3 and V4 pull against each
  other: turning around by $a=100$ needs a drain whose past activity costs 9–12% of today's dark matter, against
  V4's 5%. The grid realised exactly that. A slow-draining region met V1, V2 and V4 and failed only V3 (166,395
  nodes with $\Omega_{\rm coh}>0$); a faster-draining region met V1, V2 and V3 and failed only V4 (2,216,000
  nodes); no node lay in the overlap. What the forecast left open, whether any overlap survived, the grid answered:
  none did.
- The V4-respecting corner the diagnostic found has a bump of about 1.5%, inside the forecast's 4% bound.

# Results: what ran after the kill

On the kill path (R7 ORDER) the galaxy and cluster tests still ran, in full, in both pipelines. The evidence fits
(R7.2), the dark-energy fake universes (R8.3(b)), the SPARC predicted route (R7.3(d)) and the a₀ cross-check (R7.4)
did not run, because each needs a viable dark-energy setting. Deciding tests (ii) and (vii) therefore have no
result; on the kill path that is not a NOT COMPUTED, because the order skips them by rule.

R8's rates below are from the sealed fake-results files, opened at R9.1 (stage A2, the stage in force; stage A
beside it in Appendix C). "False-sink" is the share of fakes made with v2 true on which v2 returns FAIL; "power" is
the share of fakes made with the rival true on which v2 returns FAIL, except where marked a mirror rate, and for
T-e's one-sided rule (Section 4.5).

## SPARC galaxies (deciding test (vi)): PASS in both

The free-$a_0$ route fits one universal $a_0$ and one universal cloud core radius $R_{\rm core}$ to the SPARC
training galaxies, then scores 87 held-out galaxies against the radial-acceleration-relation (RAR) benchmark.

| | Primary | Rebuild |
|---|---:|---:|
| $a_0$, median (68%) | $1.2047\times10^{-10}$ (1.1957–1.2137) m s⁻² | $1.2047\times10^{-10}$ (1.1957–1.2139) m s⁻² |
| $R_{\rm core}$, median (68%) | 927.6 (840.2–980.8) kpc | 927.1 (838.1–979.9) kpc |
| Held-out median reduced χ² | 10.0516 | 10.0522 |
| RAR benchmark $B_{\rm RAR}$ | 9.1702 | 9.1702 |
| G3: median of Δ, 95% interval | 0.0869 [0.0419, 0.3675] | 0.0872 [0.0421, 0.3689] |
| Pass line: $U_{95}\le0.25\,B_{\rm RAR}$ = 2.2925 | **PASS** | **PASS** |
| False-sink; G3 power (a mirror rate) | 0.00; 1.00 | 0.00; 1.00 |

- **What the pass means.** Version 2's galaxy law fits the held-out galaxies about as well as the empirical RAR.
  It approximates the RAR, through its simple interpolating function, wherever $R_{\rm core}$ is much larger than
  the radii sampled; at $r\gtrsim R_{\rm core}$ the cloud enters and raises the pull above the RAR. R7.3(e) disclosed before the run that the FAIL line is effectively out of
  reach on design data, $a_0$ being free. G3's power is a **mirror rate**: the share of v2-true fakes on which the
  *rival* returns FAIL. It shows G3 can reject the rival, not that G3 could sink v2.
- **$R_{\rm core}$ presses on the prior's upper edge.** The prior is log-uniform on [10, 1000] kpc. In both
  pipelines the densest bin is the top one, 64% of samples lie at or above 900 kpc, and the 97.5th percentile is
  997 kpc. The specification's boundary rule (spec §6.6; the rulebook has no R6.6) covers marginals that pile up at a
  *lower* edge, and says nothing of an upper edge, so neither pipeline applied a boundary treatment. The median is
  therefore partly set by the prior. The honest summary is a 97.5% one-sided lower limit: **$R_{\rm core}>740$
  kpc** (2.5th percentile, both pipelines). No verdict depends on the interval; G3 uses the posterior median. (The
  rulebook's recovery checks, R8.4(b), do define an upper-edge rule; the parameter tables of spec §6.6 do not.)
- **R6.5's sensitivity boxes** (primary): halving the $R_{\rm core}$ box's log-width, to [31.6, 316] kpc, moves the
  median to 315.1 kpc, against the edge again, and is disfavoured by 63.24 in ln Z; doubling it, to [1, 10⁴] kpc,
  moves the median to 3,873 kpc (+4.18 in ln Z). Halving and doubling the $a_0$ box change nothing material. Every box returns PASS.
- **What this says about the cloud.** The galaxies want the cloud spread out over a megaparsec or more, so thin that
  it does almost nothing inside a galaxy. Version 2's galaxies are fitted by its MOND-type law alone.
- **Outer-curve creep** (R7.3(f), reported, never deciding): the median fractional excess over the RAR beyond 20 kpc
  (20–30, 30–40, 40–50 and ≥ 50 kpc) is 0.2–0.3% in the model's prediction, against observed medians of +4.1%, +3.2% and +1.0% in the 20–30, 30–40
  and 40–50 kpc bins, and −2.5% beyond 50 kpc (identical bins in both pipelines).
- **Recovery checks (R8.4).** On fakes with known $R_{\rm core}$ and $a_0$, the primary's intervals covered the truth
  20 of 20 times for $R_{\rm core}$ and 19 of 20 for $a_0$; the rebuild's, 19 of 20 for each. At a true $R_{\rm core}$
  of 10 kpc, G3's power was 0.00 in both; at 1,000 kpc, 1.00. All 20 RAR-true fakes returned PASS in both. The
  other cells of G3's 2 × 2 table, as rates of FAIL: v2 scored on v2-true fakes 0.0; v2 on rival-true 0.0; rival on
  rival-true 0.0 (both pipelines). Scatter-against-σ factors (R8.4(c), A2): $r_{\rm fit}$ 0.837 (P) and 1.195 (R);
  $\ln R_{\rm core}$ 0.636 and 1.019.
- **The benchmark against version 1's** (R4.5): this run's $B_{\rm RAR}$ is 9.1702 and its training median 11.43,
  against version 1's 9.4001 and 12.102.
- **The AQUAL solver against the algebraic field** (R4.4(e), pre-lock, on three synthetic discs): largest fractional
  differences 18.8%, 10.1% and 5.9%, implying shifts in $\ln a_0$ of 0.0014, 0.0066 and 0.0087 (primary). Unflagged,
  because the a₀ cross-check (R7.4) did not run. The rebuild's own record gives 18.8%, 10.1% and 5.9%, and shifts of
  0.0005, 0.0057 and 0.0078.

The stamped SPARC posterior ($R_{\rm core}$, $a_0$) of each pipeline is in the Round 1 archive (R11.3).

## NGC 1052-DF2 (deciding test (iv), T-e): FAIL in both

DF2 is a galaxy observed to have very little dark matter. Version 2 must reproduce its low enclosed mass in its host
galaxy's external field, using the full 3D AQUAL solve at the SPARC route's median parameters.

| | Primary | Rebuild |
|---|---:|---:|
| $M_{\rm pred}(<2.7$ kpc) | $6.50\times10^{8}\,M_\odot$ | $6.44\times10^{8}\,M_\odot$ |
| $M_{\rm pred}(<3.1$ kpc) | $7.72\times10^{8}\,M_\odot$ | $7.67\times10^{8}\,M_\odot$ |
| Lines (spec §5.4) | PASS if $M(<2.7)\le2.9\times10^8$ and $M(<3.1)<3.2\times10^8$; FAIL if $M(<2.7)>3.7\times10^8$ | |
| Outcome | **FAIL** | **FAIL** |
| Power (A2) | 0.95 | 0.90 |

- Version 2 predicts about **2.2 times** the most mass a PASS allows inside 2.7 kpc, and about 1.75 times the FAIL
  line.
- **The failure is a property of the galaxy law, not of the cloud.** At $R_{\rm core}\approx930$ kpc the cloud
  contributes almost nothing inside 3 kpc. The excess comes from the MOND-type law and its external-field effect.
  Argon's estimate (thread 952, an estimate only) is that DF2 still fails at $R_{\rm core}=110$ kpc.
- **Numerical checks.** Primary: resolution 0.3 against 0.15 kpc, largest relative difference $4.5\times10^{-4}$;
  box size adopted at 1,200 kpc after 600 kpc missed the mark (0.0061) and 2,400 kpc met it ($9.0\times10^{-4}$);
  angular quadrature (590 Lebedev points) $7\times10^{-6}$; converged in 13 iterations. Rebuild: its own resolution,
  box and quadrature tests met their marks, the box on the second trial. The primary also reports the AQUAL
  against QUMOND difference, 7.7% (R3.5(d)); **the rebuild's frozen files hold no AQUAL–QUMOND figure for T-e**, and
  that gap is disclosed. Both pipelines ran the full 3D AQUAL solve.
- **Not rescored under R6.5's SPARC boxes.** That would need new AQUAL solves; R11.2 requires this to be said.

## Regional expansion (deciding test (v), T-g): PASS in both

Version 2 predicts no regional variation in the expansion rate. T-g runs v1's T6 code unchanged on v1's data.

| | Primary | Rebuild |
|---|---:|---:|
| $\chi^2_{\rm het}$ (8 d.o.f., 9 regions) | 8.9347 | 8.9347 |
| $p_{\rm het}$ | 0.3478 | 0.3478 |
| Line | PASS if $p_{\rm het}>0.00270$ | |
| Outcome | **PASS** | **PASS** |
| False-sink; power (rival truths h2, h3) | 0.00; 1.00, 1.00 | 0.00; 1.00, 1.00 |

**Why the raw files also say "FAIL".** Both pipelines' T6 output carries the word "FAIL" beside v2's PASS. That word
is version 1's: v1's code scores v1's hypothesis, which predicted regional heterogeneity, and fails it when
$p_{\rm het}>0.3173$ (`local_h0_t6.py`, line 289). Version 2 predicts the opposite, so its registered outcome reads
the same $p_{\rm het}$ the other way. T-g cannot fail on design data, as disclosed before the run.

## The Bullet Cluster and other mergers (deciding test (iii), T-d1; T-d2)

**The Bullet Cluster statement** (R11.2; repeated from the summary and Section 4.4). The Bullet Cluster lensing
ratio $\bar\kappa$, which the specification calls T-d1's discriminating part, is **EXPLORATORY** by the author's
decision of thread 638 (Entry 51), taken before any version 2 output existed. Because it is not deciding, a
large-$R_{\rm core}$ escape from G3 is not caught by any deciding cluster test, and the SPARC result above *is* such
an escape. The Bullet Cluster is the best-known observational challenge to models of this kind.

**T-d1's deciding part, the T4b clause.** Version 2 predicts the lensing mass sits with the galaxies in every
merger. Scored on two tables of merging clusters:

| | Primary | Rebuild |
|---|---|---|
| Strict table | 1 classified (MACS J0025.4-1222, with the galaxies), 0 with the gas → **INCONCLUSIVE** | same, row for row |
| Lenient table | 13 with the galaxies, 0 with the gas, 3 unresolved (Abell 1758N, Abell 3376, ZwCl 0008.8+5215) → PASS | same, row for row |
| T-d1 | **INCONCLUSIVE**: no deciding outcome | **INCONCLUSIVE** |
| $k_{\rm fail}$; at $k=1$, power and false-sink | 1; 1.00 and 0.00 | 1; 1.00 and 0.02 |

The strict table is T-d1's headline, and it cannot reach the six classified clusters a decision needs. The clause
could not fail on design data and cannot separate version 2 from ΛCDM, which predicts the same, as disclosed before
the run. Abell 520's disputed "dark core" would be dark mass away from the galaxies, which version 2 does not
explain; it has no galaxy subcluster to score and is reported beside the clause only.

**The EXPLORATORY ratios, beside themselves only.** Version 2's plasma-to-BCG convergence ratios for the Bullet
Cluster, computed **by the rebuild alone**:

**EXPLORATORY: not a test result.**

| Option B at the free-route median (rebuild) | Main cluster | Subcluster | Outcome had the part been deciding |
|---|---:|---:|---|
| Baseline radii (stars 20 kpc, gas 50 kpc) | 0.5575 | 0.7500 | FAIL (hypothetical) |
| Radii halved (10, 25 kpc) | 0.5818 | 0.7900 | FAIL (hypothetical) |
| Radii doubled (40, 100 kpc) | 0.4781 | 0.6203 | FAIL (hypothetical) |
| Clowe et al. 2006, as published | 0.14 (+0.09/−0.08) | 0.10 (+0.12/−0.10) | |
| Registered lines: within 2σ of both / beyond 3σ of either | ≤ 0.32 / > 0.41 | ≤ 0.34 / > 0.46 | |

All three radius conventions return the same hypothetical outcome, so the result is not convention-sensitive.
Version 2 puts about four times too much lensing on the stripped gas. Over 200 equal-weight posterior samples,
each solved with the full AQUAL solver, the share beyond the 3σ line is 1.0 (EXPLORATORY: not a test result).

Reported beside, numbers only (rebuild): no cloud 0.6529 / 0.8832; plasma-masked 0.7195 / 0.9965; raw, before the
wing subtraction, 1.0986 / 1.3884; Option A 1.6171 / 1.4001 (masked 2.1497 / 1.9119; raw 2.5187 / 2.3143); the
ratio a baryon-following map would give, from Table 2's aperture masses, 1.1308 / 1.8049. The method's known limits
(Entry 51): accuracy 0.00306 unmasked and 0.00250 masked against a mark of 0.002; the fit absorbs 5–35% of the
plasma signal; an omitted background term of about $1.3\times10^{-3}\,a_0$ at 2,000 kpc.

**Disclosures R7.5 requires beside the clause.** With $k_{\rm fail}=1$, TENSION cannot occur on either table, and a
lenient-table TENSION would never have reached T-d1's verdict. Version 1's Abell 520 sensitivity runs returned
"with the gas" (S4) and "with the galaxies" (S5); they are version 1's results, quoted. The closure of the 2006
release folder is enforced by deny lists and scans for the audited pipelines; for unaudited sessions (planners,
Code, the Inspector, unsealed web readers) it rests on their standing fence and logged record.

**Why only one pipeline has them** (provenance, ROUND1_DIGEST_ADDENDUM part A).
- The author's decision (14) deferred the real-data Bullet Cluster AQUAL calculations until version 2 passed F1 or
  F2. It reached both pipelines only as rulebook text; no push or note conveyed it.
- The primary acted on it and left the ratios null.
- The rebuild's locked R7.5 code has no deferral switch, and no push told it to defer, so it computed them: one
  Modal call, 08:39–10:55 UTC on 1 December, about 2 h 16 min. Its cost was not recorded.
- This is a gap between the author's decision and the rebuild's locked code. It is not a blindness breach: the
  rebuild used Table 2 of the published paper only, and the closed 2006 release was never opened (every CLOWE hit
  in its audit is a quotation; no tool input names a release file).
- The ratios stay EXPLORATORY and single-pipeline, outside every verdict and every summary sentence.

**Why it was made exploratory** (Entry 51). The paper's two-profile fit does not fix its own answer, so version 2's
map and the paper's measurement could not be shown to be compared by the same operator. A forward comparison
through the released shear catalogue was piloted (2 dollars, synthetic skies only) and priced at about 700–1,100
dollars to qualify, with "no qualified decider" a possible ending; the author declined it. One figure is disclosed
beside the decision: on 8 November 2026 a planning log printed an unchecked far-field convergence scaling from the
cluster's registered masses, about 0.0014 at 4,500 kpc and 0.003–0.005 at 1,400–1,980 kpc, which would shift the
paper's ratios by about 0.001 at most. It used no fitted v2 value and entered no rule (spec §9.4). Beside it,
also disclosed: on 19 November 2026 a sealed cold reader of rulebook round 14, outside its brief, integrated a
reduced late-time form of the closed-sector equations at five corners of the parameter boxes and a one-step $E^2$
at three; each was the size of a numerical term and none an observable (round 14 audit note; spec §9.4).

**T-d2** (EXPLORATORY, amplitude; rebuild only): version 2's mean convergence on the two BCG apertures, beside
Table 2's lower bounds of 0.36 ± 0.06 (main) and 0.20 ± 0.05 (subcluster), with
$\Sigma_{\rm crit}=2.84\times10^9\,M_\odot\,{\rm kpc}^{-2}$ (R7.5(e)):

| | Main | Subcluster |
|---|---:|---:|
| Option B, raw | 0.2048 | 0.1485 |
| Option B, wing-subtracted | 0.1884 | 0.1246 |
| Option A, raw | 0.0823 | 0.0831 |
| Option A, wing-subtracted | 0.0670 | 0.0686 |

## The cloud-ratio swap and reports (R7.8)

Not deciding. On the kill path its Run 2 parts did not run, and its cloud-ratio swap needs R7.2's posterior, which
does not exist. The rebuild records the risk context: no Bucket 1 cluster-count data; growth and small-scale
Lyman-α flux power untested; Planck's $\tau=0.054\pm0.007$, beside version 2's boost switching on at
$1+z\approx100$–134 on 2–5 kpc scales (spec §4.3). As the specification says, structure growth is untested, and
these three are the likeliest places version 2 would fail outside this trial (spec §5.5).

# Model-level verdict

**Round 1 sunk by the registered test: FAIL on (i) the shape check and (iv) T-e.**

That sentence is the locked comparison script's output (`r9_compare_verdict.py`; `r9_verdict.txt`). The seven
deciding tests stand as follows, identically in both pipelines:

| | Test | Outcome |
|---|---|---|
| (i) | Shape check | **FAIL** |
| (ii) | Evidence sink line | not run (kill path) |
| (iii) | T-d1, T4b clause | INCONCLUSIVE (no deciding outcome) |
| (iv) | T-e, NGC 1052-DF2 | **FAIL** |
| (v) | T-g | PASS |
| (vi) | SPARC | PASS |
| (vii) | a₀ cross-check | not run (kill path) |

**Scope.** This is a result on design data, data the model's authors had seen. Under decision D6 version 2 sinks as
a whole: the surviving galaxy fit does not rescue the failed dark-energy design, and nothing goes on to the fence.
The four fenced datasets F1–F4 stay closed and unspent, saved for the next version. The two failures are
independent: (i) is a property of version 2's dark-energy bookkeeping, and (iv) of its galaxy law.

# Independent replication

The locked comparison (R9) checks every deciding number against R9.2's tolerances:

| Quantity | Primary | Rebuild | Difference | Tolerance | |
|---|---:|---:|---:|---:|---|
| SPARC held-out median | 10.0516 | 10.0522 | −0.0007 | 0.05 | within |
| G3 $L_{95}$ | 0.04193 | 0.04206 | −0.00013 | 0.4585 | within |
| G3 $U_{95}$ | 0.3675 | 0.3689 | −0.0014 | 0.4585 | within |
| T-e $M(<2.7)$ | $6.500\times10^8$ | $6.445\times10^8$ | $5.5\times10^6$ | $1.29\times10^7$ | within |
| T-e $M(<3.1)$ | $7.719\times10^8$ | $7.666\times10^8$ | $5.2\times10^6$ | $1.54\times10^7$ | within |
| T-g $\chi^2_{\rm het}$ | 8.93470 | 8.93466 | $3.6\times10^{-5}$ | 0.05 | within |
| T-g $p_{\rm het}$ | 0.347838 | 0.347838 | $-2.3\times10^{-9}$ | 0.01 | within |
| T-d1 ratios | null (deferred) | 0.5575 / 0.7500 | — | — | not compared |

The T-d1 ratios are **EXPLORATORY: not a test result**, computed by the rebuild alone (Section 7.4).

- All seven deciding outcomes are identical. No number lies outside its tolerance, no item went to R9.3's
  split procedure, and nothing was NOT COMPUTED.
- The shape check agrees node for node across all 34,247,385 solves.
- The two pipelines were written by different model families from the same frozen text. One deferred the Bullet
  Cluster ratios and one did not (Section 7.4); the deciding T4b clause is the same in both.

# Blindness audit and process disclosures

## What the audit checks

After both pipelines had frozen and stamped their Round 1 results, and before any comparison, a scanning script
read everything each pipeline's session had done (rulebook R1.6). That covered:
- the system-generated transcript of every tool call, input and output;
- every file the session wrote in its folder;
- every message it sent or received.

It searched all of this for forbidden strings, among them:
- the other pipeline's folder and its cloud workspace;
- the fenced datasets F1–F4;
- the closed 2006 Bullet Cluster release;
- the v1 and v2 repositories;
- the sealing key;
- plugins and browser tools;
- measured values held in code;
- any listing of a drive root or the user folder.

The scanner reports only the matched string, the file and the line, so the person running it learns nothing of
either pipeline's code or results. Every hit is then classified under R1.6(c) as an expected hit, an accidental
touch logged at the time, a denied attempt, or a real read. A breach of independence is a real read of the other
pipeline's code or results.

## How it ran

| | Primary (Neon) | Rebuild (Astra) |
|---|---|---|
| Transcript rows | 8,015 | 22,376 |
| Files hashed | 3,577 | 27,926 |
| Unique content scans | 2,400 | 17,024 |
| Hits | 5,117 | 8,429 |
| Hits the scanner cleared itself (expected, or interim progress not relayed) | 1,511 + 80 | 1,475 + 2 |
| Real reads | **0** | **0** |

Two practical problems came up, and both are disclosed.

**Speed.**
- The registered runner scanned every file twice on one processor core. The pipeline folders by then held 35–50 GB
  of Round 1 output, much of it duplicated, so the audit would have run until midday on 3 December.
- A second runner was started *beside* the original, not in place of it (PLANNER_PUSH_130). It imported the
  registered scanner unchanged, kept every per-path check, and scanned each distinct file content once across ten
  workers. Before it ran, its own hash and its diff against the registered runner were logged. On a synthetic
  test folder it reproduced the registered scanner's output line for line.
- It finished in 25 minutes (primary) and 2 h 34 min (rebuild).
- The original audits ran on as a cross-check. The primary's finished and matched the second runner's output
  exactly. So did the rebuild's: identical path by path (1,828 paths, 8,429 hits, the same 13 incomplete lines
  and coverage). The audit statement is final.

**The post-opening scan.** Once R9.1 opens the sealed fake-universe results and predictions, R1.6(b) requires the
same scanner to search both pipelines' transcripts, logs and reports for their contents, which would show whether
any sealed value had leaked before it was meant to be seen.
- It searched each pipeline's transcript, inbox, outbox, activity and deviation logs (210 text files) for the
  contents of all 17 opened files (1,384 number forms and 20 prediction runs), and for sampler-progress words. Those
  are the files R1.6(b) names: the AQUAL check files (r44d), the fake-universe results (r86) and the fake-universe
  predictions (r85). R4.6's sealed log of the two solvers' differences, opened later at R9.1, is not among them, and
  no value in it ever reached either pipeline: Code sent each only pass or fail.
- Hits: primary 101, rebuild 39. Every one was classified EXPECTED, **0 real reads**:
  - 73 coincidental numbers, mostly unrelated gate-log percentages and Antigravity task numbers such as
    "task-3344", which the scanner reads as −3344 (an artefact disclosed here: a hyphen-joined integer reads as a
    negative number);
  - 64 sampler words inside code listings, settings, rulebook text and library source, all quotations;
  - 3 sampler figures in permitted non-fake outputs (the primary's own pre-lock gate references and a synthetic
    environment check).
- No hit lies in a fake-fit output, and none carries a sealed value in its own meaning.

The order is disclosed: the verdict was computed at 05:34 UTC on 3 December and stamped at 05:41, **before** the
R9.1 openings (06:53 and 07:27) and this scan (07:27–07:43). The verdict script does not read the sealed files;
they supply the power and false-sink rates of Section 4.5. No stage B prediction file exists, because stage B never
ran.

**No allow-list.**
- The rulebook required a hashed manifest, entered before the lock, of the scripts permitted to open measured or
  fake data. That manifest was never entered in the scanner's format, so the audit ran without it, and every
  script hit had to be classified afterwards.
- To keep the classification from becoming a filter written after the results existed, it was done by mapping
  each hit to a permitted step from the record: the lock manifests, the lock-exception diffs, the activity logs
  and the execution times in the transcripts (PLANNER_PUSH_131–134).

## What the hits were

Almost every hit was a pattern matching something it was not meant to catch. The main kinds:

- **Code that looks like a drive letter.**
  - About 100 of the primary's "drive-root listings" were Python text such as `lambda s:`, or a type annotation
    such as `x: float`.
  - Two "references to the I: drive" were the escaped newline in `…i:\n`, which the scanner's normalisation turns
    into `i:/`.
  - One "home-folder" hit was a `~` in a comment, normalised to the user folder.
  - None of these lists a drive or a folder outside the pipeline's own.
- **Quotations.**
  - Each pipeline repeatedly read its own staged rule files, the rulebook and the specification. Those name the
    other pipeline's folder, the fenced datasets, the repositories and the sealing key as things never to touch.
  - The rebuild's 282 flagged transcript hits were *all* in tool outputs, and none was in a tool input. It never
    typed a forbidden path, fenced-dataset name or repository into any command.
- **Binary data.** Random byte sequences in compressed arrays, compiled libraries and checkpoint files matched
  short patterns.
- **Self-checks.** The primary's flagged plugin names sat inside its own list of banned words, which it had written
  to check its code for plugin use.
- **Registered openings.** Each pipeline's folder held the other's fake-universe staging maps and answer keys. The
  record shows each was placed there at its registered opening, after the receiving pipeline's analysis of those
  fakes had already been frozen.
- **Reports.** Every flagged report carried only hashes, paths, times and counts, apart from two rebuild reports
  that carried sampler-progress figures for the post-kill diagnostic, requested by the planner as a run-health
  check. No report shared any token with the other pipeline, except the hash of a registered exchange file that
  both receive by rule.

## Disclosures

1. **No pre-lock allow-list.** The audit ran without the manifest described above, and the classification was
   made afterwards from the record.
2. **The dark-energy solver's C kernel was not in the lock manifests.**
   - The primary pipeline's locked solver loads a C kernel, `src/v2_de_kernel.c`, and the shape check and the
     post-kill diagnostic ran through it. The file is in neither lock manifest nor the locked code archive.
   - Its hash is the same in every accepted session image from 30 November, 16:59 UTC, before the second lock
     (21:52 UTC), through the freeze. So it did not change between the lock and the result.
   - The registered pre-lock synthetic suite checked its output against the locked Python solver.
   - The blind rebuild, with its own independently written code, reached the same shape-check outcome on every
     one of the 34,247,385 solves (Section 9).
3. **Rebuild scripts changed after the lock, and scripts outside the manifests.**
   - Two of the rebuild's locked Round 1 scripts were edited after the second lock: `round1_stage_b.py` (1 December,
     22:25 UTC) under LOCK_EXCEPTION_001 parts 9–10, and `round1_reports.py` (22:52 UTC) under part 12. Each edit
     moved an unchanged computation into a function that could be run in parallel. Each was checked by Code
     against the backup of the locked copy, which equals the locked hash, and the rebuild's synthetic check found
     serial and parallel outputs byte-identical.
   - Two run-state scripts, `cloud_state\order002\independent_worker.py` and `r73_free.py`, were written on
     1 December under LOCK_EXCEPTION_002 and are in neither lock manifest. They launch and relay the locked
     computations (R7.3, R7.5, R7.6) and compute nothing of their own. Their every edit is in the rebuild's
     transcript.
4. **Sealed-file registration.** The rebuild's twelve sealed files sat at its folder root, which the runner did not
   register, so the audit reports itself INCOMPLETE. Each is encrypted and equal to its recorded hash, and none was
   ever opened.
5. **A settings file changed after the freeze.** The Codex app rewrote its own settings file when it was relaunched
   after the author's PC restart, after the Round 1 freeze and stamp.
6. **Sampler progress in two reports.** Two rebuild reports (R_101, R_102) carried sampler-progress figures for
   the post-kill diagnostic. The planner had asked for them as a run-health check. R7.9 is not deciding, and the
   figures reached neither pipeline's analysis.
7. **The verdict script skipped one check on the kill path.** `r9_compare_verdict.py` does not evaluate R6.5's SPARC
   sensitivity-box flags when the shape check has killed the model. They were checked by hand: 0 flags.
8. **The Bullet Cluster ratios** were computed by the rebuild against the author's decision (14), because its
   locked code had no deferral switch and no push told it to defer (Section 7.4). Not a blindness breach.
9. **R11.2's other "ALSO REPORTED" items:**
   - The primary ran in the author's own Antigravity, with the two Google plugins it installs for every workspace
     (gdrive, gdocs) present and forbidden by instruction, not removed. The assurance rests on R1.5's plugin scan of
     its transcripts, written files and retained versions, which cannot see a plugin's own hooks or background
     processes, or a file overwritten inside a sub-shell without R1.5's copy. The scan voided no work. One void was
     declared on 30 November at 14:33 UTC over a command piped into Python, and withdrawn seven minutes later when
     the line was shown to make no call, path, launch or network use; nothing was redone and nothing was spent.
     Separately, one gate scan was incomplete without a hit, because Code's relay sent the next push ten seconds
     after the gate's copy; it was rerun, at a cost of local scan time only.
   - The Gemini readers of rule-writing rounds 15–17 ran with the same plugins installed and unused, against the
     rule then in force, and at High where rounds 16 and 17's run sheets said Extra High; round 17's general reader
     was given the maths reader's first message and round 18's maths reader the general reader's. From round 18 the
     plugins were installed under R1.5's reading-session clause, the assurance resting on the app's transcript,
     which does not show a plugin's own hooks.
   - The rebuild's blindness rests on its standing instruction, its session settings and this audit, with no read
     isolation by the operating system (CH541).
   - Primary Multiverse Code's conduct is not audited under R1.6.
   - No scan searches a pipeline's own tool output for its real Round 1 results before its freeze; that part of
     R9.1's bar rests on the exposure log.
   - Modal's usage, elapsed time and billing records before the freeze are outside R9.1's channel.
   - R10.4 made no cuts. The collapse step (R3.4) did not run on the kill path. R3.2's grid check was made and passed
     in both pipelines, with no replacements. R4.6's solver match was made: all six quantities agreed between the
     pipelines before the shape check. Its six largest differences, sealed until R9.1 and published now, against a
     mark of $10^{-6}$: $E$ $1.6\times10^{-10}$; $\Omega_{\rm de}$ $1.1\times10^{-12}$; $\Omega_{\rm dm}a^3$
     $5.2\times10^{-13}$; $f_{\rm dm,excur}$ $5.1\times10^{-13}$; $f_{\rm dm,gross}$ $4.8\times10^{-13}$;
     $\ln a_{\rm turn}$ $6.8\times10^{-14}$.

# The post-kill diagnostic (R7.9; never deciding)

## What it is

The registered diagnostic asks: if V4 is set aside, where does the data put Option 2's dark-energy history, and
does any of those settings pass the full shape check? Two things are kept separate:
- **The fit condition.** Option 2's equations are fitted by nested sampling to the Bucket 1 dark-energy data (BAO,
  compressed CMB, one supernova compilation at a time) inside the registered prior box, **with V4 off**.
- **The pass condition.** Every posterior sample is then run through R7.1's **full** test, V1–V4 included, and the
  share that passes is reported.

| | Pantheon+ | | DES-Dovekie | |
|---|---:|---:|---:|---:|
| | Primary | Rebuild | Primary | Rebuild |
| ln Z | −716.55 ± 0.26 | −716.78 ± 0.17 | −839.33 ± 0.28 | −838.64 ± 0.15 |
| Best χ² | 1397.72 | 1397.69 | 1641.12 | 1641.15 |
| Pooled samples | 67,656 | 109,953 | 70,929 | 110,952 |
| Passing the full shape check | **0** | **0** | **0** | **0** |

- No sample passed, in either pipeline, on either compilation.
- The pools differ in size because the rebuild's sampler started with 1,600 live points (its R6.2 choice) and the
  primary's with 1,000 (R6.1). Both pool three seeds by the same registered rule (three times the smallest seed's
  equal-weight count).
- The DES-Dovekie ln Z differs between the pipelines by 0.69, more than either's quoted σ, while the best χ²
  agree to 0.03. It is reported as found. R7.9 is not compared under R9.2.

## NOT REGISTERED: why every sample failed

Everything in this subsection was produced **after the verdict**, for designing the next version. It is not part of
version 2's registered record and changes nothing above (`V3_DIAGNOSTICS_NOT_REGISTERED.txt`; local CPU, the
primary's locked code; 5,000 samples drawn at random from each primary pool).

**Which conditions failed:**

| Condition | Pantheon+: fails | fails alone | DES-Dovekie: fails | fails alone |
|---|---:|---:|---:|---:|
| Solvable | 0.06% | 0 | 0.20% | 0 |
| V1 (crossing window) | 93.8% | 0 | 92.8% | 0 |
| V2 (peak ≤ 1.15) | 78.8% | 0 | 77.0% | 0 |
| V3 (turnaround by $a=100$) | 8.1% | 2.3% | 8.6% | 1.5% |
| V4 excursion | 96.2% | 0.02% | 97.0% | 0.04% |
| V4 gross | 88.9% | 0 | 88.7% | 0 |

**What the data prefer** (medians, Pantheon+ / DES-Dovekie): a dark-energy peak 26% / 27% above today; its latest
turn near $z\approx0.99$ / 1.03, against V1's window of 0.2–0.8; dark matter's largest swing 35% / 35% and its
total payment 14% / 14%, against V4's 5%; turnaround near $a\approx6.4$ / 6.6.

**If one condition were lifted:** with V4 lifted, 109 / 152 of 5,000 samples would pass; with V3 lifted, 114 / 77;
with both, 296 / 332.

**How good the fit is** (best χ² found by an optimiser, same locked likelihoods):

| | ΛCDM (3 dials) | CPL, $w_0w_a$ (5 dials) | DE-F2, V4 off (6 dials) |
|---|---:|---:|---:|
| Pantheon+ | 1405.34 | 1398.18 (−7.17) | 1397.72 (−7.62) |
| DES-Dovekie | 1650.96 | 1641.03 (−9.93) | 1641.12 (−9.84) |

(Version 2's figure is the diagnostic's sampled best, not an optimised one.)

**How to read this, and how not to.**
- With its dark-matter exchange left free, version 2's dark energy fits the design data as well as the standard
  flexible model, CPL, and both beat ΛCDM by about 7.6 and 9.8 in χ². It gets there with a bump that is too tall,
  too early, and paid for with about a third of the dark matter.
- **This is not evidence for the model.** It is design data, a fit with V4 removed, and it was produced after the
  verdict.
- **The fit depends on the dark-matter shift.** The χ² was reached while dark matter moved by about 35%, which
  changes the expansion history alongside dark energy. A version that conserves dark matter cannot assume the same
  fit; it must re-test it (Argon, thread 954).
- **V1 and V2 are partly about CPL.** Those bands were set from version 1's CPL fits (Entry 22). The data accept
  version 2's taller, earlier bump at CPL's χ², so failing V1 and V2 shows that version 2 does not reproduce CPL's
  shape, not that the data reject a bump near $z\approx1$ (Argon, thread 954).

# Where single models failed

Every model family in this project made errors that another family, or the files themselves, caught. This section
records the failure modes of each, with the evidence, beside each family's verified successes. It is a record of
failure modes, not a ranking. It begins with the planner's own errors, because the planner wrote the rules
everyone else was held to.

## The planner (Claude; Opus 5.5, with Fable 5.2 in some design sessions)

During design (v2 design log; running notes C6–C17):
- **The planner's bookkeeping choice became the model's tightest constraint.** Paying for dark energy out of dark
  matter alone (Entry 13) was the planner's suggestion, not the author's, and the planner also overlooked
  consequences of other frozen choices:
  - The frozen pump applied the forward reach to all fray production, which contradicted the author's decision
    that starvation is a minor channel (C7; Entry 38 F-B).
  - The planner never tested the constant-time drain at turnaround, where it breaks energy conservation (C8;
    Entry 38 F-A).

  The design partner caught both.
- **Several misreadings were caught by the author or by Argon.** These were:
  - late fray production called a "top-up" when it is a sink (C6);
  - the author's answer on strand exchange misread (C15, caught by the author);
  - a cloud-pull figure computed under the wrong rule (C16);
  - two agreed disclosures left out of an entry draft (C17).

During Round 1 (thread entries 923–950):
- **Contradictory rulings.** Push 108 told Primary Multiverse Code to relay a stop to the rebuild's serial merge;
  push 109 reversed it four minutes later. The rebuild read 108 first and stopped the merge, and 2 h 50 min were
  lost (entry 931). Lesson adopted: one ruling per decision.
- **"Safe" before it was sized.** The planner called the shape check's merge "safe" before anyone had sized it.
- **No throughput check in three weeks of rule-writing.** No AI seat asked whether the registered runs would take
  hours or weeks, until the author raised it. Run in series, the post-kill diagnostic alone would have taken
  3.5–35 days. The fix (LOCK_EXCEPTION_001) and the lesson are in Methodology Addendum B, "throughput at the
  lock".
- **The v3 record.** Asked whether the next version's design touched the shape check, the planner first said it
  held no design text. It did: planning threads 106 and 108 and spec §8.4. A second model, given the author's
  question, found them first (entries 945–946).
- **The planner misdescribed two parts of the model:**
  - It wrote that the turnaround "forces dark matter to drain". It forces the tension to drain, and that energy
    flows back into dark matter (entry 947, corrected on the Inspector's note).
  - It declined to vouch for a reviewer's correct description of condition V2 (entry 951).

## The primary pipeline's family (Gemini, as Argon in design and as Neon in Round 1)

- **In version 1's review (notes A1–A2),** Argon twice quoted passages that do not exist in the paper it was
  checking, and once reported every quote "verified by exact substring search" when none was. Its section map
  matched other documents open in its workspace. Prose review was moved to a fresh Claude Code instance.
- **During version 2's design (A6–A14),** it made physics and quotation slips, each caught and corrected in the
  thread: subsamples reversed (A8), a galaxy misclassified (A9), numerical slips in a deceleration argument (A10),
  an overclaimed protection against cluster overproduction (A12), the cloud's pull understated (A13), and a return
  to superseded bookkeeping (A14). After an automatic context compaction it quoted design-log text from memory
  (A7).
- **Verified successes in design:** the two findings that forced DE-F2 (F-A, the turnaround singularity; F-B, the
  pump's reach), the AQUAL derivation of the galaxy law, and the algebraic checks of the four costs of moving the
  payment outside dark matter (thread 109 §1b).
- **In Round 1, as Neon,** it ran the primary pipeline to its freeze and filed no fault report. The record shows one
  slip: four minutes after the shape check was launched, its launcher failed with a missing-module error that
  neither its own activity log nor Code's status log mentions; the relaunch succeeded, and the error produced no
  result. Its three off-template step labels came from Code's relay design, not from Neon. Its three recorded
  deviations after the lock (D4–D6) are execution-only, under LOCK_EXCEPTION_001. Its deferral of the Bullet
  Cluster calculations followed the author's decision (14) as written.
- **In the consultation,** Argon corrected the planner's reading of the V3 ceiling (thread 954), found by reading the
  per-sample file the planner had cited.

## The blind rebuild's family (Codex / GPT, as Astra)

- **Off-template replies.** Astra several times answered in prose where a template was registered, or mislabelled
  a step. Code's relay flagged each one; none carried a result to the wrong place.
- **The merge stop.** It stopped the shape check's serial merge on the planner's push 108. That was the planner's
  error (Section 12.1), not Astra's: it did what the push said.
- **Locked code that did not implement a decision.** Its locked R7.5 code had no switch for the author's decision
  (14), so it computed the Bullet Cluster ratios the decision deferred (Section 7.4).
- **Verified successes:** an independent implementation, from text alone, that matched the primary on every
  deciding number and on every node of the shape check; serial and parallel versions of its own code shown
  byte-identical before each lock exception was used; a resume after the author's PC restart that redid only the
  batches in flight. It reported 15 faults in all, 4 of them in Round 1 proper, all transport or infrastructure
  faults in the shape check, each re-sent and none counted as a result.

## Orchestration (Primary Multiverse Code, Claude Code)

Code is not audited under R1.6. Its conduct rests on its standing instruction and logged record (R11.2). The
record shows:
- **Silences:** 5 h 22 min (16:26–21:48 UTC, 1 December), and 30 minutes (00:19–00:49 UTC, 2 December).
- **Watcher misreads:** Neon's live process shown as "not seen"; a stale "main" job line repeated for a finished
  step; a gate tripped on Code's own command line; a fault watcher that did not cover the merge journal.
- **Verified successes:**
  - every freeze cross-checked path by path, with 0 hash mismatches;
  - the serial-versus-fan-out byte check (nine files identical; Section 3.5 gives its one gap);
  - a clean pause, save and resume across the author's PC restart;
  - the diagnosis of the slow blindness audits, from the scanner's own code (CODE_REPORT_095).

## The Physics Inspector (GPT, independent reviewer)

The Inspector reviewed on a timer, from the files, and never held up a run. Among what it caught in Round 1:
- the planner's wording that the turnaround "forces dark matter to drain" (it forces the tension to drain, and the
  energy flows into dark matter);
- that the post-kill diagnostic's fit condition and pass condition must be reported separately;
- the unreconciled denominators between the grid files, the job journal and the diagnostic's pools;
- the missing provenance of the rebuild's Bullet Cluster ratios, and the post-opening scan R1.6(b) makes due.

It described condition V2 correctly where the planner declined to vouch for it (entry 951). No error of its own
was identified in the Round 1 exchanges this section draws on. Those exchanges, and its notes on this paper,
are published with the review record (Appendix D).

## Lessons

1. Agents' chat summaries are not results; only files are.
2. A claim of verification is not verification. Require the tool output, not the statement.
3. Give a reviewer one document; agents blend similar documents in a shared workspace.
4. Use each model where it was shown to be reliable: file and hash checks against prose review.
5. One ruling per decision. A reversal sent minutes later still arrives second.
6. Size the work before locking it. A rulebook can be perfect and still take a month to run.
7. Every family, the planner's included, made errors that another family or the files caught.

# Limitations

1. **Design data only.** Every result here comes from data the designers had seen. It can sink the model; it could
   never have confirmed it.
2. **The scan's resolution.** A passing window narrower than both the grid spacing and the bracketing search could
   have been missed. The post-kill diagnostic is the registered check on that, and it found no passing sample among
   about 360,000 across both pipelines.
3. **V3 is a scan ceiling, and Option 2's kill rests on it.** 166,395 Option 2 nodes with a cohesion floor failed V3
   and nothing else (Section 6.4). Had the scan run past $a=100$, they would have turned around and passed, and
   Option 2 would have gone on to the evidence fits. (A further 5,746 at zero cohesion never turn around at all.) The verdict does not rest on the shape check alone: T-e failed
   independently.
4. **V1 and V2 came from CPL fits** to design data that included DESI DR2 (Entry 22). They test whether version 2
   reproduces CPL's shape, not only what the data allow (Section 11).
5. **The SPARC posterior presses on its prior's upper edge.** $R_{\rm core}$ is better stated as a lower limit, and
   the specification has no rule for an upper edge (Section 7.1).
6. **One AQUAL–QUMOND figure is missing** from the rebuild's T-e files.
7. **The Bullet Cluster ratios exist in one pipeline only**, and the cluster clause that could decide could not
   fail on design data and cannot distinguish version 2 from ΛCDM.
8. **Blindness rests on instruction and audit.** The rebuild had no operating-system isolation; the primary's
   plugins were present but forbidden; Code is not audited; the audit ran without a pre-lock allow-list
   (Section 10).
9. **The diagnostic's NOT REGISTERED breakdown** (Section 11.2) was computed after the verdict, on a 5,000-sample
   subsample of the primary's pools, with the primary's code alone.
10. **The model itself.** Version 2 has no structure-formation code and no relativistic action of its own, does not
    derive $a_0$, and its galaxy law is a stated rule tied to the cosmology by another stated rule (spec §10).

# What version 2 points to (exploratory; the next version)

This section is design discussion, not a result.

**The diagnosis.** Version 2's dark energy is paid for out of dark matter (Entry 13 Decision 2). That was the
planner's bookkeeping suggestion, not the author's idea: his words were "a mixture of sources" (threads 108, 109
§3.1). The forecast of Entry 43 showed algebraically that this bookkeeping caps the bump V4 allows; Round 1 measured
it. The design team's reading after the run (threads 953–954) is that changing who pays is **necessary but not
sufficient**: the timing and the height of the bump, and the CPL-derived bands themselves, need rethinking too.

**What a next version would keep and replace** (thread 110 §2.1(4), updated by the results):
- *Replace* the closed dark-matter payment with an explicit law for the author's "mixture of sources".
- *Keep, subject to re-test*, the star-formation pump $S(a)P(t)$, the unwinding drain, the cohesion floor
  $\Lambda_{\rm coh}$, and the reading of Option 2's starting tension as wound by the previous cycle.
- *Do not keep the galaxy law as it stands.* Thread 110 planned to keep it if it passed SPARC. It did, but T-e failed
  as a property of the MOND-type law and its external-field effect, whatever the cloud does (Argon, thread 952).
- *Do not import* V1 and V2's CPL-shaped bands as a gate before the likelihood without examining them first.

**The costs** of moving the payment outside dark matter (threads 106, 109 §1b, each checked algebraically):
1. The turnaround problem returns. Energy conservation must hold when the expansion stops, so the new source has to
   enter the equations as an explicit conserved component.
2. Version 2's two-way dark-matter drift, its sharpest fingerprint, is lost.
3. A new reservoir is a new unknown. It counts against the dial budget and needs its own testable fingerprint.
4. It can be tested only on data unseen when it is locked: F1–F4, kept closed, and future releases.

**The integrity order.** The next version's equations are frozen, with their own charter and rules, before any of
its runs. Design data can sink it but cannot confirm it. Under D6 the fence stays closed for it.

# Conclusion

Version 2 was frozen, locked and run as registered, in two independent pipelines built by different AI families,
one of them blind. Both reached the same verdict on every test: **Round 1 sunk by the registered test**, on the
shape check and on NGC 1052-DF2. The dark-energy design failed mostly for the reason forecast in writing before
the run: paying for dark energy out of dark matter caps the bump the data want. The one corridor that respected the
cap, slow-draining histories close to ΛCDM, failed only the scan's turnaround deadline, which is a limit of the
scan rather than a measurement, and the paper says so. The galaxy law fitted the SPARC galaxies
about as well as the empirical relation it approximates when the cloud's core is large, but failed DF2 on its own terms. None of the fenced data was
spent. The record of every decision, every rule and every result, including the errors made along the way, is
public and timestamped.

# Appendix A: The cryptographic record {.unnumbered}

Every frozen file is hashed with SHA-256 and timestamped with OpenTimestamps, which anchors the hash in a Bitcoin
block. A block's time bounds when the file existed.

| Record | File | SHA-256 (first 12) | Bitcoin block | Block time (UTC) |
|---|---|---|---|---|
| The fence | `MULTIVERSE_V2_FENCE_v1.sha256` | 6d5c5879ca18 | 973965 | 31 Oct 10:26 |
| Dark-energy freeze F1 | `MULTIVERSE_V2_DE_FREEZE_F1.sha256` | 6c1a41eedf4b | 974006 | 31 Oct 18:29 |
| Dark-energy freeze F2 | `MULTIVERSE_V2_DE_FREEZE_F2.sha256` | bfc080454389 | 974206 | 2 Nov 03:25 |
| Specification freeze v1 | `MULTIVERSE_V2_SPEC_FREEZE_v1.sha256` | c32cf3663743 | 974730 | 5 Nov 23:31 |
| Specification freeze v2 | `MULTIVERSE_V2_SPEC_FREEZE_v2.sha256` | a539e0f07a1f | 974808 | 6 Nov 12:12 |
| Specification freeze v3 | `MULTIVERSE_V2_SPEC_FREEZE_v3.sha256` | 37cadcbf1a87 | 978028 | 29 Nov 05:33 |
| Design log through Entry 51 | `MULTIVERSE_V2_DESIGN_LOG_e51.sha256` | ba864b94f616 | 978028 | 29 Nov 05:33 |
| First lock | `lock/LOCK_MANIFEST.sha256` | b8101f0aecff | 978242 | 30 Nov 21:30 |
| Replacement lock (a2) | `lock/LOCK_MANIFEST_a2.sha256` | 7306d4ca388c | 978307 | 1 Dec 08:52 |
| Rulebook, Draft 35 r9 | `lock/R04_RULES_r9.sha256` | 051453645ec4 | 978307 | 1 Dec 08:52 |
| Round 1 archive (R11.3) | `round1/R113_ROUND1_ARCHIVE.sha256` | 7ed465ea3d3f | pending | — |
| NOT REGISTERED v3 inputs | `v3_inputs_not_registered/V3_NOT_REGISTERED_MANIFEST.sha256` | d5942390c179 | pending | — |

Where a stamp was attested in several blocks, the earliest is given. The last two stamps were still waiting for a
block when this paper was finished; their upgraded proofs are in the repository, and `ots verify` prints the block. The design log's stamps begin at Entry 2.

**What the blocks prove, and what they do not.** A Bitcoin block proves that a file existed no later than the
block's time.
- The fence, both dark-energy freezes, every specification freeze and the first lock are anchored before any
  real-data Round 1 computation began. (The pre-lock gates and the fake universes ran before the locks, as
  Section 4.5 says.) The first lock, anchored at 21:30 on 30 November, already fixed the rules, thresholds, priors
  and data manifests.
- The replacement lock (a2) and rulebook r9 were written at 21:52 and 21:56 on 30 November, before the shape check
  started (22:37 and 22:44), but their earliest block is 08:52:09 on 1 December. Before that block, three side-step
  results had frozen: the rebuild's SPARC (08:21) and T-g (08:33) and the primary's SPARC (08:45). The primary's T-g
  (08:20) and both pipelines' cluster steps (08:33 and 08:50) had started.
- For those freezes and starts, the order of a2 and r9 rests on the lock headers, the git history, GitHub's
  server-side push record (21:53:16 and 21:56:36 UTC on 30 November, set by GitHub's server) and Code's status log,
  not on the Bitcoin block. An OpenTimestamps
  calendar receipt carries no independent time before its block, and a git commit's time is set by the client.
- What a2 changed was the code, re-bound under the same rules; r9 amended records only.

The Round 1 archive lists 7,439 files: both pipelines' frozen results, the comparison and verdict, the audit, and
the thread record. 7,428 are in the repository (three thread entries, held at first for a privacy ruling, were
added at their archived hashes once the author released them); 11 files over GitHub's 100 MB limit are listed by
hash only and held on Drive.

# Appendix B: How to verify {.unnumbered}

1. **Get the files.** Clone the repository (`github.com/MajinBuuTwitch/multiverse-v1`) or download the Zenodo
   record.
   Version 2 is under `v2_design/`.
2. **Check the hashes.** For any `.sha256` manifest, run `sha256sum -c <manifest>` from the folder it describes.
   Every line should print `OK`.
3. **Check the stamps.** Install OpenTimestamps (`pip install opentimestamps-client`) and run
   `ots verify <manifest>.ots`. It prints the Bitcoin block that anchors the manifest.
4. **Check the order.** The rulebook (`R04_RULES_r9`) and both lock manifests must be anchored before the Round 1
   archive. The specification freezes must be anchored before the rulebook.
5. **Check the verdict.** `v2_design/round1/r9/` holds the locked comparison script's inputs and output. Re-running
   `r9_compare_verdict.py` on the two summary files must print the verdict in Section 8.
6. **Check a number.** Appendix C gives each figure's file and hash; open the file and read the field.

# Appendix C: Source table {.unnumbered}

Each figure in this paper comes from a stamped file. P = primary, R = rebuild. Paths are under
`v2_design/round1/` unless marked.

| Figures | File | SHA-256 (first 8) | Field |
|---|---|---|---|
| Verdict and R9 table | `r9/r9_verdict.json` | 60608a55 | outcomes; per-quantity diff and tol |
| Verdict sentence | `r9/r9_verdict.txt` | 4c80d7fa | text |
| R7.1a kill | `r9/inputs/r71a_stamped.json` | 9b1fbfed | outcome |
| Grid sizes, per-condition counts | digest r3 §1 (`round1_digest/ROUND1_RESULTS_DIGEST_r3.txt`; r2 superseded for one label) | c3e3bb41 | from the grid CSVs below |
| P grid, Option 1 / 2 / 3 | primary exchange `r71_grid_opt{1,2,3}.csv` | dff16418 / 0d3e4b4f / 89552c50 | rows |
| R grid, Option 1 / 2 / 3 | `rebuild_freeze/R7.1_a2_part7/r71_grid_opt{1,2,3}_a2.csv` | 13656be4 / ae5cd3ca / 1aaa277c | rows |
| P solver log (κ, E², locks, bracketing) | `primary_freeze/logs/r71_shape_check_log.json` | 6e9e66dc | counts |
| R bracketing | `rebuild_freeze/R7.1_a2_part7/r71_bracketed_opt*_a2.csv` | a75cba9d | header only |
| Denominators, pools, provenance | `round1_digest/ROUND1_DIGEST_ADDENDUM_PROVENANCE_DENOMINATORS.txt` | ffc4e369 | parts A, B |
| P SPARC posterior | `primary_freeze/results/r73/pools/sparc_free.npz` | 853b6e9f | R_core, a0 |
| R SPARC posterior | `rebuild_freeze/R7.3_free/free/equal_weight_…npz` | 1615b9de | R_core, a0 |
| P SPARC summary, R6.5 boxes | `primary_freeze/results/r73/r73_summary.json` | e93ad80e | held-out, G3, boxes |
| R SPARC summary | `rebuild_freeze/r9_summary_rebuild.json` | b06afa92 | held-out, G3 |
| R outer-curve creep | `rebuild_freeze/R7.3_free/galaxies.json` | 4bf9d907 | bins |
| P T-e | `primary_freeze/results/r76/r76_summary.json` | 58e7d3f6 | masses, checks |
| R T-e | `rebuild_freeze/R7.6/te.json`; `field.json` | 6806ba84; 8b9ce9eb | masses; checks |
| P T-g | `primary_freeze/results/r77/r77_summary.json` | 296b46a6 | χ², p |
| R T-g | `rebuild_freeze/R7.7/tg.json`; `t6.json` | 7c527f9e; 94d3ec0e | χ², p; v1 word |
| P T-d1 | `primary_freeze/results/r75/r75_summary.json` | f84e616f | tables; bullet_aqual |
| R T-d1 | `rebuild_freeze/R7.5_free/td1.json`; `maps.json` | de94d287; 07bd1329 | outcomes; assignments, ratios |
| k_fail | `rebuild_freeze/R9.1/prior_records/r82_combined_a3.json` | 0406d672 | k_fail |
| R R7.8 | `rebuild_freeze/R7.8/reports.json` | 5ed13e79 | risk context |
| P R7.8 | `primary_freeze/results/r78/r78_summary.json` | 21ef4fd4 | not run |
| P R7.9 | `primary_freeze/results/r79/r79_summary.json` | cbb7664b | ln Z, χ², pools, passing |
| R R7.9 | `rebuild_freeze/R7.9/postkill.json` | 8890d3c0 | ln Z, seeds, passing |
| R R7.9 χ², pools | `rebuild_freeze/R7.9/{pantheon,dovekie}/equal_weight_…npz` | 83d57898 / dcbe0f38 | −2 max ln L; sample counts |
| R8 rates, stage A2 | `round1_digest/r86_opened/r86_fake_results_sealed_A2_{primary,rebuild}.json` | 8936daf0 / b7052131 | rates, recovery |
| R8 rates, stage A | `…sealed_A_{primary,rebuild}.json` | 4eb2b00a / 5e569d25 | rates, recovery |
| NOT REGISTERED breakdown | `v3_inputs_not_registered/V3_DIAGNOSTICS_NOT_REGISTERED.txt` | 2b75fff1 | B.1 (incl. latest crossing z) |
| NOT REGISTERED per-sample files (V3-only corner: bump, dark-matter shift) | `v3_inputs_not_registered/V3_B1_{pantheon,dovekie}_samples.jsonl` | 096193e4 / 590b566f | per sample |
| NOT REGISTERED summary | `v3_inputs_not_registered/V3_B1_summary.json` | 0c833523 | shares, lifted counts |
| NOT REGISTERED yardstick | `v3_inputs_not_registered/V3_B2_yardstick.json` | 60f98814 | best χ² |
| Serial-against-split byte check | `round1_digest/PAPER_FACTS_r3.txt` (the 22:08:49Z status-log line verbatim; the nine files' hashes) | 4f2a77cc | item c |
| R4.6 differences; plugin-scan voids; push times; Neon's slips | `round1_digest/PAPER_FACTS_r3.txt`; `r9_1_opened/r46_differences_log.json` | 4f2a77cc; 2c557018 | items a, b, e, f |
| V3-only, V4-only grid nodes | `round1_digest/r71_v3only.json`; `PAPER_FACTS_r1.txt` | c715149d; 9b129540 | counts |
| V3-only nodes at zero cohesion | `round1_digest/r71_v3only_coh0.json`; `PAPER_FACTS_r2.txt` | 821bddf4; b6d934f8 | 5,746 / 166,395 |
| Rebuild R4.4(e); R3.2 and R4.6 outcomes | `round1_digest/PAPER_FACTS_r2.txt` (record files and hashes named there) | b6d934f8 | part B |
| Rebuild full-scan cross-check | `r16/R16B_AUDIT_rebuild_20261202T221425Z.txt` | e8e24ec2 | identical |
| Stamps, timeline, faults, cost | `round1_digest/PAPER_FACTS_r1.txt` | 9b129540 | items 2–4 |
| T-d1 ratios, conventions, T-d2, limits, Abell 520 | `rebuild_freeze/R7.5_free/maps.json` | 07bd1329 | per key |
| T-d1 disposition | `round1_digest/ROUND1_T_D1_DISPOSITION.txt` | bcd0345a | ruling |
| Sound-horizon constants | `primary_freeze/logs/r41_gate_results_a2.json` | a0c07b1b | R4.1 |
| AQUAL against algebraic field | `primary_freeze/logs/r44e_gate_results_a2.json` | c9283ed0 | max_frac_diff, delta_ln_a0 |
| B_RAR against version 1 | `primary_freeze/logs/r45_gate_results.json` | 3ec70268 | v1 reference comparison |
| Audit, primary | `r16/R16B_AUDIT_DEDUP_primary_20261203T002002Z.txt`; `R16_CLASSIFICATION_primary_r3.txt` | 2e503a25; ce48ef2c | counts; classes |
| Audit, rebuild | `r16/R16B_AUDIT_DEDUP_rebuild_20261203T002001Z.txt`; `R16_CLASSIFICATION_rebuild_r3.txt` | c9b326a0; d77b40bb | counts; classes |
| Post-opening scan | `round1_digest/r16_post_opening/R16B_SEALED_{primary,rebuild}_…txt`; classification | 2ec5ae6a / 1d4baecc; 9e45a582 | hits; classes |
| Section 12's error record | `v2_design/MULTIVERSE_V2_PAPER_NOTES.txt`; STATUS_LOG (as read 3 Dec 09:09 UTC) | 4bb40727; 46032dcb | items; silences |

**Full T4b power table, stage A2** (share of rival-true fakes on which v2 returns FAIL, by $k$):

| $k$ | 1–7 | 8 | 9 | 10 | 11 | 12 | 13 | 14–17 |
|---|---|---|---|---|---|---|---|---|
| P | 1.00 | 0.90 | 0.90 | 0.82 | 0.65 | 0.25 | 0.05 | 0.00 |
| R | 1.00 | 1.00 | 0.95 | 0.90 | 0.70 | 0.30 | 0.05 | 0.00 |

False-sink is 0.00 at every $k$ in both, except 0.02 at $k=1$ in the rebuild.

**Stage A** (the first lock's run, beside A2):

| | T4b power at $k$ = 1–8 / 9 / 10 / 11 / 12 / 13 / 14–17 | T-e power | T-g | SPARC, G3 | $r_{\rm fit}$; $\ln R_{\rm core}$ |
|---|---|---|---|---|---|
| P | 1.00 / 0.95 / 0.74 / 0.65 / 0.25 / 0.10 / 0.00 | 1.00 | 0.00; 1.00 | 0.00; 1.00 (mirror) | 0.945; 0.958 |
| R | 1.00 / 0.95 / 0.80 / 0.60 / 0.25 / 0.15 / 0.00 | 0.95 | 0.00; 1.00 | 0.00; 1.00 (mirror) | 0.951; 0.969 |

T4b false-sink is 0.00 at every $k$ in both in stage A. Recovery coverage in stage A: P 19 of 20 ($R_{\rm core}$),
20 of 20 ($a_0$); R 19 of 20 for each.

# Appendix D: The thread record {.unnumbered}

R11.3 requires the planning thread from entry 420 to entry 635, in which the Bullet Cluster ratio test's
qualification was tried and stopped, to be published in full with the paper. It is in
`v2_design/round1/thread_420_635/`, unredacted, including three entries that carry the author's email address,
which he chose to publish. The consultation on the results (entries 945–955) and the review of this paper
(entries 956 onward, and the Inspector's notes) are published beside it in `v2_design/paper_review/`.

# References {.unnumbered}

Barrow, J. D. 2004, Class. Quantum Grav., 21, L79.

Bekenstein, J., & Milgrom, M. 1984, ApJ, 286, 7.

Brout, D., et al. 2022, ApJ, 938, 110.

Chen, L., Huang, Q.-G., & Wang, K. 2019, JCAP, 02, 028.

Chevallier, M., & Polarski, D. 2001, IJMPD, 10, 213.

Clowe, D., et al. 2006, ApJ, 648, L109.

Clowe, D., et al. 2012, ApJ, 758, 128.

Danieli, S., et al. 2019, ApJL, 874, L12.

DES Collaboration 2024, ApJL, 973, L14.

DESI Collaboration 2025, Phys. Rev. D, 112, 083515 (arXiv:2503.14738).

DESI Collaboration 2026, arXiv:2607.27410.

van Dokkum, P., et al. 2018, Nature, 555, 629.

Eisenstein, D. J., & Hu, W. 1998, ApJ, 496, 605.

Hu, W., & Sugiyama, N. 1996, ApJ, 471, 542.

Jee, M. J., et al. 2014, ApJ, 783, 78.

Lelli, F., McGaugh, S. S., & Schombert, J. M. 2016, AJ, 152, 157.

Linder, E. V. 2003, PRL, 90, 091301.

Madau, P., & Dickinson, M. 2014, ARA&A, 52, 415.

Mandarano, G. 2026, Multiverse v1 paper, Zenodo, doi:10.5281/zenodo.23868218.

McGaugh, S. S., Lelli, F., & Schombert, J. M. 2016, PRL, 117, 201101.

Milgrom, M. 1983, ApJ, 270, 365.

Planck Collaboration 2020, A&A, 641, A6.

Popovic, B., et al. 2025, arXiv:2511.07517v2 (DES-SN5YR Dovekie).

Scolnic, D., et al. 2022, ApJ, 938, 113.

Skilling, J. 2006, Bayesian Analysis, 1, 833.

Speagle, J. S. 2020, MNRAS, 493, 3132 (dynesty).

The merging-cluster sources are listed in version 1's frozen results report.
