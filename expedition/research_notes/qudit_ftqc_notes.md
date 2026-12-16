# Raw notes: Fault-tolerant quantum computing with qudits (d>2)
Subtopic for Open Dossier question: "Where do high-dimensional (large-alphabet) quantum encodings actually pay off once every cost is counted?"
Compiled 2026-12-15. Sources were read as arXiv abstracts or HTML through a fetch tool, sometimes cut off partway. Each entry says where a number comes from.
Tags: [MEAS] = measured/demonstration, [THEORY], [SIM] = simulation, [TARGET], [PRESS] = press/company claim.

---------------------------------------------------------------------
## 1. Theory: codes, thresholds, magic states, synthesis, resource estimates

### 1a. Qudit topological-code thresholds
- **Duclos-Cianci & Poulin**, "Kitaev's Z_d-codes threshold estimates", arXiv:1302.3638 (Feb 2013); published Phys. Rev. A 88, 042325 (2013), a venue I did not confirm in the fetched page.
  - [SIM] RG decoder, d = 2..6. The threshold rises monotonically with d and tracks the qudit hashing bound. Only one explicit value was extracted: d=3, p_th ≈ 13%.
  - Noise: generalized bit-flip. With probability p one of X, X², …, X^(d-1) is applied, chosen uniformly. This equals qudit depolarizing with p_phys = q(1−1/d). **Code-capacity: perfect syndrome measurement.**
- **Anwar, Brown, Campbell, Browne**, "Efficient decoders for qudit topological codes", New J. Phys. 16, 063038 (2014), arXiv:1311.4895, DOI 10.1088/1367-2630/16/6/063038.
  - [SIM] Qubit toric code: Bravyi–Haah HDRG 6.7%, refined HDRG 8.4%, SDRG 8.2%; hashing bound 11.0028%.
  - [SIM] Refined HDRG saturates near 18% at high d because of a percolation effect. Enhanced HDRG with an initialization step reaches about 30% at high d. SDRG runs up to d=19 and costs O(d⁴), down from O(d⁷).
  - Noise: independent X and Z errors. Total probability p per type, split uniformly over the d−1 nontrivial powers, so each power has probability p/(d−1). **Code-capacity.**
- **Watson, Anwar, Browne**, "A fast fault-tolerant decoder for qubit and qudit surface codes", Phys. Rev. A 92, 032309 (2015), arXiv:1411.3028.
  - [SIM] Includes syndrome-measurement errors (phenomenological model). The threshold **exceeds 8% at high enough d**. Per-d numbers were not extracted. Noise is generalized uncorrelated bit-flip on data and measurements, still with the uniform-shift structure.
- **Marks, Jochym-O'Connor, Gheorghiu**, "Comparison of memory thresholds for planar qudit geometries", New J. Phys. (2017), arXiv:1701.02335, DOI 10.1088/1367-2630/aa939a.
  - [SIM] Qubit color code: 9.75% with clustering decoder, 11.4% with surface-projection decoder. At large d the qudit threshold rises by up to 75% and levels off near **17.1%**. **Code-capacity depolarizing.**
- **Keppens, Eggerickx, Levajac, Simion, Sorée** (imec/KU Leuven), "Qudit vs. qubit: simulated performance of error correction codes in higher dimensions", arXiv:2502.05992 (Feb 2025, v2 Sep 2025), DOI 10.1103/2w52-qd2j.
  - [SIM] Smallest qudit code plus a flag qudit, under **circuit-level** noise: "comparable" error thresholds **of order 10⁻⁴ for d = 2, 3, 5**.
  - The full-text extraction says one p is used for every d, so the effective error grows as p(q²−1)/q². Reported logical-error ratios (qudit/qubit) at distance 3 are 0.57–0.87, favouring qudits. Distance 3 only. Caveat: the extraction tool may have mixed in content from the Sdim paper below, so treat these ratios as provisional.
- **Kabir, Huang, Nguyen, Kiran, Ghosh, Kim, Keppens, Sorée**, "Sdim: a qudit stabilizer simulator", arXiv:2511.12777 (2025).
  - [SIM] One circuit-level threshold, for [[5,1,3]]_7. Logical-error curves are lower as q rises from 3 to 5 to 7 **at equal p**. No threshold-vs-d table.

**Adversarial read on the threshold-vs-d claims.**
(i) Almost all of these results are code-capacity or phenomenological. None is a full circuit-level surface-code study at large distance with gate noise that depends on d.
(ii) The noise models hold total error probability per qudit fixed at p as d grows, and spread it over d−1 shifts. This is the "flat" assumption, and it builds in the advantage. Experiments (section 3) show per-operation error rising with d on most platforms.
(iii) A higher threshold in p tells you nothing unless physical p(d) is known. My toy model (section 5) shows a 1.45–2.6× threshold gain can be erased by error growth of about d^1–d^2.
(iv) Qudit-dimension MWPM/RG decoding is heavier. Anwar's SDRG scales as O(d⁴), and real-time decoding cost has not been costed.

### 1b. Magic-state distillation and non-Clifford gates
- **Campbell, Anwar, Browne**, "Magic state distillation in all prime dimensions using quantum Reed-Muller codes", Phys. Rev. X 2, 041021 (2012), arXiv:1205.3104.
  - [THEORY] Ququint (d=5) protocol: **depolarizing threshold 36.3%**. The authors say its yield beats the qubit counterpart "by many orders of magnitude" over a large parameter region. Errors are suppressed quadratically per round. The qutrit protocol "performs well".
  - Caveat: performance got worse for d>5 in this family, as stated by Campbell 2014.
- **Campbell**, "Enhanced fault-tolerant quantum computing in d-level systems", Phys. Rev. Lett. 113, 230501 (2014), arXiv:1406.3055.
  - [THEORY] Codes with n = d−1 and distance D = ⌊(d+1)/3⌋. The efficiency exponent γ = log n / log D can approach 1 as d grows, which means distillation overhead falls with d. "Performance is always enhanced by increasing d."
  - Comparison point: "far ahead" of Bravyi–Kitaev 2005, comparable with modern qubit block codes.
  - Adversarial: γ→1 requires large d, where per-operation error is worst. All noise is on input states only, with perfect Cliffords.
- **Watson, Campbell, Anwar, Browne**, "Qudit colour codes and gauge colour codes in all spatial dimensions", Phys. Rev. A 92, 022312 (2015), arXiv:1503.08800.
  - [THEORY] Transversal non-Clifford phase gates in 3D+ qudit color codes, saturating Bravyi–König except in finite special cases. Gauge fixing avoids distillation. No thresholds given.
- Since 2018–2025 qubit magic-state work has improved sharply (e.g. Litinski 2019 "Magic state distillation: not as costly as you think"; magic-state cultivation, Gidney–Shutty–Jones 2024). The 2012–2014 qudit comparisons were against old qubit baselines. **No paper found re-benchmarks qudit distillation against cultivation.**

### 1c. Gate synthesis savings
- **Gokhale, Baker, Duckering, N. Brown, K. Brown, Chong**, "Asymptotic improvements to quantum circuits via qutrits", ISCA 2019, arXiv:1905.10481, DOI 10.1145/3307650.3322253.
  - [SIM] Uses |2⟩ as temporary storage to build an N-controlled Toffoli in **log depth with no ancilla**, versus linear depth for qubits. Reports **70× fewer two-qudit gates**, and >90% vs <30% mean simulated fidelity under their near-term noise models.
  - NISQ-oriented. No FT costing.
- **Nikolaeva, Zalivako, …, Fedorov, Kolachevsky**, "Scalable improvement of the generalized Toffoli gate realization using trapped-ion-based qutrits", Phys. Rev. Lett. 135, 060601 (2025), arXiv:2407.07758. 171Yb+ optical qutrits. [MEAS] The fetched page gave no fidelity numbers.
- **Godwood, Kürkçüoğlu, Perdue, Maneyro, Roggero**, "Fault-tolerant resource comparison of qudit and qubit encodings for diagonal quadratic operators", arXiv:2604.26792 (Apr 2026, v3 Jul 2026), DOI 10.1103/832q-bqlx.
  - [THEORY] **The only end-to-end FT non-Clifford cost comparison found.**
  - Product formulas: qudits would need an *exponentially* stronger per-primitive synthesis advantage to win asymptotically.
  - LCU/block encoding: **qubits are asymptotically cheaper in d**.
  - Qudits may give constant-factor savings at low d, mainly for LCU, and only with idealized code switching.
- Applies to FTQC: once a code exists, Toffoli and Clifford+T synthesis become logical-level costs. The NISQ qutrit-ancilla trick does not carry over directly. It needs a logical qutrit code with its own magic states.

### 1d. Measurement-free / autonomous QEC using larger Hilbert spaces
These are mostly single-ion "qubit-in-a-qudit" codes.
- **DeBry, Meister, Valdes Martinez, Bruzewicz, Shi, Reens, McConnell, Chuang, Chiaverini**, "Error correction of a logical qubit encoded in a single atomic ion", arXiv:2503.13908 (Mar 2025).
  - [MEAS] 40Ca+ D5/2 manifold (6 levels), spin-cat/binomial code, measurement-free correction using the motional mode.
  - Error reduced by up to **2.17(16)×** versus the unencoded ground-state qubit. Coherence improvement Λ = 1.53(7) (beyond break-even).
  - Authors say it does not yet reach ~1% surface-code threshold quality.
- **Li, Mei, …, Lin, Du (USTC)**, "Beating the break-even point with autonomous quantum error correction", arXiv:2504.16746 (2025).
  - [MEAS] 40Ca+ D5/2, 4 Zeeman levels. With injected 10 Hz magnetic noise, logical lifetime 11.6 ms vs physical 0.9 ms (Λ ≈ 12.9±2.6). **Under ambient conditions, Λ ≈ 2.3±1.4**, so the advantage there is uncertain. Cycle time 3.2 ms.
- Takeaway: here the extra levels serve as **redundancy to encode a qubit**, not as a computational alphabet. This is a real but separate use of large d. Its natural rival is bosonic qubits (section 2).

### 1e. End-to-end qudit vs qubit FTQC resource estimates
- **Not found** for a fixed algorithm with physical units and wall-clock time on a fault-tolerant qudit surface/color code.
- Closest work:
  - Godwood et al. 2026: logical non-Clifford counts only.
  - Keppens et al. 2025: distance-3 memories.
  - Nord Quantique 2024: a bosonic qubit architecture, not qudits.

**Could not verify (section 1):**
- Per-d threshold tables in Anwar 2014 and Watson 2015 (figures not extracted).
- The exact PRA/PRX/PRL venue lines for Duclos-Cianci 2013, Campbell 2012 and Campbell 2014, which are from my memory.
- Numeric T-count tables in Godwood 2026.
- Whether the Keppens 2025 ratios (0.57–0.87) are attributed correctly.
- Any circuit-level, large-distance qudit surface-code threshold with d-dependent gate noise. I believe none exists.

---------------------------------------------------------------------
## 2. Bosonic codes as large-alphabet hardware

- **Brock, Singh, Eickbusch, Sivak, Ding, Frunzio, Girvin, Devoret** (Yale), "Quantum error correction of qudits beyond break-even", Nature 641, 612 (2025), arXiv:2409.15065, DOI 10.1038/s41586-025-08899-y.
  - [MEAS] GKP in a 3D cavity (tantalum transmon ancilla), with reinforcement-learning-optimised sBs QEC.

    | d | logical GKP lifetime | best Fock physical | gain |
    |---|---|---|---|
    | 2 | 1537±12 μs | 851±9 μs | 1.81±0.02 |
    | 3 | 886±3 μs | 488±7 μs | 1.82±0.03 |
    | 4 | 620±2 μs | 332±6 μs | 1.87±0.03 |

  - **The gain is flat at about 1.8, but absolute logical lifetime falls about 2.5× from d=2 to d=4.**
  - Information-weighted, from my own arithmetic: lifetime × log2 d gives 1537, 1404, 1240 μs·bit. The ququart stores 2 bits but each bit is less protected. Per bit, the qubit GKP is still ahead on memory time.
  - Why: stabilizer length grows as √(πd) and codeword spacing as 1/√d, so more energy/photons are needed. Simulated cavity dephasing grows in relative weight with d.
  - Device: cavity T1 631 μs. The qubit gain here (1.81) is below the 2.3 previously reported on the same device.
- **Nord Quantique**: Lemonde, Lachance-Quirion, Duclos-Cianci, Frattini, Hopfmueller, Gauvin-Ndiaye, Camirand-Lemyre, St-Jean, "Hardware-efficient fault tolerant quantum computing with bosonic grid states in superconducting circuits", arXiv:2409.05813 (Sep 2024).
  - [THEORY/TARGET] One mode per logical qubit (single-mode GKP), or two modes (Tesseract). About 10 modes per multi-post cavity. GKP states with mean photon number ~9. MHz logical clock projected.
  - Encodes **qubits**, not qudits. The large Hilbert space is used as redundancy.
- Nord Quantique Tesseract press release, 29 May 2025 (The Quantum Insider article). [PRESS]
  - Multimode Tesseract qubit. 12.6% of data discarded per round by post-selection. "No measurable decay" over 32 QEC rounds.
  - Roadmap: >100 logical qubits by 2029. A 1,000+ logical-qubit machine in ~20 m². RSA-830 in ~1 h using 120 kWh.
  - Press-level, post-selected. The energy figures in the article look internally inconsistent.
- Cat and dual-rail codes are not pursued here in depth. They use large oscillator spaces to make **biased-noise or erasure qubits**, again large Hilbert space spent on redundancy, not alphabet.
- Fermilab SQMS: **Kim, Roy, …, Koch, Grassellino, Chakram, Romanenko, Lu**, "Ultracoherent superconducting cavity-based multiqudit platform with error-resilient control", arXiv:2506.03286 (Jun 2025, v4 Jul 2026), FERMILAB-PUB-25-0379-SQMS.
  - [MEAS] Two-mode SRF cavity. Photon lifetimes 20.6 ms and 15.6 ms; dephasing >40 ms. Fock states up to N=20 with >95% fidelity.
  - Two-mode entanglement about 99.9%, but **coherence-limited estimate and post-selected**. No qudit QEC.
- Roy, Kim, Romanenko, Grassellino, "Qudit-based quantum computing with SRF cavities at Fermilab", PoS LATTICE2023 453, 127 (2024). Qualitative.

**Dimension verdict for bosonic platforms.** In bosonic hardware the large space mostly buys *redundancy for a qubit* (GKP, cat, binomial, Tesseract). Spending it on a logical *qudit* (Brock 2025) keeps break-even gain flat but cuts absolute logical lifetime roughly in proportion to d. That is about neutral to slightly negative per stored bit at d ≤ 4.

**Could not verify (section 2):**
- Brock's Δ_eff and photon numbers vs d.
- Any qudit GKP logical *gate* fidelities.
- Nord Quantique peer-reviewed Tesseract numbers.
- Whether SQMS has done any cavity-qudit RB.

---------------------------------------------------------------------
## 3. Experiments by platform: error vs d

### Trapped ions
- **Ringbauer, Meth, Postler, Stricker, Blatt, Schindler, Monz** (Innsbruck), "A universal qudit quantum processor with trapped ions", Nat. Phys. 18, 1053 (2022), arXiv:2109.06903, DOI 10.1038/s41567-022-01658-0.
  - [MEAS] 40Ca+, 8 levels per ion, d ≤ 7 computational (one level kept for readout).
  - Error per single-qudit Clifford (RB): **2(2)×10⁻³ at d=3** and **1.0(2)×10⁻² at d=5**. Per pulse: 2.0×10⁻⁴ (d=3) and 3.2×10⁻⁴ (d=5).
  - Two-qutrit gates: CEx 97.5(2)%, CInc 93.8(2)%.
  - Readout ~3×10⁻³ error at ~500 μs. **Sequential fluorescence readout time grows linearly with d.**
  - Spin coherence ~100 ms with shielding.
  - Error per Clifford grows ~5× from d=3 to 5, because the number of pulses grows.
- **Hrmo, Wilhelm, Gerster, van Mourik, Huber, Blatt, Schindler, Monz, Ringbauer**, "Native qudit entanglement in a trapped ion quantum processor", Nat. Commun. 14, 2242 (2023), arXiv:2206.04104, DOI 10.1038/s41467-023-37375-2.
  - [MEAS] SPAM-corrected two-qudit gate fidelity: **d=2 99.6(1)%, d=3 98.7(2)%, d=4 97.0(2)%, d=5 93.7(3)%.**
  - "Degrades quadratically with dimension." Local pulses grow ~d², entangling pulses ~d.
  - My fit: error ∝ d^3.0 (Python, toy-model script).
- **ERC QUDITS** (Innsbruck, grant 101039522, €1.50M, 2023–2027), CORDIS periodic report covering Jan 2023–Jun 2025. [Project-report claim]
  - Local operations quality "does not decrease" with d. Entangling error "largely independent" of d. **No numbers.**
  - **Conflicts with Hrmo 2023**, which used an earlier gate scheme. Treat as unverified until published with numbers.
- **Low, Zutt, Tathed, Senko** (Waterloo), "Quantum logic operations and algorithms in a single 25-level atomic qudit", arXiv:2507.15799 (Jul 2025).
  - [MEAS] 137Ba+, d=25. Average SPAM fidelity **99.51(5)% over 25 levels**. SPAM error scales linearly or sub-linearly with d.
  - Contrast drops with d, sharply above d≈17. Projected contrast loss <10⁻⁴ for d ≤ 10 with demonstrated technology, 1.0(2)×10⁻³ at d=16 [projection].
  - Bernstein–Vazirani with 3 virtual qubits: 83.8(8%) success. CCCNOT truth table 99.5(2)%.
  - Single ion only, no entangling gates.
- **Shi, Sinanan-Singh, Burke, Chiaverini, Chuang** (MIT), "Efficient implementation of a quantum algorithm with a trapped ion qudit", arXiv:2506.09371 (2025); Nat. Commun. (2026) per the user brief, not confirmed by me.
  - [MEAS] 137Ba+, multi-tone control (O(d) pulses vs O(d²) Givens).
  - Grover d=5: ASP 96.8(3)% (theory max 96.7%). d=8: ASP 69(6)% (max 78%).
  - Coherence 3(1) ms at d=5 and 9(1) ms at d=8. ~0.4% and ~1% decoherence error per pulse.
  - Single ion, no entanglement. The comparison against qubit Grover (~44–51%) is against older uncorrected experiments, so this is not a fair system comparison.
- **Tirler, Heinz, Gerster, John, Pareek, Gollerthan, Meth, Müller, Ringbauer**, "Demonstration of logical gates on a fault-tolerantly encoded logical qutrit", arXiv:2611.35242 (submitted 30 Nov 2026, v2 9 Dec 2026).
  - [MEAS] Qutrit Steane-code generalization. FT encoding F=0.947(7). Up to 81 logical single-qutrit Cliffords with average F=0.9923(4). FT logical magic-state preparation F=0.96(3).
  - **First FT logical-qutrit gate demo found.** No logical-vs-physical break-even comparison was visible in the abstract.
- **Nikolaeva et al.** (Lebedev/RQC), 171Yb+ qutrits, PRL 135, 060601 (2025). See 1c. No numbers extracted.

### Superconducting transmons and cavities
- **Goss, Morvan, Marinelli, Mitchell, Nguyen, Naik, Chen, Jünger, Kreikebaum, Santiago, Wallman, Siddiqi** (Berkeley), "High-fidelity qutrit entangling gates for superconducting circuits", Nat. Commun. 13, 7481 (2022), arXiv:2206.07216.
  - [MEAS] Two-qutrit CZ† 97.3(1)%, CZ 95.2(3)% (process fidelity).
  - Compare: transmon qubit CZ is routinely 99.5–99.9%. That last figure is general knowledge, not from this source.
- **Nguyen, Goss, Siva, Kim, Younis, Qing, Hashim, Santiago, Siddiqi**, "Empowering a qudit-based quantum processor by traversing the dual bosonic ladder", arXiv:2312.17741 (Dec 2023); Nat. Commun. (2024) per index, venue not confirmed.
  - [MEAS] Ququart native single-qudit gate fidelity 99.78(2)% (RB). 12 native gates per d=4 Clifford. CCZ via qutrit shelving 96.0(3)%.
- **Wang, Parker, Champion, Blok** (Rochester), arXiv:2407.17407 (Jul 2024).
  - [MEAS] Transmon, up to 12 levels seen, control to d=10, 10-state readout.
  - **T1 per transition falls: 64 μs (1→0), 34 (2→1), 24 (3→2), 17 (5→4), 13 μs (9→8)** (bosonic enhancement plus dielectric loss).
  - Readout-induced decay during a 2.2 μs readout pulse: up to ~3% for |1⟩ and **~16% for |9⟩**.
  - Qubit-like gates in each adjacent subspace have e_f < 3×10⁻³.
- **Champion, Wang, Parker, Blok**, "Efficient control of a transmon qudit using effective spin-7/2 rotations", Phys. Rev. X 15, 021096 (18 Jun 2025).
  - [MEAS] Native displacement gate fidelity: 0.9971 (d=3), 0.9931 (d=5), 0.9895 (d=8).
  - **Full qudit Clifford fidelity: 0.985 (d=3), 0.874 (d=5), 0.57 (d=8).**
  - Readout assignment 88.3%. d=8 QFT 0.91(6).
  - My fit: native gate error ∝ d^1.32.
- **Cao, Bakr, …, Leek** (Oxford/OQC), arXiv:2303.04796. Ququart emulating 2 qubits for VQE. Quantum Sci. Technol. (2024) per DOI. No fidelity numbers extracted.
- Seifert et al., "Exploring ququart computation on a transmon using optimal control", arXiv:2304.11159; PRA 108, 062609 (2023). Not read in detail.

### Neutral atoms
- **Burshtein, Fraenkel, Goldstein, Finkelstein** (Tel Aviv), "Robust control and entanglement of qudits in neutral atom arrays", arXiv:2508.16294 (2025).
  - [SIM only] 171Yb nuclear-spin qutrit CZ: 0.994 (0.993 with crosstalk). Comparable to 0.998⁴ ≈ 0.994 for the qubit-equivalent decomposition, i.e. **no fidelity advantage, roughly parity**.
- **Krondorfer, Diez, Hauser** (Graz), "Single qudit control in 87Sr via optical nuclear electric resonance", arXiv:2506.23143 (Sep 2025).
  - [SIM only] d=10, π-pulses >99.9% at 3000 G.
- No experimental neutral-atom qudit two-qudit gate RB found.

### Photonic
- **Liu, Ren, Wan, Zhu, Cheng, Wang, Shi, Xi, Huber, Friis, Gao, X.-L. Wang, H.-T. Wang**, "Heralded high-dimensional photon-photon quantum gate", arXiv:2407.16356 (2024).
  - [MEAS] d=4 OAM. Process fidelity bounded in [0.64, 0.82]. Success probability 1/8 by theory (independent of d).
  - The authors say ≥13 two-qubit gates would be needed to decompose it.
- Science Advances, DOI 10.1126/sciadv.adv5718 (4 Jul 2025, HUST Wuhan), "Ultracompact 3D integrated photonic chip for high-fidelity high-dimensional quantum gates". Numbers not extracted.

### Spin qudits
- **Fernández de Fuentes, Botzem, …, Dzurak, Morello** (UNSW), "Navigating the 16-dimensional Hilbert space of a high-spin donor qudit with electric and magnetic fields", Nat. Commun. 15, 1380 (2024), arXiv:2306.07453, DOI 10.1038/s41467-024-45368-y.
  - [MEAS] 123Sb donor (electron × I=7/2 nucleus, 16-dim). Nuclear gate fidelity >99.8%.
- **Yu, Wilhelm, Holmes, …, Blume-Kohout, Ladd, …, Morello**, "Schrödinger cat states of a nuclear spin qudit in silicon", arXiv:2405.15494; Nat. Phys. (2025).
  - [MEAS] d=8. Cat-state fidelity 0.874–0.913 (phase-corrected). T2* 49 ms (covariant Ramsey), T2 114 ms (echo); cat-state T2* 15.0 ms, **shorter than for smaller cats**. This is the error-vs-"size" penalty.
  - The aim is a qubit encoded in d=8 to correct first-order rotations. That is redundancy again, not alphabet.
- Molecular spin qudits (TbPc2 etc.) were not covered in this pass.

**Cross-platform pattern.**
- Per-*pulse* errors can be flat in d: Innsbruck 2.0→3.2×10⁻⁴ per pulse.
- Per-*gate* errors grow because the pulse count grows: O(d²) with Givens rotations, O(d) with multi-tone or spin-rotation control.
- On transmons, coherence of higher levels falls roughly as 1/n.
- Readout time or error grows with d: sequential fluorescence in ions; shelving and readout-induced decay in transmons.
- Two-qudit gate error rises 0.4% → 6.3% for d = 2 → 5 (Innsbruck 2023). This is the decisive number, and the newer "independent of d" claim is unpublished.

**Could not verify (section 3):**
- Innsbruck numbers behind the ERC "independent of d" statement.
- MIT Grover Nat. Commun. 2026 publication details.
- 171Yb+ qudit fidelities.
- Neutral-atom experimental qudit gates.
- Photonic chip fidelities (Sci. Adv. 2025).
- Molecular spin qudits.
- Qudit leakage rates. Leakage *out of* the d-level space exists but was not quantified in any source read.
- Crosstalk vs d.
- Calibration time vs d. Nobody reports it, but the number of transitions to calibrate grows ~d to d².

---------------------------------------------------------------------
## 4. Industry
- **Alpine Quantum Technologies (AQT, Innsbruck spin-out)**: trapped-ion qubit systems on Amazon Braket (Nov 2025) and Scaleway (Feb 2026). [PRESS] **No public qudit product or qudit FTQC roadmap found**, even though the Innsbruck lab is the qudit leader.
- **QuDoor**: trademark of Guokaike Quantum Technology (Beijing), founded Jan 2019. Released the "Tiansuan-1" modular ion-trap machine on 21 Feb 2023 (China Daily, 1 Mar 2023). [PRESS] **No qudit claims found.** The QDoor arXiv:2307.09529 paper is unrelated (QNN backdoor attacks).
- **Nord Quantique**: bosonic GKP/Tesseract qubits. [PRESS] Claims listed in section 2. A large-Hilbert-space play, but it encodes qubits.
- **Quantum Brilliance**: diamond NV room-temperature qubits. No qudit FTQC claim found.
- **No company was found publicly pursuing qudit-logic FTQC** as its main roadmap. The Quantum Insider "qudit investments" tag held one unrelated item (Haiqu, Jan 2026).
- Qudit work remains academic: Innsbruck, Waterloo, MIT, Berkeley, Rochester, Fermilab SQMS, UNSW, Lebedev/RQC.

**Could not verify (section 4):** any qudit-specific startup; whether AQT or Quantinuum use qudit levels internally (e.g., for shelving or erasure); Nord Quantique's peer-reviewed results.

---------------------------------------------------------------------
## 5. Synthesis and toy model
Script: /home/claude/hd-work/scripts/qudit_ftqc_toy_model.py
Output: /home/claude/hd-work/scripts/qudit_ftqc_toy_model_output.txt
**TOY MODEL.**

Assumptions:
- Qubit circuit threshold 1%.
- Qudit threshold scaled by the Z_d hashing-bound ratio (optimistic): 1.45× (d=3), 1.72× (d=4), 2.25× (d=8), 2.63× (d=16).
- pL = 0.1·(p/pth)^((D+1)/2).
- 2D² physical units per logical unit; equal total failure per stored bit (1e-12).
- Every qudit is counted as ONE physical unit. That is generous to qudits: a d=8 ion uses the same trap site, but calibration, readout and control costs are ignored.
- Magic states, time and decoding are ignored.

Physical units per logical bit, relative to qubit (p2 = 1e-3):

| noise model p(d) | d=3 | d=4 | d=5 | d=8 | d=16 |
|---|---|---|---|---|---|
| flat | 0.43 | 0.27 | 0.24 | 0.14 | 0.11 |
| p2·log2 d | 0.63 | 0.50 | 0.43 | 0.39 | 0.30 |
| p2·(d−1) | 0.75 | 0.79 | 0.78 | 1.06 | 3.41 |
| Champion transmon fit (∝d^1.32) | 0.63 | 0.59 | 0.68 | 0.86 | 3.91 |
| Hrmo ion two-qudit fit (∝d^3.0) | 1.46 | 3.75 | 44 | fail | fail |

At p2 = 3e-3 (closer to threshold) the qudit window shrinks. Linear growth already loses at d=3 (1.11), and the Champion fit loses at d ≥ 5.

Break-even exponent β, for p(d) = p2·(d/2)^β:
- p2 = 1e-3: β* ≈ 2.2 (d=3), 1.9 (d=4), 1.4 (d=8).
- p2 = 3e-3: β* ≈ 1.6, 1.3, 1.0.

**With no threshold gain from d** (sensitivity check, relevant because the circuit-level result of Keppens 2025 is "comparable" thresholds):
- flat: 0.53 / 0.42 / 0.28 (d = 3 / 4 / 8)
- log2 d: 0.87 / 0.91 / 1.06, i.e. **about break-even**
- linear: 1.15 / 1.59 / 11.5, i.e. loses
- Champion fit: 1.00 / 1.16 / 6.4

This supports the rule of thumb that **qudits win only if the error per qudit-operation grows more slowly than about log2 d** (no threshold gain), or more slowly than about d^1–d^2 (if the full hashing-bound threshold gain really holds at circuit level).

### Conditions
- **Qudits win if:**
  - Two-qudit gate error is nearly flat in d (the ERC claim).
  - Readout and leakage do not grow.
  - Circuit-level thresholds rise with d as code-capacity studies suggest.
  - Magic-state overhead falls with d (Campbell 2014) against *current* qubit methods such as cultivation.
  - The system cost is per physical carrier (trap site, cavity, atom) rather than per control line.
- **Qudits lose if:**
  - The measured trend holds: Innsbruck two-qudit error ∝ d^~3 (2023); transmon higher-level T1 ∝ ~1/n; qudit Clifford fidelity falling to 0.57 at d=8 (Champion 2025); readout time ∝ d.
  - Or if algorithms are dominated by logical non-Clifford synthesis, where Godwood 2026 finds qubits asymptotically cheaper for LCU.

### Unmeasured quantities
- Two-qudit gate fidelity vs d with the *new* d-independent scheme.
- Two-qudit RB for d ≥ 4 on any platform except Innsbruck 2023.
- Qudit leakage rates.
- Crosstalk vs d.
- Calibration time and drift vs d.
- Mid-circuit qudit readout fidelity and duration in a multi-ion register.
- Circuit-level qudit surface-code thresholds at distance ≥ 5.
- Logical qudit below-threshold scaling (Λ) on any platform.
- Real-time decoder latency for Z_d codes.
- Qudit magic-state cultivation.
