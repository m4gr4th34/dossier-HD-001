# Hostile referee report: Chapter 2 (sections 13–18), HD-001

Date: 2026-12-16. Scope: sections 13–18 of `index.md`, the abstract's Chapter 2 sentence, landscape cards 27–29, ledger rows S0–S7, and the `Sim:`/`Bits:`/`Target:` numeric checks.
Code and data: `expedition/qudit-surface-code/`, copied to `/tmp/qsc` and run there. Nothing in the repo was modified.
Check scripts: `/tmp/rt/` (`repro.py`, `q2.py`, `q3.py`, `t19b.py`, `d3.py`, `t45.py`, plus an inline bootstrap). They do not persist, so their outputs are quoted below.

Counts: **8 MAJOR, 12 MINOR.**

---

## MAJOR

### 1. MAJOR: duplicated result rows and mixed code versions. Two quoted numbers are wrong, and "anyone can rerun every number" is false.
- **Text / claims.**
  - §17: "a five-level code run at 0.7% error failed in 1.09% of runs, which is 0.47% per stored bit". Same figures in S5 and the `Target:` checks (12/1,100).
  - §13: "anyone can rerun every number below".
  - S4: "3.90% (d=3)".
- **What is wrong.**
  - `results3.jsonl` holds two duplicated chunks with the same (q, L, p, chunk), seed and code version: (5, 9, 0.007, chunk 9) on lines 283–284, and (5, 7, 0.005, chunk 7) on lines 200 and 202. `sweep3.py` defines only 10 chunks for L=9, so 1,100 shots is impossible. `agg3.py` does not deduplicate.
  - De-duplicated, the counts are **10/1,000 = 1.00% per run = 0.43% per bit** (not 12/1,100), and **8/3,000** (not 9/3,300) at q=5, d=7, p=0.5%.
- **Provenance.**
  - The q=5 rows carry two code hashes: `37be648bfc` for every L=3 and L=5 point and part of L=7, and `8f4d9ea52d` for the rest. The published `qudit_surface.py` hashes to `8f4d9ea52d`.
  - Re-running q=5, L=3, p=0.008, chunk 0 with the published code and the recorded seed gives **199** failures. The file records **196**. The 780/20,000 behind S4's "3.90%" therefore cannot be reproduced bit-for-bit from the published code.
  - The q=2 and q=3 rows (hash `5f0a889483`, also not the published file) did reproduce exactly on the chunk tested: 188 = 188 and 198 = 198.
- **Fix.**
  - Deduplicate in `agg3.py` on (q, L, p, chunk), keeping the first row, and regenerate `final_table.json`.
  - Change §17, S5 and the `Target:` checks to 10/1,000 → 1.00% per run → 0.43% per bit.
  - Re-run the `37be648bfc` q=5 points (L=3, 5 and the mixed L=7) with the published code, or publish that code version and pin each table entry to its hash.
  - Until then, soften §13 to "the code and raw results are published; points were produced by two decoder versions, listed in the README".

### 2. MAJOR: "15 to 40% more noise" is not supported for qutrits, and the five-level "above 1.0%" crossing is not resolved.
- **Text.** Abstract: "Qudit codes tolerated about 15 to 40% more noise than qubit codes". §16 closing line: "qudit surface codes tolerate roughly 15 to 40% more noise". S3: "five-level 0.89% to >1.0%".
- **Point estimates.** Re-running `agg3.py` reproduces the stated crossing points:
  - qubit: 0.70 / 0.65 / 0.76%
  - qutrit: 0.71 / 0.88 / 0.78%
  - five-level: 0.93 / 0.89 / >1.0%

  Pair by pair, qutrit/qubit gives **+1%, +35% and +2%**. The "15%" lower end does not come from any matched pair. At L3/L5 and L7/L9 the qutrit gain is essentially zero.
- **Bootstrap.** 2,000 binomial resamples of the de-duplicated table give these crossing ratios against the qubit crossing (median, 95% interval):

  | Pair | Qutrit / qubit | Five-level / qubit |
  |---|---|---|
  | L3/L5 | 1.09 [0.84, 1.38] | 1.32 [1.01, 1.76] |
  | L5/L7 | 1.36 [1.05, 1.61] | 1.39 [1.06, 1.65] |
  | L7/L9 | 0.99 [0.67, 1.56] | 1.16 [0.70, 1.69], and **59% of resamples have no crossing in range** |

  - Individual qubit crossings have 95% intervals as wide as [0.56, 0.94]%.
  - The five-level ">1.0%" rests on the L=9, p=1.0% point. It has only **400 shots** (4 of 10 chunks were ever run) and 25/400 = 6.25 ± 1.2%, against L=7 at 7.33 ± 0.48%. That is not a resolved ordering.
- **Fix.**
  - Report pairwise crossings with bootstrap intervals.
  - Restate the result as: "five-level crossings lie about 30–40% above the qubit crossings at distances 3–7 (resolved at ~95%); at 7/9 the comparison is unresolved; qutrit crossings are consistent with the qubit ones except at the 5/7 pair (+35%)."
  - Drop "15 to 40%" from the abstract and from §16, and put "about 30–40% for five-level qudits at small distances; not resolved for qutrits" in its place.
  - Change S3's "> 1.0%" to "not resolved (≥ 0.9%)", or finish the L=9, p=1.0% chunks and add p = 1.1%.

### 3. MAJOR: the qudit advantage is a property of code plus decoder. Data showing the earlier group-selection decoder gives five-level qudits *no* threshold are in the repo but not reported.
- **Text.** §16: "Qudit codes tolerate more noise." §14: "With one, the picture changes." The §14 narrative blames only the iterated pairing decoder.
- **What is wrong.** `results2.jsonl` contains a full q=5 sweep (296 rows) decoded with **FastSteinerDecoder**, which is the pairs-plus-neutral-triples decoder §14 calls the fix. It uses the same seeds as `results3.jsonl`, because both sweeps seed with crc32 of "q-L-p-chunk", so the comparison is paired. With that decoder the five-level code has no threshold in range:
  - p = 0.5%: L3/L5/L7/L9 = 1.71 / 1.54 / 1.43 / **1.93%**
  - p = 0.8%: 4.22 / 5.40 / 5.33 / **5.73%**

  The quadruple- and boundary-triple decoder (Fast4V) gives 3.90 → 1.50% on the same shots at p = 0.8%.
  - Switching decoders moves the five-level code from worst of the three to best, and changes its d=9 failure rate 3.8-fold.
  - The decoder producing the headline d=9 numbers has never been checked against the exact decoder at d=9, or even d=7 (finding 4).
  - Groups of five or more defects, which neither fast decoder sees, become more frequent as d grows.
- **Fix.**
  - Report the FastSteiner q=5 sweep in §14 as part of the decoder story: "a pair-and-triple decoder still showed no five-level threshold; adding quadruples and boundary triples did".
  - Phrase every result as "with these decoders".
  - Add to §18 that the five-level advantage is decoder-sensitive at the level of a factor ~4 in d=9 failure.
  - Before release, run Fast4V against MILP at q=5, d=7 (a few hundred shots near p = 0.8%) and at least a small d=9 sample.

### 4. MAJOR: S1's decoder-equivalence evidence is attributed to the wrong decoder classes, the d=7 check is vacuous, and §18 says "up to distance 7".
- **Text.** §14: "On identical runs it matched the exact decoder's failures (47 against 47 … distance 3, 15 against 16 at distance 5, 0 against 0 for qutrits at distance 7)". S1. §18: "It checks the fast decoder against the exact one only up to distance 7". Card 28: "matched an exact decoder at 10–100 times its speed".
- **Where each number came from.**
  - **47 vs 47** (q=5, d=3, p=0.6%, seed 7, 2,000 shots) comes from `t15.py`, which compares **SteinerDecoder**, the slow, uncapped pairs-and-triples class, with MILP. It does not use FastSteiner or Fast4V. SteinerDecoder is not near-exact at d=5: my run gives 23 failures against MILP's 16.
  - **0 vs 0** (q=3, d=7) is also SteinerDecoder vs MILP, on **100 shots** at p = 0.6%. The expected count at the simulated rate (1.27%) is ~1.3, so the agreement carries essentially no information. The production qutrit decoder (FastSteiner) was never compared with MILP at q=3 in the repo.
  - **15 vs 16** (q=5, d=5, p=0.5%, seed 99, 1,500 shots): Fast4V = 15 (`t19.py`) against MILP = 16 (the t18 run, whose script is not in the repo).
- **My re-runs.**
  - The d=5 case reproduced: Fast4V 15, MILP 16, FastSteiner 23, Steiner 23. Fast4V and MILP disagree on 1 shot, and MILP runs at 290 ms/shot against 4.1 ms (~70×).
  - At q=5, d=3, seed 7, Fast4V also gives 47 = 47, but the two **disagree on 6 shots** (3 each way). FastSteiner gives 49. "Matched" is equality of counts, not of decisions.
- **Fix.**
  - State it as: "Fast4V vs exact MILP: 47 vs 47 at d=3 (6 shots decided differently) and 15 vs 16 at d=5, one run each, q=5 only. The qutrit decoder (pairs and triples) was not compared with the exact decoder."
  - Change §18 to "only up to distance 5, and only for five-level qudits".
  - Add `t18` (or my `d3.py` and `t19b.py`) to the repo.
  - S1 can stay OPEN-CAVEATED, but its scope must read "q=5, d≤5, two runs".

### 5. MAJOR: "It can only miss corrections, never invent them, so any shortfall makes qudits look worse" is false.
- **Text.** §14 label box (S1).
- **What is wrong.**
  - MILP is minimum-weight, not maximum-likelihood. A decoder that finds a costlier correction can succeed where the minimum-weight one fails.
  - Fast4V had **fewer** failures than the "exact" decoder at d=5 (15 vs 16), and at d=3 it succeeded on 3 shots where MILP failed.
  - A restricted candidate set guarantees cost ≥ the optimum. It guarantees nothing about failure rate, and so nothing about which way the crossing-point bias runs.
  - The sentence is what licenses the unchecked d=9 numbers as "conservative".
- **Fix.** Delete the sentence. Put in its place: "The fast decoder finds corrections of equal or higher weight than the exact minimum-weight decoder; on the two runs compared, their failure counts agree within one. Whether it is conservative at d=9 is not established."

### 6. MAJOR: the "1.4 times" hardware target is not resolved by the statistics, sits at one regime-specific reference point, and uses an unconverted gate-error ratio.
- **Text.** §17, S5, card 29, abstract ("five-level operations could be 1.4 times as error-prone … today's best measured gates are about ten times further off"). Closing line: "We conjecture that qudits become worth building when two-qudit gates reach within about 1.4 times".
- **Statistics.** Exact Poisson 95% intervals at d=9, per stored bit:

  | Point | Counts | Per bit | 95% interval |
  |---|---|---|---|
  | Qubit, p = 0.5% | 8/1,500 | 0.53% | [0.23, 1.05]% |
  | Five-level, p = 0.7% (deduplicated) | 10/1,000 | 0.43% | [0.21, 0.79]% |
  | Five-level, p = 0.8% | 15/1,000 | 0.65% | [0.36, 1.07]% |
  | Qutrit, p = 0.6% | 17/1,500 | 0.71% | [0.42, 1.15]% |

  - The five-level tolerance therefore cannot be told apart anywhere from about 1.2× to 1.6×.
  - The qutrit "1.0–1.2×" bracket is not resolved either: its 0.6% point overlaps the qubit reference.
  - The 1.4 is simply the grid point 0.7/0.5.
- **Regime.**
  - The qubit reference, p = 0.5%, sits only ~30% below the qubit crossing, where the qudits' threshold advantage dominates.
  - Hardware-relevant operation is p ≈ 0.1–0.3%, which was not simulated. There the equal-failure ratio is set by prefactors and the (d+1)/2 exponent, so the number is reference-dependent.
  - The comparison is at equal distance only, which §17's label does say.
- **Hrmo conversion.**
  - Hrmo et al. report **SPAM-corrected average gate fidelities** from fits to repeated-gate decay: 99.6 / 98.7 / 97.0 / 93.7% (confirmed from the PMC full text).
  - The model's p is total depolarizing probability, p = r·(D+1)/D with D = q² for a two-qudit gate. That gives p₂ = 0.50% and p₅ = 6.55%, a growth of **13.1×** (not 15.8×), and qutrit 2.9× (not 3.3×).
  - The earlier review (`review.md` finding 3) raised this conversion, and it was not applied.
  - 13.1/1.4 = 9.4, so "about ten times" survives. "Almost sixteen-fold" (card 29) and "~11x" (S5) do not.
- **Apples to apples.**
  - The simulated tolerance scales *every* operation (resets, single-qudit gates, Fourier gates, measurements, idles) by the same factor. Hrmo measures only the two-qudit gate, and §17's closing conjecture talks about "two-qudit gates" alone.
  - Hrmo's qubit gate (0.4%) is the same-apparatus reference, not the best qubit gate on trapped ions.
  - Hrmo's five-level gate (~6.5% depolarizing) is about 7× above the simulated five-level threshold, which is the cleaner statement.
- **Fix.**
  - Report the tolerance as a range with intervals: "between roughly 1.2 and 1.6 times at d=9 against a qubit reference at p = 0.5%; not resolved more finely".
  - Convert Hrmo to model p (13×; qutrit 2.9×) in §17, card 29, S5 and the `Target:` check.
  - Say "all operations" in the closing conjecture.
  - Either run a lower-p reference (p₂ = 0.2–0.3%) with enough shots, or state explicitly that the ratio is for a near-threshold qubit reference.

### 7. MAJOR: §17's reconciliation with the Chapter 1 toy model is wrong, and it is a load-bearing back-reference.
- **Text.** §17: "Chapter 1's toy model, which assumed either no threshold gain or the theoretical bound's, bracketed the answer. The simulation places it near the lenient end for five levels and near the strict end for qutrits."
- **What is wrong.**
  - Re-running `expedition/scripts/qudit_ftqc_toy_model_v2.py`, the toy model's break-even at d=5 is **1.54× (flat, 0.3%) to 4.32× (hashing, 0.1%)**, and at d=3 it is **1.30× to 2.37×**.
  - The simulation's 1.4× for five levels lies **below the strict end**, not near the lenient end. The qutrit 1.0–1.2× is also below the strict end (1.30).
  - So the toy model did **not** bracket the answer. The two also answer different questions: the toy model optimises device count at fixed target failure with qubit p = 0.1–0.3%, while the simulation is at equal distance with qubit p = 0.5%.
  - The sentence also needs Chapter 1 to be understood, which violates "every chapter is readable in full".
  - T1 and M5 ("1.5–8.7×") are now in tension with S5. Nothing flags this.
- **Fix.**
  - Replace the passage with a self-contained statement: "A simpler toy model (published with the dossier as `qudit_ftqc_toy_model_v2.py`) gave a break-even of 1.5–4.3× at five levels and 1.3–2.4× at three, for qubit errors of 0.1–0.3% and optimised code size. This simulation's equal-distance tolerances (about 1.4× and 1.0–1.2×) lie at or below the strict end of that range. The two use different reference points, so this is a tension to resolve, not a confirmation."
  - Add a cross-note to M5 and T1 in the ledger.

### 8. MAJOR: S7 is labelled VERIFIED on search-result text, for a preprint.
- **Claim.** S7, sourced "search-result text 2026-12-16", status VERIFIED.
- **What is wrong.**
  - A search snippet is not a primary-source read.
  - The ledger's own precedent for automated reads of preprints (C5b, C11, C12) is OPEN-UNVERIFIED.
- **Evidence.** I fetched the full text of arXiv:2605.30765 (stored copy, retrieved 2026-11-28). It does report "pth ≈ 0.7–0.8%" for rotated surface codes:
  - Stim + PyMatching v2;
  - d = 3–17, with d rounds and 10⁵ shots;
  - "circuit-level depolarizing noise applied uniformly at rate p across all operations", with reset flip, measurement flip and per-round idle depolarizing.

  The value is right. The label's basis was not.
- **Fix.** Update S7's source to "full text read by AI red team 2026-12-16". Set the status by the preprint rule used for C5b and C11 (OPEN-UNVERIFIED), or document why this preprint qualifies for VERIFIED. Either way, the source column must stop saying "search-result text".

---

## MINOR

### 9. MINOR: S6's label is inconsistent with ledger practice.
S6 is OPEN-CAVEATED with source "read by AI reviewer only; not re-read". It covers a preprint (Üstün ’26, arXiv:2607.13784). Comparable single-AI-read preprint rows (C5b, C11, C12) are OPEN-UNVERIFIED, and OPEN-CAVEATED asserts the claim is established within a scope, which a single unreviewed read does not give.
- **Fix:** OPEN-UNVERIFIED until re-read.
- The Watson ’15 card gives only arXiv:1411.3028 "(2014)". It was published as Phys. Rev. A 92, 032309 (2015): add DOI 10.1103/PhysRevA.92.032309.

### 10. MINOR: §15 misattributes the qubit control to "the standard pairing decoder", and calls an AI review "independent" and full-coverage.
- **Text.** "With the standard pairing decoder on the simulator's own fault graph, qubit codes of neighbouring sizes cross at error rates between 0.65% and 0.76%." Also: "An independent review also checked … the code distance, which is the full L for every d."
- **Evidence.**
  - `sweep2.py` decodes q=2 with **FastSteinerDecoder**, which has a pair-distance cap, not PyMatching.
  - I checked the two against each other on identical shots, comparing FastSteiner with PyMatching MWPM (`e.decode` at q=2): 135 vs 136 at d=5 (5 disagreeing shots), 46 vs 44 at d=7, and 18 vs 18 at d=9. The baseline is fair, but the sentence is not what was run.
  - `review.md` is an AI review of the *previous* version. It ran before the fast decoders, and its distance check covered L = 3, 5, 7, not 9.
- **Fix.**
  - Use: "With the group-selection decoder, which for qubits gave the same failures as standard pairing (PyMatching) on identical runs at d = 5–9…".
  - Use: "An AI code review of an earlier version checked … distance = L for L ≤ 7".

### 11. MINOR: §14 and card 28 describe the five-level decoder, but qutrits were decoded with a weaker one. This is not disclosed.
- **What is wrong.**
  - §14 lists quadruples and boundary triples. q=2 and q=3 used FastSteiner, which has neither. For q=3, non-neutral triples to the boundary do occur.
- **Evidence.**
  - `results3.jsonl` contains an unused q=3 Fast4V sweep at L = 3 and 5 with the same seeds as `results2.jsonl`. At L=5, Fast4V has ~2.4% fewer failures in total (3,259 vs 3,340 summed over p).
  - My runs show no difference at L=7 (20 vs 20, p = 0.8%, 600 shots) or at L=9 (5 vs 5, p = 0.7%, 300 shots).
  - The effect is small, and it biases against qutrits.
- **Fix.** Say which decoder each q used, and mention the q=3 Fast4V cross-check.

### 12. MINOR: the "ten / eleven / sixteen" figures are inconsistent across surfaces.
- The abstract and §17 say "about ten times further off".
- S5 says "~11x beyond".
- Card 29 says "grow about sixteen-fold".
- The last `Target:` check's label says "about ten times" while its expression evaluates to 11.25 with tolerance [11.2, 11.3].
- **Fix:** after converting (finding 6), use 13× growth and ~9× beyond the tolerance everywhere, and make the check label state the computed value.

### 13. MINOR: §13 calls Kabir ’25 a circuit-level study, but its own cite card says "under perfect checks".
The CITE card and C5b describe a simulator preprint working under perfect checks, and `review.md` says its q=7 threshold comes from a concatenation extrapolation.
- **Fix:** "One circuit-level qudit study (Keppens ’25) uses a five-qudit code at distance three; a simulator preprint (Kabir ’25) studies the same code under perfect checks."

### 14. MINOR: cite cards fall short of the CITE requirements.
- Stack ’26 has no authors ("Authors of '…'"). The authors are Yaojian Chen, Chun-Yang Luan, Peilin Zheng, Xianghong Zeng, Jia-Yi Hou, Zhuo Fu, Yirong Jin, Fei Wang, Guangwen Yang and Dingshun Lv.
- The Hrmo ’23 card says "fidelity" without the type. It should say "SPAM-corrected average gate fidelity estimated from repeated-gate decay".
- When Chapter 2 is sealed, it must carry its own full cite cards (Anwar, Watson, Keppens, Kabir, Üstün, Stack, Hrmo) rather than share Chapter 1's list.

### 15. MINOR: the shipped tests do not test the decoders used for the results.
`t4.py` and `t5.py` exercise `Experiment.decode`, the iterated-matching decoder that the README itself calls flawed. The README nevertheless says the tests show "every single fault is corrected; random 2- and 3-fault sets".
- I ran the same tests on the production decoders. FastSteiner at q=3 and Fast4V at q=5 correct every single fault at L = 5 and 7, and every one of 1,500 random 2-fault and 1,500 random 3-fault sets at L=7.
- **Fix:** point `t4` and `t5` at FastSteiner and Fast4V, and record the outputs.

### 16. MINOR: documentation does not match the code.
- `sweep3.py`'s docstring says "FastSteinerDecoder for every q (incl. q=2)", but the file runs Fast4V on q=5 only.
- The README says "verified … at distance 5 (and spot-checked at 7)", while the paper says "3 to 7" (see finding 4).
- `results3.jsonl` contains 96 q=3 rows and `results2.jsonl` 296 q=5 rows that `agg3.py` silently ignores. Document them.

### 17. MINOR: the letter d means both qudit dimension and code distance.
- §13 and §16 use "code distance 3, 5, 7 and 9" and "distance 9".
- §14 says charges are "between 1 and d − 1" (dimension).
- §15 says "the full L for every d" (dimension, with L as distance).
- **Fix:** use q (or "number of levels") for dimension throughout Chapter 2. Note that Chapter 1 uses d for levels.

### 18. MINOR: §16 does not say the experiment is memory-Z only.
§16's label says "a memory experiment". Only one logical type is decoded (X errors on the Z checks), so the per-run failure is a single logical type, not total logical failure. This is symmetric across q, but readers comparing with Stack ’26 or with hardware need to know.
- **Fix:** add "memory-Z" to §16's scope and to §18.

### 19. MINOR: novelty and credit (S0).
- **Searches.** I searched again for circuit-level qudit surface or toric codes at several distances, and for Steiner, hypergraph, group-selection or integer-program qudit decoders. I checked arXiv:2606.18145 (Gu, Wang, Kubica, a PTAS for minimum-weight decoding, qubit charges only, no simulations) and arXiv:2605.21898 (Galois-qudit concatenation over bivariate-bicycle codes, not a surface code).
- **Result.** I found **nothing that pre-empts** the circuit-level multi-distance claim or the group-selection decoder. S0 as OPEN-UNVERIFIED is right.
- **Credit missing.**
  - That thresholds rise with q at code capacity was shown before Anwar ’14's decoders by Duclos-Cianci & Poulin 2013 (arXiv:1302.3638), and also by Andrist, Wootton & Katzgraber 2015 (PRA 91, 042331) and Marks et al. 2017 (arXiv:1701.02335).
  - Anwar ’14 already framed exact qudit decoding as minimum-weight hypergraph matching.
  - Integer-programming decoders exist for qubit colour codes (Landahl, Anderson & Rice 2011, arXiv:1108.5738).
- **Fix.** §13's "the theory … rests on studies that assume perfect checks [Anwar ’14] or noisy measurements alone [Watson ’15]" should credit these, with full cite cards. §14 should credit hypergraph matching and integer-program decoders as prior ideas.

### 20. MINOR: closing lines overreach.
- §17's closing line: "qudits become worth building when two-qudit gates reach within about 1.4 times the qubit's error". The simulation scales every operation, not only two-qudit gates. "Worth building" also ignores magic states, time overhead and leakage, which §18 itself lists.
- §15's closing line: "the simulator reproduces the published threshold". The qubit crossings' 95% intervals span ~0.55–0.94%, so "is consistent with" is the honest verb.
- **Fix:** "if all operations reach…" and "is consistent with".

---

## Verdict

The simulator is sound where I tested it:
- The fault graph has no hyperedges.
- The production decoders correct every fault set of weight ≤ 3 at d=7.
- The qubit baseline's decoder matches PyMatching on identical shots.
- The q=2 and q=3 chunks reproduce exactly.

The chapter's headline claims outrun that base:
- The "15 to 40%" threshold gain is not supported for qutrits at all. For five-level qudits it is resolved only at distances 3–7, and the "> 1.0%" crossing rests on an incomplete 400-shot point.
- The five-level advantage depends on the decoder by a factor of ~4 at d=9, and data showing this are sitting unreported in `results2.jsonl`.
- The decoder-equivalence evidence is credited to the wrong decoder classes: the d=7 check is vacuous and d=9 is unchecked. The sentence promising that any shortfall is conservative is false.
- The 1.4× hardware target is one grid point, statistically unresolved, from a duplicated data row. It is compared with an unconverted gate-error ratio and wrongly reconciled with the Chapter 1 toy model, which it actually contradicts.
- One CITE row (S7) is VERIFIED on a search snippet.

None of this is fatal. Each problem has a bounded fix: deduplicate, re-pin versions, add bootstrap intervals, add disclosure, run Fast4V against MILP at d=7, convert the Hrmo figures and correct the labels. Until those fixes land, the abstract sentence and §16–17 assert more than the data carry.
