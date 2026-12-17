# Hostile referee review: qudit rotated surface code, circuit-level (qsc/)

Reviewed 2026-12-16. Code: `qudit_surface.py` (Layout, Experiment, MILPDecoder; ClusterMILP/Hybrid ignored as instructed).
Data: `results.jsonl` (live), `aggregate.json` (stale, see #6). Check scripts used for this review live in `/tmp/rv/` (c1-c5.py). `qudit_surface.py` was not modified.

## What was checked and found CORRECT (no action)

- **Propagation rules.** SUM^c: X_c -> X_c X_t^c, Z_t -> Z_c^{-c} Z_t, so `x_t += c x_c`, `z_c -= c z_t`. That is right. F: (x,z) -> (-z,x) and F^-1: (x,z) -> (z,-x) are mutual inverses and consistent with F X F^-1 = Z, F Z F^-1 = X^-1. A Z error on a freshly reset X ancilla becomes, after F and the SUMs, an X-stabiliser times a power. It is harmless, which is physically correct because Z|0> = |0>.
- **Stabilisers.** Every data qudit sits in two diagonal Z plaquettes with coefficients +1/-1, so data X faults conserve charge. Hx Hz^T = 0 mod q is asserted, and k = 1.
- **Graph construction (c1.py).** For q = 2, 3, 5 and L = 3, 5, 7 there are 0 hyperedges or non-charge-conserving unit faults, 0 edges with mixed logical labels, and 0 silent faults that flip the logical. Graph circuit distance (a unit-weight shortest nontrivial boundary-to-boundary cycle) = L for every q. The non-interleaved schedule therefore keeps full distance, and the hook orientation is harmless.
- **Sign conventions.** The matching path (`F = -D[i]`, residual `D[j] += D[i]`, returns minus the correction's logical) and the MILP (`A f - q k = D`, returns `-(f . lpu)`) use the same convention. Success iff `logical + returned == 0 mod q`. Consistent.
- **MILP locality restriction (c3.py).** On 120 shots at q = 3, L = 5, p = 0.009, restricted and unrestricted solves agreed on every shot (0 differences, 10 = 10 failures). The region always contains a feasible all-to-boundary solution.
- **Fairness of the qubit baseline (c3.py, c2.py).**
  - At q = 2, L = 5, p = 0.008, on the same 600 shots: matching gave 32 failures and the exact MILP gave 30, disagreeing on 2 shots. Matching and exact decoding are equivalent here, so the q = 2 baseline is not handicapped by its decoder.
  - Re-weighting the q = 2 graph with true per-location marginals (DEP1 2p/3, DEP2 8p/15, measurement p) instead of the code's uniform `p(1-1/q)` changed failure rates by under 3% relative at L = 3, 5, 7 and p = 0.006 and 0.008.
  - The q = 2 crossings (L3/L5 ~0.63%, L5/L7 ~0.72%) agree with the known ~0.6-0.75% for an uncorrelated-matching, depolarising, SD6-like memory.
- **Is the advantage an artefact of the noise normalisation?** No. It runs the other way. The probability that a fault has a non-zero X part (the only part a memory-Z experiment sees):

  | q | DEP1 | DEP2, per qudit | DEP2, either qudit | measurement |
  |---|------|-----------------|--------------------|-------------|
  | 2 | 0.667 | 0.533 | 0.800 | 1 |
  | 3 | 0.750 | 0.675 | 0.900 | 1 |
  | 5 | 0.833 | 0.801 | 0.962 | 1 |

  At equal p, qudits receive more detector-visible faults. That biases against qudits, so any measured qudit advantage is conservative on this count. The advantage comes from error-value entropy: adjacent errors cancel at a shared detector only if their values match, with probability 1/(q-1). That mechanism is already known (Anwar et al. 2014; Duclos-Cianci & Poulin 2013).
- **Measurement-error model.** A fault with probability p shifts the outcome by a uniform non-zero amount, for every q, and the shift is correctly undone after recording. Fair across q.

## Findings

1. **MAJOR: the statistics do not support the stated 1.2-1.4x threshold ratio, and do not support it at all for q = 5.**
   - *Evidence (95% Wilson intervals from results.jsonl):*
     - q = 5 has only L = 3 and L = 5, and L = 5 rests on 150 shots per point: 2/150 = 1.3% [0.4, 4.7] at p = 0.006 and 7/150 = 4.7% [2.3, 9.3] at p = 0.009. No crossing is resolvable, and there is no L = 7.
     - q = 3, p = 0.009: L3/L5/L7 = 4.30% / 4.92% / 4.25%, with all intervals overlapping.
     - Linear interpolation of the L3/L5 crossing gives q = 3 ~0.73% vs q = 2 ~0.63%, a ratio of **~1.15**.
     - The q = 3 L5/L7 pair has no crossing up to p = 0.012 (11.7% [9.3, 14.5] vs 11.3% [7.0, 17.8]). The crossings drift with L, which is either a strong finite-size effect or noise, and cannot be distinguished at these shot counts.
     - The q = 3, L = 7, p = 0.006 point is 4/400.
   - *Fix:* at least ~10^3 failures-equivalent statistics near the crossing (in practice >=10^4 shots per point at L = 5, 7). Add L = 7 for q = 5, and ideally L = 9. Fit a standard finite-size scaling ansatz (p - p_th) L^{1/nu}, or quote pairwise crossings with bootstrap intervals. Until then, report (a) as "q = 3 crossing above the qubit one by roughly 1.1-1.3x (L <= 7, low statistics); q = 5 unresolved", labelled OPEN-CAVEATED or OPEN-UNVERIFIED.

2. **MAJOR: claim (b) rests on an in-house iterated-matching heuristic that does not reach the code distance, and the 20-40x figure is not in the stored data.**
   - *Evidence:*
     - At d = 7, the `Experiment.decode` heuristic fails on random weight-2 fault sets (3/40000 for q = 3, 5/40000 for q = 5) and weight-3 sets (8/40000 and 16/40000). The exact MILP corrects every one of these (c5.py, repo t5.py).
     - The heuristic has **no threshold at all**. Its failure rate rises with L even at p = 0.004: q = 3 gives 2.5% / 3.7% / 8.8% for L = 3/5/7, and q = 5 gives 4.2% / 5.8% / 15.5% (c4.py).
     - Ratios against the exact decoder at p = 0.006 are ~2x at L = 3, ~3.5x at L = 5 and ~15x at L = 7. These are L- and p-dependent, so "20-40x" is not a constant.
     - `results.jsonl` contains no q = 3 or q = 5 matching runs; job "D" in sweep.py was never run.
     - Published qudit MWPM and belief-matching adaptations (virtual detector nodes per syndrome value: Keppens et al. 2025; Kabir & Huang 2025) are different algorithms. Neither was tested here.
   - *Fix:* restate (b) as "our iterated pairwise-matching heuristic does not achieve distance and shows no threshold for q >= 3". Give the mechanism (neutral defect sets of size >= 3). Credit Anwar et al. 2014, who identified it and called the exact problem minimum-weight hypergraph matching. Benchmark the Keppens/Sdim virtual-node MWPM before any general statement about "matching-style decoders".

3. **MAJOR: claim (c) has no computation behind it in qsc/, and its inputs need correction.**
   - *Evidence:*
     - No script computes logical error per stored bit (log2 q normalisation) at equal distance below threshold. The "~1.3-1.4x" break-even appears to be the threshold ratio reused. That is not the same quantity: sub-threshold logical rates scale like (p/p_th)^{(d+1)/2} with q-dependent prefactors, and the stored data show near-equal L = 3 rates for q = 2/3/5 at equal p.
     - Hrmo et al. (Nat. Commun. 14, 2242, 2023) report SPAM-corrected *average* gate fidelities of 99.6(1)% for the qubit and 98.7(2)% for the qutrit, giving infidelities 0.4% and 1.3% (3.25x, so "3.3x" is right as a ratio of reported infidelities).
     - The model's p is the total probability of a non-identity Pauli. Average infidelity r = p·D/(D+1) with D = q^2, so p_qubit ≈ 0.50% and p_qutrit ≈ 1.44%, a ratio of **~2.9x**.
     - The conclusion (qutrits currently lose) survives, but the number should be converted. The qubit gate in that paper is not the platform's best qubit gate (>99.9% is routine on trapped ions), so "same platform" should be stated as "same apparatus".
   - *Fix:* compute the per-bit comparison explicitly from logical rates at fixed d over a p grid, convert gate fidelities to model p, and label the result OPEN-UNVERIFIED until it is computed.

4. **MINOR: `None` from the MILP (time-out or no solution) is encoded as -1 and can count as a SUCCESS.** In sweep.py, `c = -1`, and `(lg + c) % q == 0` whenever `lg == 1`. *Fix:* count None as a failure explicitly, and log how often it occurs.

5. **MINOR: a MILP time-out silently returns a non-optimal incumbent.** With `time_limit = 20`, HiGHS returns `res.x` with status "time limit reached". The code accepts it as if optimal and never inspects `res.status` or the MIP gap. Several logs show HiGHS internal messages (`transformNewIntegerFeasibleSolution`). This biases qudits toward *more* failures, which is conservative, but the "exact decoder" label is then not strictly true. *Fix:* record status and gap per shot, and report the fraction that was not proven optimal.

6. **MINOR: aggregate.json is stale against results.jsonl, and result provenance is not pinned to a code version.**
   - aggregate.json has q = 3, L = 7, p = 0.006 at 1/200; results.jsonl has 4/400. It has p = 0.012 at 6/83; results.jsonl has 15/133.
   - logA.txt shows q = 3, L = 3, p = 0.006 exact at 148/3000 (4.9%) from an earlier code version, against 86/4000 (2.15%) now. Results from different code versions are therefore not self-identifying.
   - *Fix:* write a code hash into every result line and regenerate the aggregate before quoting numbers.

7. **MINOR: common random numbers across (q, L, p).** `default_rng(1000*seed + 7)` is shared by every job with the same seed, so points along a curve are statistically correlated. For example, q = 3, L = 5 at p = 0.0045 and 0.005 are both 15/1800. Crossing uncertainties computed as if independent are wrong. *Fix:* seed with a hash of (q, L, p, seed).

8. **MINOR: decoder weights for qudits ignore the value distribution.** Every edge gets w = log((1 - pe)/pe), whether a value-a flow costs it or not. The per-value probability is ~pe/(q-1), and value-dependent costs (multi-unit flow on a single fault) are not modelled. Correlated X parts of DEP2 faults are decoded as independent edges, for all q. Both make the qudit decoder slightly sub-optimal (conservative). The q = 2 weight sensitivity check (c2.py) shows weights barely matter. *Fix:* state it. Optionally use weight log((1 - pe)(q - 1)/pe).

9. **MINOR: only a memory-Z (X-error) experiment is simulated.** X-check circuits carry extra Fourier-gate noise that this experiment never sees. The quoted number is a memory-Z threshold, not a full code threshold. Equally true for q = 2, so not a bias, but it should be stated. *Fix:* run memory-X, or say "memory-Z".

10. **MINOR: noise-model scope.** In the non-interleaved schedule, data qudits get one idle DEP1 per round, with no idle noise during the 8 gate layers in which they are inactive. Reset noise is DEP1 after reset. Absolute thresholds therefore depend on the model, though the treatment is identical across q. Qudit-specific physics that would erode the advantage is absent: leakage, dimension-dependent gate errors, and non-uniform (e.g. adjacent-level, |Δ| = 1 dominated) error spectra. Under a biased spectrum the "values rarely align" mechanism weakens. *Fix:* state it. Optionally run a ±1-shift-dominated noise variant as a robustness check.

## Novelty verdict

The search covered 2013 to Dec 2026: arXiv and web searches with several phrasings, plus the papers named in the brief. Relevant prior work:

- **Code capacity:**
  - Duclos-Cianci & Poulin 2013 (arXiv:1302.3638), RG decoder.
  - Anwar, Brown, Campbell, Browne 2014 (NJP 16 063038, arXiv:1311.4895), independent X^j noise, HDRG/SDRG. Explicitly states that MWPM does not carry over to qudits, because neutral sets beyond pairs require minimum-weight hypergraph matching (NP-hard, not pursued).
  - Andrist, Wootton, Katzgraber 2015 (PRA 91 042331, arXiv:1406.5974), optimal stat-mech threshold: q = 3 p_c = 0.158 vs 0.11, at least 42% higher.
  - Hutter, Wootton, Loss 2015 (arXiv:1410.4478), HDRG.
  - Marks, Jochym-O'Connor, Gheorghiu 2017 (NJP 19 113022, arXiv:1701.02335), surface and colour codes, HDRG/GCC: surface threshold 9.3% (q = 2) -> 12.6% (q = 5).
- **Phenomenological / measurement errors:**
  - Watson, Anwar, Browne 2015 (PRA 92 032309, arXiv:1411.3028), HDRG. Qudit thresholds rise with d (~4.2% without enhancement, ~8.2-8.3% enhanced, at d = 7919). Repeats that MWPM "is not suitable for qudit surface codes with d > 2".
  - Üstün, Devitt, Saied 2026 (arXiv:2607.13784), foliated qudit toric code, Z-noise on cluster states mapping to phenomenological noise, D = 8-18. Thresholds 2.3% / 3.2% / 4.1% for d = 3 / 5 / 7 (no qubit value).
- **Circuit-level, but distance 3 only:**
  - Keppens et al. 2025 (arXiv:2502.05992, PRA 2025), [[5,1,3]]_q, q = 2, 3, 5. MWPM and belief matching adapted with per-value virtual detector nodes. Qudits beat qubits at d = 3. Explicitly *no* threshold ("larger distances computationally infeasible").
  - Kabir & Huang 2025 (Sdim, arXiv:2511.12777), [[5,1,3]]_q at q = 3, 5, 7. The q = 7 threshold is from a concatenation power-law extrapolation, plus a [[5,1,2]]_3 detection code.
- **Other:** Campbell 2014 (PRL, arXiv:1406.3055) is about qudit magic-state distillation, not thresholds. Integer-programming decoders exist for qubit colour codes (Landahl, Anderson, Rice 2011, arXiv:1108.5738), not for qudit surface codes. GF(q) / qudit LDPC work (e.g. Spencer et al., Quantum 2026) has no qudit surface-code circuit thresholds.

**(a)** I found no prior circuit-level, multi-distance (d >= 5), repeated-round threshold or logical-error study of the qudit surface, toric or colour code, and no implemented exact Z_q-chain integer-program decoder for it. As a *circuit-level quantification*, (a) appears **novel**. The qualitative effect (threshold rises with q at fixed total p) is **pre-empted** at code-capacity and phenomenological level by Duclos-Cianci & Poulin 2013, Anwar et al. 2014, Watson et al. 2015, Andrist et al. 2015, Marks et al. 2017 and Üstün et al. 2026, and must be credited. As currently supported by the data, the circuit-level number is weak: ~1.15x for q = 3 from the L3/L5 crossing, and nothing for q = 5 (finding #1).

**(b)** **Not novel** in mechanism. Anwar et al. 2014 already state that pairwise matching fails for qudits because neutral defect sets larger than pairs occur, and Watson et al. 2015 repeat it. Partly **contradicted** in spirit by Keppens 2025 and Sdim 2025, whose per-value virtual-node MWPM/BM decoders work at d = 3. The quantitative "20-40x" is an artefact of one heuristic that does not reach code distance (finding #2).

**(c)** **Not a research result.** It is an arithmetic synthesis with no supporting computation, and its gate-error ratio should be ~2.9x after converting average infidelity to depolarising p (finding #3). Keppens et al. 2025 already make qudit-vs-qubit break-even comparisons at d = 3.
