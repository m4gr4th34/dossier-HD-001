# HD-001 Red Team, Round 1 (hostile referee)

Date: 2026-12-15. Scope: index.md, claim_ledger.csv, avenues.json, the research notes, and both model scripts. I reran qkd_calc.py and qudit_ftqc_toy_model.py. Primary sources were re-fetched where a claim carries weight: arXiv 2307.02364, 2606.04211 (abstract and HTML Table III), 2204.07536, 2206.04104, 2502.05992, 2604.26792, 2503.13908, 2403.06228, 2510.10852, 2512.13908, 2603.18212, 2509.02817, 2507.04322, and the IOP page for Zhong 2015.

Severity counts: **14 MAJOR, 19 MINOR.**

---

## MAJOR

**1. MAJOR: the "mode" accounting ignores polarisation, so the central "equal modes, the alphabet always loses" claim is false by the page's own definition and contradicts its own script.**
- At issue:
  - Section 02: "per time slot the alphabet carries log2 d divided by d of what a polarisation qubit carries" and "Per mode, a large alphabet cannot win."
  - Section 06: "On equal modes the alphabet always loses."
  - Avenue "Equal modes: the alphabet always loses…"
  - Avenue "Per time slot…" (ESTABLISHED); claims Q2, M1, M2, N04, N05, N13, N20, N23.
- What is wrong:
  - The page defines a mode as "one time window, one frequency band, one spatial path, one polarisation". A polarisation qubit occupies **two** modes (H and V) in each slot. A single-polarisation time-bin frame of d slots occupies d modes.
  - Counted per mode in the page's own ideal (one photon per frame), the information is log2(n)/n for n modes. That gives 0.500 for a polarisation qubit, a time-bin qubit or a d=4 alphabet, and **0.528 for d=3**. Per mode, then, d=4 ties the qubit and d=3 beats it.
  - In qkd_calc.py section 4, the like-for-like equal-mode comparator is the time-bin qubit. Against it the d=4 alphabet makes **1.13 to 1.16x** the key at every loss ("tb-d4 … 1.15x tb"). The 0.58x figure compares d=4 against a qubit that uses twice the modes per slot.
  - Section 4c has the same flaw. Four parallel polarisation-qubit cores use 8 modes per slot, against 4 for the core alphabet. Per mode, the alphabet wins by about 1.15x (1.73/2).
  - N13 has the same flaw: Li 2023 sits at about 1.7% of PLOB per mode, not 3.5%.
- Also: the avenue "Per time slot …(log2 d)/d" cites pirandola2017, but PLOB says nothing about that ratio. The ratio is the dossier's own derivation under a one-photon-per-frame assumption, so ESTABLISHED is the wrong label for it.
- Fix:
  - Re-derive every "per mode" statement with polarisation counted.
  - Rename M1 to "equal time slots", and state its comparator as a dual-polarisation qubit.
  - Add the equal-mode time-bin-qubit ratio (1.15x for the alphabet) to the page.
  - Withdraw "on equal modes the alphabet always loses" and "per mode a large alphabet cannot win". The PLOB ceiling applies equally to every encoding, so it favours none of them.
  - Relabel the avenue "Per time slot…" OPEN-CAVEATED ("one photon per frame, single polarisation"), and drop pirandola2017 as its support.
  - Re-test T1 against this. As now written, the dossier's own model refutes the QKD half of T1.

**2. MAJOR: the claim that the alphabet wins on equal detectors only while they saturate is contradicted by the dossier's own script.**
- At issue: section 06 ("On equal detectors it wins only while the detectors are the bottleneck"), avenue 6 title ("it wins while they saturate"), and claim M3.
- What is wrong:
  - qkd_calc.py section 4c with **no dead time (τ=0)**: on the same 4 detectors, the d=4 core alphabet beats two parallel qubit links by 1/0.88, 1/0.87 and 1/0.86 = **1.14 to 1.16x** at 2, 10 and 20 dB. So it wins with unsaturated detectors too.
  - The page's "1.25 to 1.85x" is the τ=20 ns case only, and the page does not say so.
- Fix:
  - Report both rows.
  - Restate the result as "on equal detectors the core alphabet wins modestly at any loss in this model, more while saturated".
  - Revise the section closer and the avenue title to match.

**3. MAJOR: the qubit comparator 8.9e-3 bits/pulse is Li 2023's measured point at 9.5 dB, not at 10 dB, and "per pulse" is not a common unit. The 5.8x figure is inflated and not like-for-like.**
- At issue: section 05; the avenue "On one axis…"; Q8, N15, N16; the closing line of section 05 ("lose to plain qubits on the same fibre").
- Evidence:
  - 22.2 Mb/s ÷ 2.5 GHz = 8.88e-3. That is exactly Li 2023's 50 km result, which second_pass_verification.md #2 records at **9.5 dB**.
  - dos Santos Table III lists it under "10 dB" with footnote a: "directly reported or obtained from … fit at 10 dB".
  - Scaled linearly to 10 dB, the qubit value is 7.9e-3, so the ratios become **1.28x and 5.1x**, not 1.44x and 5.8x.
  - "Per pulse" also means something different in each experiment:
    - dos Santos: one pulse is one 4-core symbol (4 modes). I confirmed this from the HTML: R = K/N with N = 6.13e9.
    - Li: one pulse is one slot with 2 polarisation modes.
    - Islam, in the same table: one pulse is one 2.5 GHz time bin, a quarter of a symbol.
  - Per mode, the numbers are 1.55e-3 per core-pulse (dos Santos) against 4.45e-3 per mode (Li), a ratio of about 2.9x, not 5.8x.
  - "Four parallel qubit links" also gives the qubits about 4x the detector channels: each Li link has two 8-pixel and two single-pixel SNSPDs, against 4 single-pixel SNSPDs in total for dos Santos. The page's own thesis says detectors are the scarce resource.
  - dos Santos also has a separate 5.7 dB receiver loss on Bob's side, beyond the 10 dB channel. Li's 9.5 dB is fibre loss only.
- Fix:
  - Replace "about 8.9 × 10⁻³ at ~10 dB" with "8.9 × 10⁻³ measured at 9.5 dB (50 km)".
  - Recompute N15 and N16 at matched loss.
  - Drop "the fair common unit is secret bits per transmitted pulse".
  - Report per-mode and per-detector-channel ratios alongside.
  - Change the closer to "on equal cores, ignoring detector count, …".
  - Q8's "may be fits" caveat can now be closed, because the value is identified.

**4. MAJOR: Q9 (5.6x against Zahidy) rests on an unverified fact, so it should be labelled OPEN-UNVERIFIED, and it is not like-for-like.**
- At issue: Q9, N17, section 05.
- Evidence:
  - qkd_notes.md says 1.06e-4 bits/symbol "assum[es] 487 MHz is the symbol rate", and lists under "Could not verify": "whether 487 MHz is the symbol rate".
  - Under the constitution, a claim that hinges on an unestablished external fact is OPEN-UNVERIFIED, not OPEN-CAVEATED.
  - Zahidy's symbol spans 2 cores × 2 time bins; Li's spans 1 slot × 2 polarisations.
  - dos Santos's table gives Zahidy 1.4e-3 at 10 dB, which is not reconciled with 1.06e-4 at 22 dB.
- Fix:
  - Relabel Q9 OPEN-UNVERIFIED until the symbol rate is confirmed from Zahidy's Methods.
  - Normalise per mode, or drop the 5.6x figure.

**5. MAJOR: the energy-time avenue is labelled ESTABLISHED, but Zhong 2015's "secret bits" hold only against collective Gaussian attacks, and the card mixes in interpretation.**
- At issue:
  - Avenue "Continuous-wave pair sources are the alphabet's home" (ESTABLISHED).
  - Section 07: "6.9 secret bits per detected pair".
  - Q12 (VERIFIED).
- Evidence:
  - The IOP page for NJP 17 022002 says the proof covers collective Gaussian attacks. The authors say a single Franson interferometer cannot be shown secure against non-Gaussian attacks, and that a conjugate-Franson interferometer would be needed.
  - The card's first sentence ("A source with no clock wastes the empty slots anyway…") is the dossier's interpretation, not a peer-reviewed result.
- Fix:
  - Relabel the card OPEN-CAVEATED ("secure against collective Gaussian attacks only").
  - Write "6.9 bits per coincidence secure against collective Gaussian attacks".
  - Move the interpretive sentence out of the ESTABLISHED card.

**6. MAJOR: Q14 (noise robustness "partly from timing") is labelled OPEN-CAVEATED, but it is an unverified inference, and the page omits counter-evidence from the same paper.**
- At issue: Q14; the avenue "Noise robustness in free space, partly from timing"; the section 07 label box.
- What is wrong:
  - OPEN-CAVEATED means "verified within its scope". Q14 is the dossier's own reading, and the ledger itself says "not separated experimentally". Nothing has been verified.
  - Ecker 2019, the source cited, also reports **OAM** noise tolerance rising with dimension: 0.24, 0.48, 0.63, 0.72 for d = 2, 3, 5, 7 (qkd_notes.md §5). OAM involves no time binning, so it is a dimension effect without timing. Isotropic-noise theory (tolerable weight 1 − 1/(d+1)) is also intrinsic to dimension.
  - The Bulla abstract attributes the robustness to high-dimensional entanglement and the adaptive protocol, not to binning.
- Fix:
  - Relabel Q14 OPEN-UNVERIFIED (a hypothesis), and cite the OAM series as evidence that cuts against it.
  - Soften "set by detector timing jitter as much as by dimension".

**7. MAJOR: the REPORTED item (QUDITS funder report) breaks the premise wall.**
- At issue: R1, the landscape row "Entangling error largely independent of d", the section 09 body, F2's reasoning, and the toy model's "flat (Innsbruck ERC claim)".
- Evidence:
  - The constitution says REPORTED material "may never serve as a premise for any higher-status claim, never enters the abstract or main results, and lives only in a clearly-walled 'reported anomalies' register".
  - Here it sits in the main landscape table and in the hardware section. It is the stated reasoning for F2 ("Innsbruck's group reports a newer scheme…"), and it is the named basis for a toy-model curve.
- Fix:
  - Move R1 to a walled register.
  - Remove it from F2's reasoning and from the avenue table.
  - Rename the flat curve "flat (hypothetical)".

**8. MAJOR: cards labelled ESTABLISHED depend on claims the ledger labels OPEN-CAVEATED, and the "not re-read" items are mislabelled.**
- At issue:
  - Avenue "Theory: qudit thresholds and magic states improve with d" (ESTABLISHED) cites marks2017 (C2) and campbell2014 (C4), both OPEN-CAVEATED.
  - Avenue "Full-cost comparison" (ESTABLISHED) cites keppens2025 (C5, OPEN-CAVEATED).
  - Q5, C2 and C4 are labelled OPEN-CAVEATED only because they were "not re-read".
- What is wrong:
  - A card cannot carry a stronger label than its weakest load-bearing support.
  - "Not re-read" is not a restriction of scope. Whether the source says what is claimed is an unestablished fact, so the right label is OPEN-UNVERIFIED.
- Fix:
  - Re-read Mirhosseini, Marks and Campbell 2014 now, which is cheap, or relabel those claims OPEN-UNVERIFIED.
  - Downgrade the two avenues until their supports are VERIFIED.

**9. MAJOR: Q13 is marked VERIFIED, but its Bulla half was never re-read, and the specific claim does not appear in the Bulla abstract.**
- At issue: Q13 ("Bulla first pass only" yet VERIFIED); "needed at least four letters to stay positive".
- Evidence:
  - CLAUDE.md "Verification debt" lists "Bulla 2023 key numbers".
  - The arXiv:2204.07536 abstract says only that the encoding dimensionality is flexible. The "d≥4" requirement is not stated there.
  - The reference card's author list is also wrong. The real list is Bulla, Pivoluska, Hjorth, Kohout, Lang, Ecker, Neumann, **Bittermann, Kindler**, Huber, Bohmann, Ursin. "Herrera Valencia" and "Fickler" are not authors.
  - The venue is PRX **13, 021001** (2023).
- Fix:
  - Split Q13 into an Ecker part (VERIFIED) and a Bulla part (OPEN-UNVERIFIED) until the "d≥4" statement is located in the full text.
  - Correct the authors and the volume.

**10. MAJOR: the transmon curve in the toy model is fitted to different data from the transmon numbers the page cites, and the description of the model output is wrong.**
- At issue:
  - Section 10: "The measured transmon trend wins slightly up to five levels and loses badly beyond."
  - The figure caption: "fitted to measured transmon (Champion '25)".
  - M5: "transmon trend loses beyond d=5".
- Evidence:
  - The script fits `champ = {3: 1-0.9971, 5: 1-0.9931, 8: 1-0.9895}`. These are native displacement-gate RB values from **arXiv v1**.
  - second_pass_verification.md #14 warns: "do not mix the versions".
  - Section 09 cites full Clifford fidelities of 0.985, 0.874 and 0.57. Fitted, those give error ∝ d^3.43, and the toy model then gives 1.81x at d=3, 10.4x at d=4 and failure from d=5 onward (rerun by me). That is a loss at every d, worse than the two-ion fit.
  - With the native fit, output at p2 = 1e-3 is 0.63, 0.59, 0.68 and **0.86 at d=8**, so it still wins at d=8. A 32 to 41% saving is not "slightly". At p2 = 3e-3 it loses from d=5. With no threshold gain it ties at d=3 and loses from d=4. No single scenario matches "wins up to five, loses beyond".
  - The page also closes section 10 with "Nothing measured yet does", while its own model shows a measured trend that wins. That is internally inconsistent.
- Fix:
  - State which dataset is fitted. Preferably show both the native-gate and the Clifford fits.
  - Report the outputs per scenario exactly as the script prints them.
  - Correct M5.
  - Note that the fit has no d=2 point and is extrapolated down to the qubit baseline.

**11. MAJOR: the "break-even at log2 d" rule (T1's computing half, avenue 15, M5) is a single sensitivity case promoted to a general rule.**
- Evidence from the script output:
  - Main case (threshold scaled with the hashing bound), p2 = 1e-3: log2 d growth **wins** at every d (0.63 to 0.30). The break-even exponent β, for p(d) = p2·(d/2)^β, is 2.2, 1.9 and 1.4 at d = 3, 4, 8.
  - So the break-even line is far above log2 d, except in the run where the threshold ratio is forced to 1.
  - Even that run was tested at one p2 (1e-3) and only for d = 3, 4, 8, where the results are 0.87, 0.91 and 1.06.
  - The "no threshold gain" premise is attributed to Keppens. Keppens is a distance-3 flag code with ~1e-4 pseudo-thresholds, not a surface-code threshold scaling (see #12).
- Fix:
  - State the rule as "between about log2 d (if thresholds do not rise) and about (d/2)^1.4–2.2 (if they rise as the hashing bound)".
  - Rename avenue 15 accordingly.
  - Rewrite T1's computing clause.
  - Show the p2 = 3e-3 sensitivity too.

**12. MAJOR: the circuit-level and full-cost evidence is overgeneralised and cherry-picked (Keppens, Godwood, magic states).**
- At issue:
  - Section 08: "The one circuit-level study found…"
  - The 2005 dismissal of the magic-state results.
  - "for one standard way of building algorithms qubits are asymptotically cheaper".
  - "The only full fault-tolerant cost comparison".
- Evidence:
  - (a) Keppens v2 reports qudit/qubit logical-error ratios under circuit noise that **favour qudits**:
    - BM 0.873 and MWPM 0.743 at d=3;
    - BM 0.650 and MWPM 0.568 at d=5 (second_pass_verification.md #20).
    The page reports only "comparable thresholds".
  - (b) The research notes list a second circuit-level study, Sdim (Kabir et al., arXiv:2511.12777, 2025), in which logical error falls as q rises at equal p. That contradicts "the one".
  - (c) Godwood (arXiv:2604.26792) covers only **diagonal quadratic evolutions e^{-itφ²}** of a discretised scalar field. Its metric is non-Clifford gate count, not full fault-tolerant cost. Its qudit constructions use embedded two-level SU(2) rotations, "because tight synthesis bounds for general single-qudit rotations aren't known", which may handicap qudits.
  - (d) The claim that the magic-state comparisons were "made against qubit protocols of 2005" is contradicted by:
    - Campbell 2014 itself, which compares with modern qubit block codes (qudit_ftqc_notes §1b);
    - Prakash & Saha, *Low Overhead Qutrit Magic State Distillation*, Quantum (2025), DOI 10.22331/q-2025-06-12-1768. Its [[20,7,2]]_3 code "outperforms all known qubit triorthogonal codes of size less than a few hundred qubits";
    - Saha & Prakash, arXiv:2510.10852 (2025): sublogarithmic distillation in all prime dimensions, with qudit count falling sharply as p grows.
  - For balance, the page should also cite magic-state cultivation run on hardware (Rosenfeld, Gidney et al., arXiv:2512.13908, fidelity 0.9999), which strengthens the qubit baseline.
- Fix:
  - Report Keppens's logical-error ratios.
  - Cite Sdim.
  - Scope the Godwood statements to "diagonal quadratic operators, non-Clifford count, two-level-rotation synthesis".
  - Replace the 2005 sentence with the 2025 qutrit-distillation results against qubit cultivation.
  - Downgrade the "Full-cost comparison" avenue to OPEN-CAVEATED.

**13. MAJOR: OPEN-UNVERIFIED and OPEN-CAVEATED claims are stated as flat fact in the closers and headings, against the constitution's "manuscript language must match ledger status".**
- At issue:
  - "Per mode, a large alphabet cannot win." (02)
  - "On equal modes the alphabet always loses. On equal detectors it wins only while…" (06)
  - "Where pairs or quiet time are scarce and modes are free, the alphabet pays. That is its home." (07)
  - "Qudits pay only if… Nothing measured yet does." (10)
  - The final line: "It is a way of trading modes for detections, and it pays exactly where detections are the dearer of the two."
  - Section 05: "Qubit-class protocols run four times further", which rests on the Zhou preprint (Q10, OPEN-UNVERIFIED).
  - Section 09: DeBry (C12, OPEN-UNVERIFIED) is stated without a label.
- Fix:
  - Hedge each of these to "we conjecture", "in this model" or "a preprint reports".
  - The final line restates T1 as fact, and must carry the T1 conjecture language.

**14. MAJOR: forecasts F1 and F2 have loopholes that let them resolve true without bearing on the thesis.**
- F1 ("a prepare-and-measure link with four or more letters exceeds the best earlier qubit key rate at a loss within 1 dB"):
  - A multicore or WDM alphabet using k cores or wavelengths and k times the detectors can beat a single-core qubit record in b/s simply by spending more modes. That resolves F1 true while saying nothing about whether alphabets pay.
  - "Best earlier qubit key rate at a loss within 1 dB" is ambiguous. Must the qubit point have been measured at that loss? Finite or asymptotic key? Real-time or offline distillation?
- F2 ("two-qudit entangling gate with d≥4 at ≥99.5%"):
  - The fidelity type is unspecified (average or process, SPAM-corrected or not).
  - A CZ acting only on a qubit subspace of two ququarts would qualify.
  - Its 35% reasoning rests on R1 (see #7).
- Fix:
  - F1: require a rate per spatial mode × wavelength channel, with finite-key composable security, against a frozen comparator list (Li 2023 and Grünenfelder 2023).
  - F2: require a gate that acts non-trivially on all d levels (for example a generalised CZ or a d-level light-shift gate), with average gate fidelity from RB or interleaved RB, SPAM-free.
  - Re-justify F2's probability without R1. Reaching it needs a 6x error reduction from the 97.0% of 2023.

---

## MINOR

**15. MINOR: wrong author lists on reference cards.**
- Li ’23: the card's "Li, Zhang, Chen, Hu et al." is wrong. The arXiv list is Wei Li, Likang Zhang, Hao Tan, Yichen Lu, Sheng-Kai Liao, Jia Huang, Hao Li, Zhen Wang, Hao-Kun Mao, Bingze Yan, Qiong Li, Yang Liu, Qiang Zhang, Cheng-Zhi Peng, Lixin You, Feihu Xu, Jian-Wei Pan. The page also lacks volume and pages.
- Zhong ’15: the card's "Zhong, Zhou, Lee, Wong, Shapiro et al." is wrong. The order is Zhong, Zhou, Horansky, Lee, Verma, Lita, … Shapiro, Wong.
- Zhong ’15 is described as "a group at MIT", but the authors span MIT, NIST and JPL.
- Liu ’23: "Liu, Zhang, Li et al." looks wrong to me (from memory: Liu, W.-J. Zhang, Jiang, J.-P. Chen…). Check it against the PRL.
- Fix: correct all four.

**16. MINOR: incomplete identifiers on reference cards.**
- Keppens ’25 and Godwood ’26 give a DOI but no venue, so they fail CITE requirement (1).
- The dos Santos card says "PRX Quantum (2026)", but second_pass_verification.md #1a says this is unverified from arXiv.
- Mirhosseini is missing its article number (NJP 17, 033033).
- Fix: complete or verify each.

**17. MINOR: a citation key does not match its card.** The avenue cites `wang2024`, but the card is "Wang ’25" (PR Applied 2025). Fix: align the key.

**18. MINOR: wrong Anwar baseline.** Section 08 and the avenue say thresholds "rise from 11% for qubits", but 11% is the qubit hashing bound. The simulated qubit threshold is 8.4% (refined HDRG), as the card itself says. Fix: use 8.4%.

**19. MINOR: "Grows roughly with its logarithm" is wrong.** The two-basis threshold saturates toward 50% (qkd_notes §2); it is not logarithmic. Fix: say it is bounded and approaches 50%.

**20. MINOR: "Errors usually rise with d too" generalises from one free-space test in an ESTABLISHED card.** Fibre alphabet experiments report qubit-like error rates:
- Islam: 4.5% and 4.8%;
- dos Santos: e_Z 1.98%;
- Zhou: 2.5%.
Fix: say "in one free-space OAM test".

**21. MINOR: N25 ("five-fold rise", Ringbauer) is not statistically meaningful.** The d=3 error is 2(2)×10⁻³, which carries 100% uncertainty. Fix: quote the uncertainty, or compare per pulse (2.0 to 3.2×10⁻⁴).

**22. MINOR: Hrmo is misread on scaling and calibration.**
- The page says "roughly as d cubed", but the paper itself describes the degradation as quadratic.
- The abstract says calibration overhead does **not** grow with d, yet section 11 lists "calibration time against d" as unknown.
- Fix: state both.

**23. MINOR: uncited benchmark in section 09.** "Routine qubit gates above 99.5%" has no citation. Fix: cite one, or drop it.

**24. MINOR: the GKP "bit-µs" metric is an unlabelled choice.** Lifetime × log2 d is the dossier's own metric, not Brock's, so "Per bit, the qubit still lasted longest" depends on that choice. The page also omits that the qubit gain (1.81) is below the 2.3 previously reported on the same device. Fix: flag the metric as the dossier's own and add that note.

**25. MINOR: the twin-field distance comparison is not like-for-like.** It sets a 250 km prepare-and-measure preprint against a 1002 km relay protocol. The fair point-to-point comparators are BB84 at 421 km (Boaron 2018) and Li's own 328 km, which give about 1.3 to 1.7x, not 4x. Fix: change the comparator.

**26. MINOR: the abstract overstates what was done.** It says the dossier "runs the comparison nobody has published". It modelled that comparison; it did not run it. Fix: say "models".

**27. MINOR: the console overclaims.**
- The N19 label says "about eight-fold", but its range is 8.60 to 8.62 and the prose and M4 say 8.6.
- "All checks pass — the survey is internally consistent" overclaims. N19 to N23 divide hard-coded model outputs, so the console would not catch a change in the model or a mislabel like #1, #2 or #10.
- Fix: rename the label, and reword the verdict to "arithmetic consistent".

**28. MINOR: some citation cards state the dossier's inferences, not what the source showed.** Examples:
- Li: "removing the detector bottleneck that large alphabets exploit".
- Islam: "The best evidence that a large alphabet can win when detectors are the bottleneck".
- Zhong: "The strongest measured case…".
- Li is also described as using "eight-pixel detectors", but only the two Z-basis detectors were 8-pixel; the X-basis detectors were single-pixel.
Fix: move the inferences into the body text.

**29. MINOR: the energy-time 8.6x model is close to tautological.**
- At a fixed pair rate and with ideal raw bits, throughput is pair rate × log2 N. That is just the bits-per-detection argument again.
- The two-slot "qubit" comparator with 80 ps bins is a straw man. The natural comparator is a polarisation-entangled CW source (BBM92) at the same pair rate.
- The model counts raw bits only, so it includes neither the Franson second basis nor error growth with N.
- Fix: say this, and use the BBM92 comparator, as Zhong did.

**30. MINOR: F3's signpost is ambiguous and the forecasts lack reasoning.**
- "Logical error per round falls as code distance grows" has no meaning for GKP codes (which have no integer distance) or for codes without rounds.
- It sets no minimum number of distances and no significance test.
- F3 has no stated reasoning, and F1's is one line. The constitution requires stated reasoning.
- Fix: tighten the signpost and add reasoning.

**31. MINOR: missing recent work on the "home" regime.** Chang et al., arXiv:2603.18212 (2026), report a local dimension of 1021 in time and frequency, 668-dimensional entanglement certified, and 15.6 kb/s composable finite-size key. That is directly relevant to section 07. Fix: add it, with an OPEN-UNVERIFIED label since it is a preprint.

**32. MINOR: missing networks regime.** The page does not discuss quantum networks (entanglement swapping or repeaters), where ebits per pair could matter. Recent proposals:
- Baghdasaryan, Joarder and Steinlechner, high-dimensional swapping with linear optics, Opt. Express (2026), DOI 10.1364/OE.592481, arXiv:2509.02817 (theory only);
- Tanji, Shimizu and Takeoka, high-rate qutrit swapping, DOI 10.1103/gx4k-y5gf.
Fix: add a sentence on this regime to section 11, "what it does not explain".

**33. MINOR: the time-bin qubit baseline is omitted.** Grünenfelder 2023 (64 Mb/s, time-bin qubit, 14-pixel SNSPD) is in the notes but not on the page. It is the natural equal-mode comparator for time-bin alphabets (see #1). Fix: add it.

---

## Overall verdict

The arithmetic is mostly reproducible, and the dossier is candid about its own models. But its headline QKD result rests on a mode count that drops polarisation. Corrected by the page's own definition of a mode, and by its own script, a four-letter time-bin alphabet ties or beats qubits on equal modes (1.15x against time-bin qubits), and a core alphabet beats parallel qubits on equal detectors even without saturation. That breaks the QKD half of T1 as written, and the closing slogan states that half as fact.

The one-axis comparison has three faults:
- it uses Li's 9.5 dB point as if measured at 10 dB;
- it counts "per pulse" across encodings with 1 to 4 modes per pulse;
- it gives the qubits about 4x the detectors, the very resource the thesis says is scarce.

On computing:
- the "log2 d break-even rule" is a single sensitivity run promoted to a rule;
- the measured transmon curve is fitted to numbers the page does not cite;
- the circuit-level, full-cost and magic-state literature is summarised selectively, omitting Keppens's qudit-favourable logical-error ratios, the Sdim study, and the 2025 qutrit-distillation results.

Several labels are false under the constitution:
- Q13 marked VERIFIED;
- ESTABLISHED cards that depend on OPEN-CAVEATED claims, and one built on a Gaussian-attack-only security proof;
- OPEN-CAVEATED used for items that were simply not re-read, and for an untested inference (Q14);
- a REPORTED item used as a premise.

The chapter should not be adopted until findings #1 to #3 and #10 to #12 are fixed and T1 is restated in light of them.
