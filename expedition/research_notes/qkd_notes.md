# QKD / entanglement distribution: raw notes for the HD-encoding dossier

Compiled 2026-12-15. Arithmetic: /home/claude/hd-work/scripts/qkd_calc.py (run with python3; every derived number below comes from it).
Tags: [M] measured/demonstration, [T] theory bound, [D] derived by me from published numbers, [Mod] my model output, [P] press claim, [K] from background knowledge, not re-fetched in this pass.

---
## 1. Fundamental limits

- **PLOB bound** [T]: secret-key capacity of a pure-loss bosonic channel is -log2(1-eta) bits per channel use (per mode), which is about 1.44 eta at high loss. Pirandola, Laurenza, Ottaviani, Banchi, "Fundamental limits of repeaterless quantum communications", Nat. Commun. 8, 15043 (2017), DOI 10.1038/ncomms15043. The 1.44 eta scaling was confirmed from the paper text (PMC5414096). The paper extends the bound to multiband channels as a sum over bands. The exact formula is an image in the PMC render, so it was not read as text.
- **TGW bound** [T][K]: log2((1+eta)/(1-eta)), about 2.88 eta. Takeoka, Guha, Wilde, Nat. Commun. 5, 5235 (2014). It is a factor of 2 looser than PLOB at high loss.
- Per-mode values computed [D]:

| loss | eta | PLOB bits/mode | TGW |
|---|---|---|---|
| 2.2 dB | 0.603 | 1.33 | 2.01 |
| 4 dB | 0.398 | 0.732 | 1.22 |
| 10 dB | 0.100 | 0.152 | 0.290 |
| 20 dB | 0.010 | 0.0145 | 0.0289 |
| 22 dB | 6.3e-3 | 9.1e-3 | 1.8e-2 |
| 34 dB | 4.0e-4 | 5.7e-4 | 1.1e-3 |
| 42.5 dB | 5.6e-5 | 8.1e-5 | 1.6e-4 |

- **What "mode" means in each degree of freedom.** The bound counts orthogonal bosonic modes used per second, M = (number of temporal modes per second) x (spatial modes) x (polarizations) x (spectral channels).
  - Time-bin: each resolvable bin is a mode. The bin rate is set by jitter, pulse width and modulator bandwidth. A d-bin frame is d modes.
  - Frequency-bin: each spectral bin is a mode, but its time-bandwidth cost is the same. A frame of d frequency bins at symbol rate R uses about d*R modes/s.
  - Path, core or OAM: each spatial mode is a mode. A d-core MCF gives d modes per time slot.
- **Consequence.** A d-dimensional symbol spread over d modes is bounded by d * PLOB(eta) per symbol. It can never beat the per-mode capacity of the same modes. One photon per frame gives at most eta*log2(d) key bits per frame, so the best case versus the bound is log2(d)/(1.44 d) at high loss. This is the PI's argument and it is correct as a statement about capacity.
- **Where the bound is not the binding constraint.** Every practical DV-QKD system sits 1 to 3 orders of magnitude below PLOB. In the best case, Li 2023 (polarization BB84) reaches 3.5% of PLOB per mode at 2.2 dB and 6.5% at 19.6 dB [D]. HD experiments reach 0.3% to 2% of PLOB per mode [D]. At short and medium distance the limit is therefore engineering, mostly detector throughput, and not mode capacity. The question becomes which resource is scarce:
  - (a) Detector count rate (dead time) or detector count: HD gives up to log2(d) bits per detection, before error penalties.
  - (b) Source pair flux in SPDC/entanglement, where per-mode occupancy is held at about 1e-3 to 1e-2 by multi-pair noise: HD encodes in which mode is occupied (like pulse-position modulation) and recovers the timing information that would otherwise be discarded.
  - (c) Photon-starved free-space links with a lot of background: fine time binning acts as a filter, which raises noise tolerance (see section 5).
  - (d) Electronics clock / modulator bandwidth versus detector jitter: if jitter allows bins much finer than the transmitter can clock symbols, HD frames fill the gap. Caveat: with prepare-and-measure time-bin, the transmitter must still place pulses with bin resolution (Islam used a 10 GHz pattern generator for 2.5 GHz bins), so this gain is mostly confined to CW energy-time sources.

Could not verify: the TGW formula and its citation were not re-fetched in this pass ([K]). I did not read the exact PLOB multiband/bandwidth expression (it is an image in the PMC render).

---
## 2. Noise tolerance vs d

- Key fraction (asymptotic, one-way post-processing) [T]: r = log2 d - H(A|B) - I_E. For the 2-basis protocol, r = log2 d - 2 h_d(Q), where h_d(Q) = h(Q) + Q log2(d-1). Source: Sheridan & Scarani, "Security proof for quantum key distribution using qudit systems", PRA 82, 030301(R) (2010), arXiv:1003.5464. Earlier work [K]: Cerf, Bourennane, Karlsson, Gisin, PRL 88, 127902 (2002).
- Thresholds computed [D]; they match the published Sheridan-Scarani Table I to 0.01%:

| d | 2-basis Q_th | (d+1)-basis Q_th | r at Q=5% (2-basis) |
|---|---|---|---|
| 2 | 11.00% | 12.62% | 0.427 |
| 3 | 15.95% | 19.14% | 0.912 |
| 4 | 18.93% | (23.17% published) | 1.269 |
| 5 | 20.99% | 25.94% | 1.549 |
| 7 | 23.72% | 29.53% | 1.976 |
| 8 | 24.70% | - | 2.146 |
| 11 | 26.82% | 33.36% | 2.554 |
| 16 | 28.97% | - | 3.037 |
| 64 | 34.62% | - | 4.829 |
| 1024 | 40.28% | - | 8.427 |

  - The 2-basis threshold approaches 50% as d goes to infinity. Growth is slow, roughly logarithmic.
  - Doubling d from 2 to 4 raises the tolerable QBER by 1.7x.
  - Caveat: QBER usually grows with d in practice. Sit 2017 measured 5% at d=2 and 11% at d=4. Even so, d=4 netted 0.65 vs 0.43 bits per sifted photon.
- Finite-key [D], using the Sheridan-Scarani finite-n formula with the corrected (2 log2 d + 3) sqrt(log2(2/eps)/n) term, eps = 1e-10, Q = 3%, error correction at the Shannon limit.
  - At n = 1e6, r_N/r_inf = 0.95 (d=2), 0.97 (d=4), 0.98 (d=16).
  - Finite-size effects are relatively slightly smaller for larger d. This is not a decisive effect.
  - Real decoy finite-key penalties, which come from estimating single-photon parameters, dominate. In practice they scale with the test-basis count statistics.
- **Cost of the MUB measurement in each DOF:**
  - Time-bin, Z basis: one timing detector suffices.
  - Time-bin, X basis: cascaded delay interferometers. Islam used 3 DIs for d=4 and states the general count as 2d-1 for d dimensions. Only a fraction of X-basis events are conclusive, and each DI must be stabilized. This affects the test basis (10% of events in Islam), so the key-rate cost is small, but complexity grows linearly with d.
  - Path/core (Da Lio 2021, dos Santos 2026): d detectors plus a d-port multiport beam splitter and d phase modulators for the basis choice, with active phase stabilization of d paths. dos Santos used a 4-core MCF multiport beam splitter. Bob-side loss was 5.7 dB in the finite-key run.
  - OAM: mode sorter. Mirhosseini 2015 had about 93% separation efficiency, but the end-to-end link transmission was only about 3.1%, because each SLM diffracted about 45% and fiber coupling was about 18%.
  - Frequency-bin: an EO phase modulator mixes bins and filters select them. Tagliavacche 2024 reports about 2.2 dB of extra post-selection loss in the X basis at d=2.
  - Energy-time: a Franson interferometer plus, for full security, a conjugate-Franson interferometer (Zhong 2015 notes that one Franson interferometer is insufficient against all non-Gaussian collective attacks).

Could not verify: the d+1 threshold for d=4 was not computed (d is not prime) and is taken from the published table. Cerf 2002 was not re-fetched. No primary analyzer insertion-loss figure was found for dos Santos or Islam.

---
## 3. Experimental record

Normalization [D]: "bits/symbol" is SKR divided by symbol (frame) rate. "Per mode" divides further by bins per frame times spatial modes. Where a paper gives a time-bin clock, I used it.

| Experiment | Encoding, d | Channel | SKR | bits/symbol | bits/mode | QBER | Detectors | Key | Tag |
|---|---|---|---|---|---|---|---|---|---|
| Islam et al. 2017, Sci. Adv. 3, e1701491, DOI 10.1126/sciadv.1701491 | time-phase, d=4; 2.5 GHz bins (400 ps bin, 66 ps pulse), 625 MHz frames | 4 dB (~20 km) | 26.2 Mb/s | 4.2e-2 | 1.05e-2 | 4.5% Z / 4.8% X | 4 SNSPDs (Quantum Opus) behind a 1:4 splitter for Z, separate X system; >70% eff, <40 ps jitter; efficiency drops above 2 Mcps | finite, N=6.25e10 | M |
| same | | 10 dB | 7.71 Mb/s (pairing inferred: dos Santos lists 3.1e-3 bits/pulse at 10 dB = 7.7e6/2.5e9) | 1.2e-2 | 3.1e-3 | | | | M, pairing D |
| Zhou, Zhou, Wu, Zeng, Yuan, Wang, arXiv:2603.12819 (2026) | DML time-phase, d=4, 312.5 MHz frames (2D baseline at 625 MHz) | 200 km (~34 dB, my estimate at <0.17 dB/km) | 4.33 kb/s | 1.4e-5 | 3.5e-6 | 2.5% / 2.0% | SNSPD, 75%, 5 Hz dark | finite, N=1e11 | M |
| same | | 250 km (~42.5 dB) | 422.68 b/s | 1.35e-6 | 3.4e-7 | 3.4% / 2.2% | | | M. Claims 4D beats 2D at all distances (2D modeled, not run), no factor given. |
| Da Lio et al. 2021, "Path-encoded high-dimensional quantum communication over a 2 km multicore fiber", npj QI (DOI 10.1038/s41534-021-00398-y per search listing), arXiv:2103.05992 | path (4 of 7 cores), d=4, 595 MHz | 2 km, 5.8 dB | 6.31 Mb/s (2D path: 3.7 Mb/s) | 1.06e-2 | 2.65e-3 | ~4.9% X avg (4.1 to 8.3% across losses) | 4 SNSPDs (85%, 100 Hz) + 2 InGaAs for stabilization | finite, n_Z=1e9 | M |
| Zahidy et al. 2024, Nat. Commun. 15, 1651, DOI 10.1038/s41467-024-45876-x | hybrid 2 cores x 2 time bins, d=4, 487 MHz | 52 km deployed 4-core MCF loop (L'Aquila), 22 dB | 51.5 kb/s | 1.06e-4 (assuming 487 MHz is the symbol rate) | 2.6e-5 | Z stable, X affected by vibration | SNSPDs | finite, n_Z=1e8, eps=1e-12 | M. Supp. Note 1 claims higher SKR and noise tolerance than 2D on the same setup, but shorter max range. |
| dos Santos, Sawada, ..., Walborn, Lima, "HD-QKD via full core-mode encoding over deployed multicore fibers", arXiv:2606.04211v2, PRX Quantum DOI 10.1103/y779-t6ry (2026) | core-mode, d=4 (all 4 cores), 2 MHz | campus MCF; 10 dB (finite run) | 12.4 kb/s | 6.19e-3 | 1.55e-3 | e_Z 1.98%, e_X 2.85%; signal QBER 2.5 to 5.1% (SNSPD) | 4 SNSPDs (~85%); InGaAs runs give 6e-5 to 9e-4 | composable finite, N=6.13e9; eps_sec = 3.8e-8 (unusual eps_sec = 1e-15*K convention) | M |
| same, asymptotic | | 2.16 / 9.36 / 10.7 / 20 dB | | 5.96e-2 / 7.63e-3 / 5.36e-3 / 4.34e-4 | | | | asymptotic | M |
| Mirhosseini et al. (Boyd, Rochester) 2015, "High-dimensional quantum cryptography with twisted light", NJP 17 (2015), arXiv:1402.7113 | OAM, d=7 | 2 m lab free space; T_link ~3.1% | ~6.5 b/s secure (raw 16.4 b/s, burst) | 2.05 bits mutual info per sifted photon (ideal 2.81) | - | 10.5% | 4 Si APDs | asymptotic | M |
| Sit et al. 2017, Optica 4, 1006, DOI 10.1364/OPTICA.4.001006 | spin+OAM, d=4 | 0.3 km Ottawa, turbulent | n/a (0.65 bits/sifted photon; 0.43 at d=2) | | | 11% (d=4), 5% (d=2) | - | - | M |
| Zhong, Zhou, ..., Shapiro, Wong 2015, NJP 17, 022002, DOI 10.1088/1367-2630/17/2/022002 | energy-time (CW SPDC), frames N=1024 x 80 ps bins | 20 km fiber (100 m: 7.0 Mb/s) | 2.7 Mb/s | 6.9 secure bits/coincidence (peak 8.7 at N=4096) | - | - | 6 WSi SNSPDs, ~90%, ~80 ps jitter, max ~1.5 Mcps | collective Gaussian, finite | M. Their BBM92 comparison was 14.5 kb/s. |
| Ali-Khan, Broadbent, Howell 2007 (the PI), PRL 98, 060503 | energy-time, ~1278-letter raw alphabet (48 ps bins over 64 ns) | lab, no channel | not given | >10 bits/photon raw at ~30% BER; 4 bits/pair at 5% BER (240 ps bins) | - | | MPD + SPCM | Franson visibility ~93%; no full proof | M |
| Tagliavacche et al. 2024, arXiv:2411.07884 | frequency-bin entanglement, d=2 (HD only proposed) | 26 km (spool 5 dB; source-detector losses 10/24 dB) | >=4.5 b/s | | | e_Z 6.5%, e_X 14.3% | 6 SNSPDs | asymptotic | M. Authors say not competitive with time-bin or polarization QKD. |
| Bulla et al., "Non-local temporal interferometry for highly resilient free-space QC", arXiv:2204.07536 (published PRX 2023 per search listing) | energy-time, d = 4 to 36 (150 ps bins) | 10.2 km free space, Vienna to Bisamberg, ~25 dB | asymptotic key; no number extracted | | | | | asymptotic | M. Key into dawn; d >= 4 needed for positive key; entanglement certified until background was about 20x signal. |

**Qubit baselines**

| Experiment | Encoding | Channel | SKR | bits/pulse | per mode | QBER | Detectors | Tag |
|---|---|---|---|---|---|---|---|---|
| Li et al. 2023, "High-rate QKD exceeding 110 Mb/s", Nat. Photon., DOI 10.1038/s41566-023-01166-4, arXiv:2307.02364 | polarization BB84, 1-decoy, 2.5 GHz | 10 km / 2.2 dB | 115.8 Mb/s | 4.6e-2 | 4.6e-2 | 0.61% | 2x 8-pixel SNSPD for Z (78% max, 0.7 ns fitted dead time, 552 Mcps at 62%) + 2 single-pixel for X | M, finite n_Z=1e8, eps_sec 1e-10 |
| same | | 50 km / 9.5 dB | 22.2 Mb/s | 8.9e-3 | | 0.35% | | M |
| same | | 101 km / 19.6 dB | 2.6 Mb/s | 1.0e-3 | | 0.56% | | M |
| same | | 328 km ULL / 55.1 dB | 233 b/s | 9.3e-8 | | 2.8% | | M |
| Grünenfelder et al. 2023, Nat. Photon., DOI 10.1038/s41566-023-01168-2 | time-bin, 2.5 GHz, 100 ps bins | 10 km / 1.58 dB | 64 Mb/s (real-time distillation) | 2.6e-2 | 1.3e-2 | ~0.4% Z | 14-pixel SNSPD, 320 Mcps at 64% | M |
| same | | 102.4 km / 16.34 dB | 3.0 Mb/s | 1.2e-3 | | | | M |
| Liu et al. 2023, "Experimental TF-QKD over 1000 km fiber distance", PRL 130, 210801, arXiv:2303.15795 | twin-field | 1002 km | 9.53e-12 bits/pulse (asymptotic); 8.75e-12 at 952 km finite | | | | ultra-low-noise SNSPDs, 0.02 Hz noise | M |

**Key observations [D]**
- At about 10 dB, dos Santos's own Table III lists:
  - single-core polarization qubit (W. Li) 8.9e-3 bits/pulse
  - their 4-core d=4 6.19e-3
  - Islam d=4 3.1e-3 (per 2.5 GHz bin)
  - Zahidy 1.4e-3

  So a single-mode qubit system beats the best 4-mode HD system per pulse by 1.44x. Normalized per spatial mode, parallel qubits would win by 5.8x.
- Islam 2017 (26.2 Mb/s) was a record at publication, when the qubit benchmark was 2.2 Mb/s at 7 dB (Lucamarini 2013, as cited by Islam). Multi-pixel SNSPDs (2023) erased the advantage: Li reaches 4.4x the rate with 1 bin per symbol.
- Zahidy at 22 dB: 1.06e-4 bits/symbol. Li scaled linearly in eta to 22 dB gives about 6.0e-4, so a single-mode qubit link is about 5.6x higher.

Could not verify:
- The full Islam Table 1 loss-to-rate mapping. Only 4 dB to 26.2 Mb/s is confirmed directly; 10 dB to 7.71 is inferred.
- Zahidy QBER values and whether 487 MHz is the symbol rate.
- The 2603.12819 fiber loss in dB and the 4D-vs-2D factor.
- Ding et al. 2017 npj QI 3, 25 (silicon PIC, MCF, d=4) numbers.
- OAM free-space records beyond 0.3 km (the survey excerpt was truncated before its tables).
- Bulla et al. numeric key rates and PRX volume.
- Any Rochester/Howell time-lens QKD receiver paper: none found in this pass.
- Toshiba/ID Quantique product claims and the Mirhosseini volume/article number.

---
## 4. Head-to-head (no published equal-resource comparison found; my model)

Model [Mod], in qkd_calc.py section 4:
- Asymptotic decoy BB84 with ideal decoy estimation, weak coherent pulses, mu optimized.
- Misalignment 1%, dark probability 1e-8 per bin, error correction f=1.1.
- d-ary error entropy h_d; key per frame = Q1 (log2 d - h_d(e1)) - f Q_mu h_d(E_mu).
- Bin rate B = 2.5 GHz. A time-bin d frame occupies d bins.
- Non-paralyzable dead time: throughput factor 1/(1 + lambda tau) per detector.
- Not modeled: within-frame blocking and X-basis analyzer loss. Both would hurt HD.

**(a) Time-domain, same bin budget**, as ratios vs polarization qubit (1 bin/symbol) and vs time-bin qubit (2 bins/frame):

| Detectors | d=4 | d=16 | d=64 |
|---|---|---|---|
| No dead time, any loss | 0.58x pol / 1.15x tb | 0.31 / 0.62 | 0.12 / 0.23 |
| Single-pixel tau=20 ns, 2 dB | 0.92 / 1.84 | 1.12 / 2.24 | 0.70 / 1.41 |
| Single-pixel tau=20 ns, 10 dB | 0.77 / 1.53 | 0.61 / 1.22 | |
| Single-pixel tau=20 ns, >=20 dB | converges to the unsaturated ratios | | |
| 8-pixel, tau_eff=0.7 ns | ~unsaturated ratios (0.59 to 0.64x pol at d=4) | | |

Analytic, zero error and unsaturated [D]:
- Key per bin relative to a polarization qubit is log2(d)/d (0.5 at d=4, 0.25 at d=16).
- Relative to a time-bin qubit it is 2 log2(d)/d (1.0 at d=4).
- Per detection it is log2(d).

**(b) Islam-like fixed budget**: 4 single-pixel detectors, tau=20 ns. HD d=4 vs one polarization channel: 1.26x at 2 dB, 1.14x at 4 dB, 0.83x at 10 dB, 0.62x at 20 dB. HD wins only while the detectors are saturated (short links).

**(c) Spatial**: 4 cores at 2.5 GHz, HD core-mode d=4 with 4 detectors.

| | vs 4 parallel qubit links (8 detectors) | vs 2 parallel qubit links (same 4 detectors) |
|---|---|---|
| No dead time | parallel wins 1.73 to 1.77x | HD wins 1.14 to 1.16x |
| tau=20 ns | parallel wins 1.09x at 2 dB, 1.61x at 20 dB | HD wins 1.25 to 1.85x |

The measured gap is larger than the model: dos Santos 4D vs 4x Li-class gives 5.8x (2 MHz clock, analyzer loss).

**Bottom line of the model:**
- On an equal-mode budget, HD always loses to parallel qubits.
  - Time-bin: by 2x at d=4 against polarization (parity against time-bin qubits) and 4x at d=16.
  - Spatial: by about 1.7x at d=4.
- On an equal-detector budget with saturated detectors, HD wins by up to about log2(d) minus error penalties: about 1.2 to 2.2x at d=4 to 16 in the model, and Islam claims about 2x.
- Multi-pixel SNSPDs (8 to 14 pixels, 300 to 550 Mcps) remove the saturation regime at 2.5 GHz.

Could not verify: no peer-reviewed paper found that runs HD against WDM/SDM parallel qubits on equal modes and detectors. Zahidy (Supp. Note 1), Da Lio (2D path) and Zhou (2D modeled) compare only against a single 2D channel on the same hardware, which is not the PI's test.

---
## 5. Entanglement distribution

- Ecker, Bouchard, Bulla, ..., Huber, "Overcoming noise in entanglement distribution", PRX 9, 041042 (2019), arXiv:1904.01552 [M]. Noise fraction tolerated while still certifying entanglement:
  - Energy-time, fixed 320-clock frame split into d bins: 0.57 (d=10), 0.76 (d=20), 0.86 (d=40), 0.93 (d=80).
  - OAM: 0.24 (d=2), 0.48 (d=3), 0.63 (d=5), 0.72 (d=7), saturating.
- Isotropic-state model [T][D]: entangled iff p > 1/(d+1). Tolerable white-noise weight is 0.667 (d=2), 0.80 (d=4), 0.909 (d=10), 0.988 (d=80). The maximum is log2(d) ebits per pair.
- Mechanism caveat (supports the PI in part): in the energy-time case the frame length is fixed, so raising d means finer bins. Each bin then collects less uniform background, so the gain is essentially temporal filtering made usable by the HD witness. A qubit link can also narrow its coincidence window, but it then discards the which-bin information. The HD version keeps that information as entanglement dimensionality and key. This is a genuine benefit, but it is set by jitter and resolution, not by "dimension" as an abstract resource.
- Herrera Valencia, Srivastav, Pivoluska, Huber, Friis, McCutcheon, Malik, "High-dimensional pixel entanglement: efficient generation and certification", Quantum 4, 376 (2020) [M]: up to 55 local dimensions, entanglement of formation up to 4 ebits, fidelity up to 94.4% (abstract), more than 100x faster certification.
- Bulla et al. (10.2 km free space) [M]: entanglement certified until background was about 20x signal. A positive key needed d >= 4. This is the strongest field evidence that HD time binning buys noise robustness in daylight free-space.
- For networks: higher ebits per pair helps only if repeaters and memories can store and swap qudits. HD Bell-state measurement with linear optics needs ancilla photons (not quantified here).

Could not verify: HD entanglement-swapping or teleportation rates; Doda et al. 2021 (PRApplied, subspace coding under extreme noise) numbers; Bulla key-rate values.

---
## 6. Verdict per encoding (summary in final report)

- **Time-bin (prepare-and-measure).**
  - Loses on modes: 0.5x a polarization qubit per bin at d=4 and 0.25x at d=16 [D, analytic]. It ties a time-bin qubit at d=4.
  - Wins only when detector count rate binds: up to log2(d) per detection; Islam claims about 2x at d=4, and my model gives 1.26x at 2 dB.
  - Multi-pixel SNSPDs have largely closed that window: 115.8 Mb/s qubit (2023) vs 26.2 Mb/s d=4 (2017).
  - The PI's view holds here, except in short-link, few-detector systems.
- **Energy-time / CW entangled.** This is HD's real home. The source has no clock, per-mode occupancy is capped by multi-pair noise, and timing information is otherwise discarded: 6.9 to 8.7 secure bits per coincidence, 2.7 Mb/s at 20 km (Zhong 2015), and noise tolerance up to 93% (Ecker 2019). The PI's frame-length argument applies only partly, because the "lost send rate" was never usable.
- **Path / core (MCF).**
  - Loses to SDM parallel qubits on equal cores: 1.7x in the model, 5.8x measured at 10 dB.
  - Wins modestly (1.15 to 1.85x) at an equal detector count.
  - Extra costs: phase stabilization across cores and multiport beam-splitter loss.
- **OAM / free space.** Analyzer loss (T_link ~3% in Mirhosseini) and crosstalk dominate. Key rates are only bits/s to the 0.65 bits/sifted-photon level at 0.3 km. There is no rate case; there is a possible noise-tolerance case in turbulence/background.
- **Frequency-bin.** Immature: 4.5 b/s at d=2. No HD key-rate case yet.
- **What would change the verdict.**
  - Cheap PNR / multi-pixel detectors push further against HD prepare-and-measure.
  - Detector-limited niches still favor HD: satellite ground stations with a few large-area detectors, mid-IR or room-temperature detectors with long dead times, and daylight free-space links with high background.
