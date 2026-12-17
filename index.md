An Open Dossier · **HD-001**

# Where Large Alphabets Pay

*Irfan Ali-Khan — Independent Researcher*

**Chapter 1: the accounting. Working draft, produced by an AI system and not yet reviewed by the author; revised once after a hostile review.** A photon or an atom can carry more than one bit if it is given more than two states to choose from. For twenty years this idea has promised faster quantum key distribution and cheaper fault-tolerant quantum computers. This chapter tallies the costs. For key distribution it counts modes properly, with polarisation included, compares the best published experiments per mode, and models the comparison nobody has published: a large alphabet against qubits on the same modes and the same detectors. For computing it sets the theoretical gains of qudits against how fast measured errors grow with the number of levels. The chapter's thesis is a conjecture (ledger `T1`). Up to about four letters, an alphabet costs no modes; beyond that it costs modes, and so pays only where something else is scarcer: detections, photon pairs from a source with no clock, or quiet time. Today's four-letter links fall short of what the accounting allows, by about three times per mode. Qudit computers pay only if error per operation grows with the number of levels by less than a factor of roughly two to nine, depending on assumptions; no measured complete operation meets that bound. The page's script checks the arithmetic of 57 numeric claims; it checks the sums, not the inputs or the models. Three dated forecasts are proposed and await the author's sign-off. **Chapter 2 (new, working draft)** runs what appears to be the first circuit-level simulation of qudit surface codes at several sizes, with decoders built for qudits. Five-level codes tolerated about 30% more noise than qubit codes; qutrits probably somewhat more. In the simulation, five-level gates pay only if their error stays within about 1.46 times the qubit's (95% range 1.39 to 1.52); today's best measured five-level gate is about nine times further off.

## Avenues

| Avenue | Thesis | Status | Forecast | Sources |
|---|---|---|---|---|
| A ceiling per mode, the same for every encoding | A lossy fibre can carry at most minus log2 of one minus its transmission in secret bits per mode without a repeater: 0.152 at 10 dB. Peer-reviewed bound; values recomputed by the console. | ESTABLISHED | — | pirandola2017 |
| Per mode, alphabets up to four letters cost nothing | With one photon per letter and no errors, a d-letter alphabet carries log2 d / d bits per mode against a qubit's 0.5: 0.528 at d = 3, 0.5 at d = 4, 0.25 at d = 16. This dossier's derivation; arithmetic recomputed. | OPEN-CAVEATED | — | — |
| Noise tolerance grows with diminishing returns | The tolerable error rate rises from 11.00% for qubits to 18.93% at d = 4 and 28.97% at d = 16 in the two-basis protocol, and cannot exceed 50%. In one free-space test errors also doubled from two to four letters. | ESTABLISHED | — | sheridan2010, sit2017 |
| Detectors that count faster | A four-letter time-bin link set the rate record in 2017 (26.2 Mb/s at 4 dB). In 2023 polarisation qubits with eight-pixel key-basis detectors reached 115.8 Mb/s, 4.4 times as much. | ESTABLISHED | — | islam2017, li2023 |
| Measured per mode, the best four-letter link trails qubits about three-fold | Four letters across four deployed cores: 1.55 × 10⁻³ secret bits per mode at 10 dB. Polarisation qubits at 9.5 dB: 4.44 × 10⁻³ per mode. Losses, clocks (1,250-fold) and detector budgets differ. | OPEN-CAVEATED | — | dossantos2026, li2023 |
| Model: on equal modes and detectors, four letters win slightly | This dossier's model: four time-bin letters make 1.13–1.16 times the key of time-bin qubits on equal modes; sixteen letters 0.60–0.63 times. A four-core alphabet beats two dual-polarisation qubit links on the same four detectors by 1.13–1.16 times, more with dead time. No experiment has run this test. | OPEN-CAVEATED | — | zahidy2024, dalio2021 |
| Continuous-wave energy-time key: many bits per pair | Measured: 6.9 secret bits per detected pair and 2.7 Mb/s over 20 km with 1,024-slot frames, secure against collective Gaussian attacks. Consistent with the dossier's reading that unclocked pairs, not modes, are scarce there. | OPEN-CAVEATED | — | zhong2015 |
| Noise robustness: dimension helps; how much is slot width is open | High-dimensional entanglement was certified through up to 93% noise at 80 time-energy letters; in orbital angular momentum, tolerated noise rose from 24% to 72% between two and seven letters, with no time slots involved. How much of the time-bin gain comes from narrower slots is untested. | OPEN-UNVERIFIED | — | ecker2019 |
| Theory: qudit thresholds and magic states improve with d | Simulated surface-code thresholds rise from 8.4% for qubits toward 18–30% at large d, and a five-level magic-state protocol tolerates 36.3% input noise, under models with perfect checks and error per qudit held fixed. | ESTABLISHED | — | anwar2014, campbell2012 |
| Measured errors grow with the number of levels | Two-qudit gate fidelity in trapped ions: 99.6%, 98.7%, 97.0%, 93.7% for d = 2 to 5. Transmon qudit Cliffords: 0.985 at d = 3, 0.57 at d = 8; relaxation time falls from 64 to 13 µs up the ladder. | ESTABLISHED | — | hrmo2023, ringbauer2022, champion2025, wang2025 |
| GKP qudits: break-even gain flat in d, lifetime falls | Qubit, qutrit and ququart GKP codes each beat break-even by about 1.8 times, but protected lifetimes fell from 1,537 to 886 to 620 µs. | ESTABLISHED | — | brock2025 |
| A logical qutrit, fault-tolerantly encoded | A preprint reports 81 logical qutrit operations at 99.23% average fidelity and a fault-tolerant magic state at 96%. Not yet peer reviewed; no break-even comparison shown. | OPEN-UNVERIFIED | — | tirler2026 |
| Model: break-even error growth of about two to nine times | In this dossier's toy model, qudits stop saving devices once error per operation grows, relative to qubits, by more than about 1.5–3.3 times (no threshold gain) or 2.4–8.7 times (thresholds rising as the theoretical bound) across d = 3 to 16. Measured two-ion gate errors exceed every line. | OPEN-CAVEATED | — | hrmo2023, champion2025 |
| Thesis: alphabets are free per mode up to four letters, and pay beyond only where modes are not scarce | This dossier's conjecture, including that qudits pay only if per-operation error grows more slowly than the break-even rate. Untested as stated; a first draft stated it differently and was corrected after review. | OPEN-UNVERIFIED | — | alikhan2007, zhong2015, hrmo2023 |
| Simulation: five-level codes tolerate about 30% more circuit noise | This dossier's circuit-level simulation, distances 3 to 9: the distance-9 code stops beating distance 3 at 0.74% for qubits, 0.85% for qutrits and 0.97% for five-level qudits. At 0.8% error, five-level failure falls from 3.96% to 2.17% as the code grows while qubit failure rises. Distance 11 confirms the five-level codes keep improving with size up to at least 0.9 to 1.0% error, where qubit codes stop near 0.76%. | OPEN-CAVEATED | — | stack2026 |
| Qudit codes need decoders that see groups | Pairing decoders cannot see qudit defects that cancel only in groups. A decoder that selects pairs, triples and (for five levels) quadruples joined at junctions came close to an exact decoder; with a weaker decoder the five-level threshold disappeared. | OPEN-CAVEATED | — | anwar2014, watson2015 |
| Target: five-level gates within about 1.46 times the qubit's error | At distance 9, five-level codes store bits more reliably than qubit codes if their operations are at most 1.46 times as error-prone (95% range 1.39 to 1.52), from 6,000 extra five-level and 60,000 extra qubit runs. The best measured five-level two-qudit gate is about 13 times the qubit's error in the simulation's terms. | OPEN-CAVEATED | — | hrmo2023 |
| F1 (proposed) — a large-alphabet link overtakes the qubit records per mode | By 2028-12-31, a peer-reviewed prepare-and-measure link with four or more letters and a composable finite-key proof beats Li 2023 or Grünenfelder 2023 in key per second per spatial mode and wavelength channel, within 1 dB of loss. Drafted by AI; not yet adopted by the author. | FORECAST | ~15% by 2028-12-31 | li2023, islam2017 |
| F2 (proposed) — a four-level two-qudit gate at 99.5% | By 2028-12-31, a peer-reviewed entangling gate between two qudits with d ≥ 4, acting on all d levels, at average gate fidelity ≥ 99.5% by randomised benchmarking. Drafted by AI; not yet adopted by the author. | FORECAST | ~20% by 2028-12-31 | hrmo2023 |
| F3 (proposed) — a logical qudit suppresses errors with code size | By 2029-12-31, a peer-reviewed logical qudit (d ≥ 3) in a stabiliser code family at two or more distances, with lower logical error per round at the larger distance beyond its stated uncertainty. Drafted by AI; not yet adopted by the author. | FORECAST | ~20% by 2029-12-31 | tirler2026, brock2025 |

## Consistency checks

Results from `verification/verify_numbers.py` — the same checks the in-page console runs; CI reruns them on every commit.

- [PASS] Consistency: at least one avenue in the landscape
- [PASS] Consistency: every FORECAST has a dated signpost
- [PASS] Consistency: all forecast probabilities lie in [0,100]
- [PASS] Ceiling: at 10 dB a fibre carries at most 0.152 secret bits per mode
- [PASS] Ceiling: at 20 dB, 0.0145 secret bits per mode
- [PASS] Ceiling: about 1.44 times the transmission at high loss
- [PASS] Per mode: three letters carry 0.528 bits, slightly more than a qubit's 0.5
- [PASS] Per mode: four letters carry exactly a qubit's 0.5 bits
- [PASS] Per mode: sixteen letters carry 0.25 bits, half as much as a qubit
- [PASS] Per mode: 1,024 letters carry about a fiftieth of a qubit's share
- [PASS] Per detection: four letters carry two bits
- [PASS] Thresholds: qubit key fraction reaches zero at 11.00% error
- [PASS] Thresholds: four-letter key fraction reaches zero at 18.93% error
- [PASS] Thresholds: sixteen-letter key fraction reaches zero at 28.97% error
- [PASS] Key fraction at 5% error: 0.427 bits for a qubit
- [PASS] Key fraction at 5% error: 1.269 bits for four letters
- [PASS] Thresholds: four letters tolerate 1.72 times the qubit error rate
- [PASS] Scarcity: the 2023 qubit link ran at about 1.7% of the per-mode ceiling at 2.2 dB
- [PASS] Record: 115.8 Mb/s is 4.4 times the 2017 four-letter record of 26.2 Mb/s
- [PASS] Per mode: the four-core alphabet made 1.55e-3 secret bits per core per symbol
- [PASS] Per slot: the qubit link made 8.88e-3 bits at 50 km (22.2 Mb/s at 2.5 GHz)
- [PASS] Per mode: the qubit link made 4.44e-3 bits with both polarisations counted
- [PASS] Per mode: the qubit link made about 2.9 times the key of the four-core alphabet
- [PASS] Per mode: scaled from 9.5 to 10 dB, the ratio is about 2.6
- [PASS] Clock: 2.5 GHz is 1,250 times the 2 MHz multicore symbol clock
- [PASS] Model: equal modes, four letters make 1.13 times the key of time-bin qubits at 2 dB
- [PASS] Model: equal modes, four letters make 1.16 times at 40 dB
- [PASS] Model: equal modes, sixteen letters make 0.60 times at 2 dB
- [PASS] Model: equal modes, sixteen letters make 0.63 times at 20 dB
- [PASS] Model: equal modes, sixty-four letters make about a quarter
- [PASS] Model: four cores, same four detectors, ideal detectors: alphabet 1.13 times two qubit links at 2 dB
- [PASS] Model: same comparison, 1.16 times at 20 dB
- [PASS] Model: 20 ns dead time, alphabet 1.84 times at 2 dB
- [PASS] Model: 20 ns dead time, 1.24 times at 20 dB
- [PASS] GKP: qutrit protected lifetime per bit is 1,404 bit-µs
- [PASS] GKP: ququart protected lifetime per bit is 1,240 bit-µs
- [PASS] GKP: protected lifetime falls 2.5-fold from qubit to ququart
- [PASS] Sim: five-level failure at 0.8%, distance 3: 793 of 20,000 runs = 3.96%
- [PASS] Sim: five-level failure at 0.8%, distance 9: 65 of 3,000 runs = 2.17%
- [PASS] Sim: qubit failure at 0.8% rises from 3.69% (738/20,000) at distance 3
- [PASS] Sim: to 4.87% (73/1,500) at distance 9
- [PASS] Sim: qubit distance 9 at 0.5%: 172 of 31,500 runs = 0.55%
- [PASS] Sim: qutrit distance 9 at 0.5%: 3 of 1,500 runs = 0.20%
- [PASS] Sim: five-level crossing 0.97% is about 30% above the qubit's 0.74%
- [PASS] Sim: qutrit crossing 0.85% is about 15% above the qubit's 0.74%
- [PASS] Sim: qutrit decoder fails about 5% more than exact at distance 7 (93 vs 88)
- [PASS] Bits: a qutrit stores 1.58 bits
- [PASS] Bits: a five-level qudit stores 2.32 bits
- [PASS] Target: five-level at 0.7%, distance 9: 26 of 3,000 runs = 0.87% per run
- [PASS] Target: that is 0.37% per stored bit
- [PASS] Target: equal per-bit failure would predict about 38 five-level failures
- [PASS] Target: qutrit at 0.6%, distance 9: 1.13% per run is 0.71% per bit
- [PASS] Hardware: qutrit two-qudit gate error in model terms is about 2.9 times the qubit's (average infidelity x (D+1)/D)
- [PASS] Hardware: five-level two-qudit gate error in model terms is about 13 times the qubit's
- [PASS] Hardware: about nine times beyond the 1.46x tolerance
- [PASS] Sim: five-level distance 11 at 0.8%: 13 of 1,000 runs = 1.30%
- [PASS] Sim: five-level distance 9 at 0.9%: 73 of 2,000 = 3.65%; distance 11: 64 of 2,000 = 3.20%
- [PASS] Sim: five-level distance 9 at 1.0%: 67 of 1,000 = 6.70%; distance 11: 59 of 1,000 = 5.90%
- [PASS] Sim: a five-level crossing at 1.0% would be about 30% above the qubit's 0.76%
- [PASS] Sim: at 0.85% it would be about 12% above

**TOTAL: 60 checks · 60 pass · 0 fail** — All checks pass — the arithmetic is internally consistent (inputs and models are not checked).

**CHAPTER 1 · THE ACCOUNTING**

## 01 MORE THAN ONE BIT PER PHOTON

In 2007 a group at the University of Rochester sent pairs of photons through a laboratory and recorded when each one arrived. Each arrival time could fall in any of roughly 1,300 slots, so a single photon could pick one letter out of an alphabet of 1,300, not one of two. The experiment reported more than ten raw bits per photon pair at a high error rate, and about four bits per pair at a 5% error rate with wider slots [Ali-Khan ’07]. A qubit, by contrast, holds one bit.

The appeal is obvious. Photons are expensive to make and to detect, so carrying more information on each one should mean faster quantum key distribution (Quantum key distribution, or QKD, lets two parties grow a shared secret key by exchanging single photons. Any eavesdropper must measure the photons, and measuring them disturbs them, so the parties can detect the intrusion from the errors it leaves and discard compromised bits. The output is measured in secret bits per second or per pulse.). The same logic applies to quantum computers. An atom or a superconducting circuit has many energy levels, and a machine that used several of them in each device, a qudit (A qudit is the many-level generalisation of a qubit: a quantum system with d distinguishable states instead of two. A qutrit has three states, a ququart four. A qudit with d states can hold log2 d bits of information, so a ququart holds two bits in one physical device.), would need fewer devices for the same work.

The author of this dossier was the first author of that 2007 paper, and he raises the objection himself. If each letter is a choice among d time slots, then each message lasts d slots. What the alphabet gains in bits per photon it can lose in photons per second. The question is whether anything is left over once that cost, and every other cost, is counted.

This chapter's answer is a conjecture, stated here so that it can fail. **Counted per mode, an alphabet of up to about four letters costs nothing, and beyond that it costs modes.** A large alphabet should then pay only where the scarce resource is something else: detector counts, photon pairs from a source that has no clock, or time free of background light. For computing, qudits should pay only if the error of each operation grows with the number of levels more slowly than a break-even rate that this chapter estimates. The ordinary alternative it has to beat is that a large alphabet is simply another way of spending modes, and never pays at all.

> **OPEN-UNVERIFIED** — **Honest label:** the thesis above is this dossier's own conjecture, ledger claim `T1`. It rests on published experiments and on two models built for this chapter, and no independent study has tested it as stated. A first draft stated it differently, and a hostile review showed that draft's mode count was wrong; the audit trail records the change. What it does not explain is listed in section 11. **The first person to confirm or refute it gets named credit in the next version.**

*The promise is bits per photon. The question is what it costs in modes.*

## 02 COUNTING MODES PROPERLY

Start with the hardest limit. Every optical link offers a fixed number of modes (A mode is one independent slot that light can occupy: one time window, one frequency band, one spatial path or fibre core, one polarisation. The number of modes a link offers per second is its time slots per second times its spatial paths times its polarisations times its frequency channels. Capacity limits are stated per mode.) per second. In 2017 Pirandola, Laurenza, Ottaviani and Banchi proved how much secret key a lossy channel can carry per mode without a quantum repeater. The bound depends only on the fraction of light that survives the fibre, and at high loss it comes to about 1.44 times that fraction [Pirandola ’17]. At 10 dB of loss, where one photon in ten arrives, the ceiling is 0.152 secret bits per mode; at 20 dB it is 0.0145. The ceiling is the same for every encoding, so on its own it favours none.

What differs is how many modes each letter spends. A qubit always spends two: two polarisations in one time slot, or two time slots in one polarisation. An alphabet of d time slots or d fibre cores spends d. With one photon per letter, the ideal key per mode is therefore log2 d divided by d, against one half for a qubit. At d = 3 that is 0.528, slightly more than a qubit; at d = 4 it is exactly the same; at d = 16 it is half as much as a qubit; at d = 1,024 it is a fiftieth. By this dossier's arithmetic, the author's objection is correct beyond four letters, and does not apply up to four.

*(figure: Per mode against per detection, relative to a qubit — Ideal, error-free key for an alphabet of d modes with one photon per letter, relative to a qubit that spends two modes per bit (two polarisations, or two time bins). Per detected photon the alphabet carries log2 d bits (teal). Per mode it carries 2 log2 d / d of a qubit (coral): slightly more at d = 3, the same at d = 4, then less. [OPEN-CAVEATED: holds for one photon per letter and no errors; the arithmetic is recomputed by the console.] Real links add errors and analyser losses that lower both curves.)*

**Go deeper: the repeaterless bound and the per-mode arithmetic**

For a pure-loss channel with transmission *η*, the secret-key capacity per mode is minus log2 of one minus *η*, which tends to 1.44*η* when *η* is small. An encoding that spends *n* modes on each letter, with at most one photon per letter, carries at most log2 *n* bits per letter, so log2 *n*/*n* bits per mode. A qubit has *n* = 2. The ratio to a qubit is 2 log2 *d*/*d*, which peaks between three and four letters. Per detected photon, the alphabet carries log2 *d* bits.

```math
C(\eta) = -\log_2(1-\eta)
```

```math
\frac{\text{key per mode, alphabet } d}{\text{key per mode, qubit}} = \frac{2\log_2 d}{d}
```

> **OPEN-CAVEATED** — **Honest label:** the per-mode ratio, ledger claim `Q2`, is this dossier's derivation under one restriction: at most one photon per letter and no errors. It is not a theorem about every protocol; multi-photon and continuous-variable encodings are outside it. Extending it is derivation work.

*In this accounting, small alphabets are free per mode and large ones are not.*

## 03 WHAT IS ACTUALLY SCARCE

Real systems do not live at the ceiling. The fastest qubit link on record, a 2023 polarisation system clocked at 2.5 billion slots a second, delivered 115.8 million secret bits per second over 10 km of fibre [Li ’23]. Per mode, with both polarisations counted, that is about 1.7% of the ceiling at its loss. What limits the rate at short and medium distances is the hardware, and above all the detectors.

A superconducting nanowire detector (A superconducting nanowire single-photon detector, or SNSPD, is a thin superconducting wire cooled to a few kelvin. A single photon breaks the superconductivity in a tiny spot and produces a voltage pulse. These detectors are fast and efficient, but after each click the wire needs tens of nanoseconds to recover, and during that dead time it is blind.) is blind for a short time after every click. If the detector, not the fibre, sets how many photons can be counted each second, the useful figure is bits per detection, and there the alphabet carries log2 d bits where a qubit carries one.

That case was strong in 2017, when a time-bin system using four-letter frames reached 26.2 million secret bits per second over 4 dB of loss, a record at the time, with four single-pixel detectors [Islam ’17]. By 2023 the qubit record above was 4.4 times higher. It used detectors split into eight independent pixels for its key basis, which counted hundreds of millions of photons a second [Li ’23]. A 2023 time-bin system, using a simplified three-state protocol, reached 64 million secret bits per second over 10 km with a fourteen-pixel detector in its key basis [Grünenfelder ’23]. Each detector that counts faster narrows the window in which bits per detection matter.

*The alphabet's advantage per detection is real. Faster detectors are making detections less scarce.*

## 04 NOISE: THE SECOND ARGUMENT

The other argument for large alphabets is robustness. In the standard two-basis protocol, a qubit link stops producing secret key once 11.00% of its bits are wrong. In 2010 Sheridan and Scarani computed the limit for d-letter alphabets: 15.95% at d = 3, 18.93% at d = 4, 28.97% at d = 16 [Sheridan ’10]. This dossier recomputed those thresholds from the key-rate formula, and the console checks three of them. Four letters tolerate 1.72 times the qubit's error rate. The tolerable error keeps rising with the alphabet but ever more slowly, and cannot exceed 50%.

Two caveats keep this from being decisive. First, errors can grow with the alphabet too. A 2017 free-space test across 0.3 km of Ottawa, using structured light, measured 5% errors with two letters and 11% with four; the four-letter link still came out ahead, at 0.65 secret bits per sifted photon against 0.43 [Sit ’17]. Fibre links with four letters have reported error rates of a few percent, close to those of qubit links [Islam ’17] [dos Santos ’26]. Second, checking the second basis gets harder as the alphabet grows: time-bin receivers need stabilised interferometers, multicore receivers need a balanced d-port splitter and phase locking across all d cores, and orbital-angular-momentum receivers need mode sorters that lose light [Mirhosseini ’15].

**Go deeper: the key fraction and its zero**

In the two-basis protocol with one-way post-processing, the secret fraction per sifted symbol is log2 *d* minus twice the *d*-ary entropy of the error rate *Q*, where the *d*-ary entropy is the binary entropy of *Q* plus *Q* log2(*d*−1). The threshold is the error rate at which the fraction reaches zero. At *Q* = 5% the fraction is 0.427 bits for a qubit and 1.269 bits for a four-letter alphabet.

```math
r = \log_2 d - 2\,h_d(Q)
```

```math
h_d(Q) = h(Q) + Q\log_2(d-1)
```

*Bigger alphabets tolerate more noise, with diminishing returns, and their receivers are harder to build.*

## 05 THE RECORD, PER MODE

Published experiments report results in incompatible units: bits per second, per photon, per symbol or per pulse, where a pulse means one mode in one experiment and four in another. Counting per mode puts them on one axis. A 2026 paper by dos Santos and colleagues sent four-letter symbols across all four cores of a deployed multicore fibre in Concepción, Chile. They reached 6.19 × 10⁻³ secret bits per four-core symbol at 10 dB of channel loss, with a composable finite-key proof and a 2 MHz symbol clock, which they report as the highest per-pulse rate for a deployed large-alphabet link at that loss [dos Santos ’26]. That is 1.55 × 10⁻³ per core per symbol, which here is per mode.

The 2023 polarisation qubit link delivered 22.2 million secret bits per second over 50 km at 9.5 dB, or 8.88 × 10⁻³ bits per slot: 4.44 × 10⁻³ per mode, with both polarisations counted [Li ’23]. Per mode, the qubit link made about 2.9 times as much key as the four-core alphabet at roughly the same loss. The multicore receiver also lost a further 5.7 dB inside its analyser, on top of the channel, and ran at a clock 1,250 times slower. The qubit link used more detector channels: two eight-pixel and two single-pixel detectors, against four single-pixel detectors.

> **OPEN-CAVEATED** — **Honest label:** the 2.9 times figure is this dossier's arithmetic, ledger claim `Q8`. It holds under three restrictions: the losses differ by 0.5 dB (scaling the qubit result to 10 dB gives about 2.6 times), the clocks differ 1,250-fold, and the detector budgets differ. A measurement at matched loss, clock and detectors would close it.

At the long-distance end, the longest large-alphabet link, a 2026 preprint, reached 250 km of fibre and 423 secret bits per second with four-letter time-bin symbols; its comparison with two letters is modelled, not measured [Zhou ’26]. Point-to-point links with a simplified qubit protocol have reached 421 km, at 0.25 secret bits per second [Boaron ’18]. Relay protocols such as twin-field (Twin-field QKD has both parties send weak pulses to a central station that interferes them. Because each pulse crosses only half the distance, the key rate falls with the square root of the transmission rather than the transmission itself, beating the repeaterless bound at long distance.) key distribution, which work differently, have reached 1,002 km [Liu ’23].

*Measured per mode, with the caveats above, today's best four-letter link makes about a third as much key as the best qubit link.*

## 06 THE FAIR TEST NOBODY HAS RUN

The author's proposed test is sharper than any published comparison: give the alphabet and the qubits the same modes and the same detectors, and see which makes more key. No published paper does this. The large-alphabet experiments compare themselves with a single two-letter channel on their own hardware [Zahidy ’24] [Da Lio ’21] [Zhou ’26], not with qubits run across the same resources.

So this chapter modelled it. The model is weak-pulse key distribution with decoy states, 1% misalignment error, a 2.5 GHz slot clock and detectors that may go blind after each click. On equal modes, with polarisation counted, a four-letter time-bin alphabet makes 1.13 to 1.16 times the key of time-bin qubits at every loss from 2 to 40 dB. Sixteen letters make 0.60 to 0.63 times as much, and sixty-four letters about a quarter. Across four fibre cores, a four-letter core alphabet and two dual-polarisation qubit links use the same four modes per slot and the same four detectors. The alphabet makes 1.13 to 1.16 times the key with ideal detectors, and 1.24 to 1.84 times when each detector is blind for 20 ns after a click.

The model and the measurements disagree, and the disagreement is informative. On paper, a four-letter alphabet should beat qubits per mode by about 15%. In the field it loses by about three times. On this dossier's reading the gap lies not in the accounting but in the engineering: analyser loss, a slow clock and phase stabilisation across cores.

> **OPEN-CAVEATED** — **Honest label:** these ratios, ledger claims `M1` to `M3`, come from this dossier's own model, published with the dossier as `qkd_calc.py` in its expedition folder. They hold within its scope: asymptotic key, ideal decoy estimation, no analyser loss and no blocking within a frame. A first draft compared alphabets with polarisation qubits per time slot, which gives the qubit twice the modes; that comparison (four letters at 0.58 times) is kept in the script but is not an equal-mode test. A finite-key version with measured analyser losses is bounded work.

*In this model, on equal modes and detectors a four-letter alphabet wins slightly and sixteen letters lose. Real links have not yet reached the model.*

## 07 WHERE LARGE ALPHABETS EARN THEIR KEEP

There is one regime where the author's frame-length objection largely dissolves even for large alphabets, and it is the regime of his own 2007 experiment. A continuous-wave pair source (Spontaneous parametric down-conversion: a crystal pumped by a laser occasionally splits one pump photon into two lower-energy photons born at the same instant. Pumped continuously, the source has no clock: pairs appear at random times, and the exact time of each pair is shared by both photons.) has no clock. Pairs appear at random moments, and to keep accidental double pairs rare it must be run so that any given slot almost never contains a pair. On this dossier's reading, the slots the alphabet appears to waste were never usable: the modes are not the scarce resource, the pairs are. Encoding the key in which slot the pair landed recovers timing information that a two-letter scheme throws away.

The measured results fit that reading. In 2015 a team from MIT, NIST and the Jet Propulsion Laboratory reached 6.9 secret bits per detected pair and 2.7 million secret bits per second over 20 km of fibre, with frames of 1,024 slots of 80 picoseconds each, under a security proof that covers collective Gaussian attacks [Zhong ’15]. A 2026 experiment certified entanglement spanning 668 dimensions in a time-frequency alphabet of up to 1,021 letters, and estimated a key-rate potential of about 15.6 thousand per second at 232 letters under collective attacks; it gives no fibre distance and does not define its rate unit [Chang ’26].

Large alphabets also buy robustness against background light. In 2019 Ecker and colleagues certified high-dimensional entanglement through far more noise than two dimensions allow: up to 93% noise in time-energy alphabets of 80 letters, and with tolerated noise rising from 24% to 72% as orbital-angular-momentum alphabets grew from two to seven letters [Ecker ’19]. Across a 10.2 km free-space link in Vienna, a 2023 experiment kept producing key into the dawn background light; it needed at least four letters for positive key, and more as the background rose [Bulla ’23].

> **OPEN-UNVERIFIED** — **Honest label:** how much of this robustness comes from dimension itself, and how much from the narrower time slots that a larger time-bin alphabet uses, is an open question, ledger claim `Q14`. The orbital-angular-momentum results, which involve no time slots, show that dimension alone helps. In time-bin links, narrower slots also collect less background. No experiment has separated the two.

*We conjecture that where pairs or quiet time are scarce and modes are free, large alphabets pay. The measurements so far are consistent with that.*

## 08 COMPUTING: WHAT THEORY PROMISES

For quantum computers the scarce resource is not a channel's modes but physical devices, each with many levels the machine is not using. A qudit in each device would hold log2 d bits instead of one. Theory adds two more promises: the error rate a qudit error-correcting code can tolerate rises with d, and the costly magic-state distillation (Error-corrected quantum computers can perform some operations cheaply and fault-tolerantly, but not a universal set. The missing ingredient is supplied by special resource states, magic states, which must be purified, or distilled, from many noisy copies. In most designs this distillation dominates the size and running time of the machine.) gets cheaper.

Both promises have support on paper. Simulations of qudit surface codes find thresholds rising from 8.4% for qubits toward 18% at large d, and about 30% with an enhanced decoder [Anwar ’14]. A five-level magic-state protocol tolerates 36.3% input noise [Campbell ’12]. Newer results claim more. Distillation overhead can fall with dimension even against modern qubit block codes [Campbell ’14], and a 2025 qutrit code outperforms every known qubit triorthogonal distillation code smaller than a few hundred qubits [Prakash ’25].

The threshold studies, however, are code-capacity (A code-capacity threshold assumes the checks that detect errors are themselves perfect: only the stored data suffers errors. Real machines make errors while measuring too, so circuit-level thresholds, which include faulty gates and measurements, are typically ten to a hundred times lower.) studies that hold the total error per qudit fixed as d grows, which builds in the advantage. Circuit-level evidence, with noisy gates and measurements, is thin. The one circuit-level comparison found, from imec and KU Leuven in 2025, used the five-qudit perfect code at distance three. Its thresholds were of order 10⁻⁴ and comparable for d = 2, 3 and 5, and its logical error, normalised per stored bit, was 0.57 to 0.87 times the qubit value: a modest qudit advantage at small size [Keppens ’25]. A simulator paper the same year found logical error falling with dimension for the same code, but under perfect checks [Kabir ’25]. The only fault-tolerant cost comparison found is narrow. Godwood and colleagues counted non-Clifford gates for simulating one class of operation, a diagonal quadratic evolution of a discretised field. For one algorithm family qubits were asymptotically cheaper; for the other, qudits would need an exponentially better gate synthesis to win; at small d qudits gave constant-factor savings [Godwood ’26]. The qubit baseline is also moving. In a late-2025 preprint, magic-state cultivation on Google’s Willow processor reached magic states of 0.9999 fidelity [Rosenfeld ’25].

*The theoretical gains are real, but almost all of them assume errors do not grow with the number of levels.*

## 09 COMPUTING: WHAT THE HARDWARE DELIVERS

Measured errors do grow. In trapped calcium ions at Innsbruck, a native gate that entangles two qudits reached 99.6% fidelity for qubits, 98.7% for qutrits, 97.0% for ququarts and 93.7% for five levels [Hrmo ’23]. The error rose almost sixteen-fold from d = 2 to d = 5. The authors describe the degradation as quadratic in dimension, and report that the calibration overhead does not grow with it. On the same platform, single-qudit operations cost roughly 0.2% error at d = 3 and 1% at d = 5, with large uncertainty at d = 3; each pulse is about as good as before, but a qudit operation needs more pulses [Ringbauer ’22].

Superconducting circuits show the same pattern for a different reason. In a Rochester transmon, the energy relaxation time falls from 64 microseconds on the lowest transition to 13 on the transition from the ninth level, almost five-fold [Wang ’25]. Full qudit Clifford operations on the same kind of device reached 0.985 fidelity at d = 3, 0.874 at d = 5 and 0.57 at d = 8 [Champion ’25]. The best two-qutrit superconducting gate, a variant of the controlled-phase gate, reached 97.3%, and the standard controlled-phase gate 95.2% [Goss ’22].

The most careful test is Yale's. Brock and colleagues encoded a qubit, a qutrit and a ququart in a microwave cavity with a GKP code (The Gottesman-Kitaev-Preskill, or GKP, code stores quantum information in the position and momentum of an oscillator such as a microwave cavity, as a grid of narrow peaks. Small shifts of the grid can be detected and undone, which corrects the oscillator's dominant errors. The grid can be drawn for any number of logical levels.) and corrected errors in all three. Each outlived the best uncorrected state in the same cavity by the same factor, about 1.8 [Brock ’25]. But the protected lifetimes fell from 1,537 microseconds for the qubit to 886 for the qutrit and 620 for the ququart, a 2.5-fold fall. Weighting lifetime by bits stored, a metric this dossier chose and the authors did not, gives 1,537, 1,404 and 1,240 bit-microseconds: per bit, the qubit lasted longest. The same device’s qubit gain, 1.81, was below the 2.3 reported earlier on it, which the authors attribute to changes in the device and experiment.

The first logical qutrit protected by a fault-tolerant code was reported in a preprint from Innsbruck in November 2026: 81 logical operations at 99.23% average fidelity, and a fault-tolerant magic state at 96% [Tirler ’26]. Another preprint used six levels of one trapped ion to carry an error-corrected qubit beyond break-even [DeBry ’25]: many levels spent on redundancy, not on a larger alphabet.

> **OPEN-UNVERIFIED** — **Honest label:** both preprint results above, ledger claims `C11` and `C12`, are not yet through peer review. The logical-qutrit abstract shows no comparison with an unencoded qutrit, so whether it beats break-even is not established.

*In the hardware so far, error per operation grows with the number of levels.*

## 10 THE BREAK-EVEN RATE

How fast may errors grow before qudits stop paying? This chapter built a toy model to ask. It counts the devices needed to store one logical bit at a fixed failure rate in a surface code, counts each qudit as one device, which flatters qudits, and treats two cases: thresholds that rise with d as the theoretical bound does, or that do not rise at all. In each case it finds the largest growth of error per operation, relative to qubits, at which qudits still need no more devices.

The answer depends strongly on the assumptions. If thresholds rise and the qubit error is 0.1%, a ququart may have 3.5 times the qubit's error and a sixteen-level qudit 8.7 times. If thresholds do not rise, the allowance falls to about 2.0 and 3.3 times at 0.1%, close to log2 d, and to 1.5 and 1.9 times at 0.3%. The measured two-ion gate errors grow 3.3, 7.5 and 15.8 times at d = 3, 4 and 5, above every break-even line. Full qudit Cliffords on transmons fare worse. Only the transmon's native single-pulse gates, which are not complete operations, stay below the most lenient line, and only up to five levels.

*(figure: How fast may error grow with d before qudits stop paying? — Largest growth of error per operation, relative to the qubit case, at which a d-level qudit surface code still needs no more devices per stored bit than qubits, from this dossier’s toy model under four assumptions: thresholds p_th that rise with d as the theoretical bound (rising) or not at all (flat), and a qubit error of 0.1% or 0.3%. Black: measured growth of two-qudit gate error in trapped ions, relative to the same gate on qubits (Hrmo ’23). Model lines [OPEN-CAVEATED: hold only within the toy model]; measured points [ESTABLISHED].)*

> **OPEN-CAVEATED** — **Honest label:** the break-even rates, ledger claim `M5`, hold only within this toy model, published with the dossier as `qudit_ftqc_toy_model_v2.py` in its expedition folder. It ignores time, magic states, decoding, readout and calibration, and the rising-threshold case scales thresholds with a code-capacity bound. A first draft fitted its transmon curve to native-gate data while citing full-Clifford data, and promoted one case to a rule; both are corrected here. A circuit-level simulation at code distance five or more, with errors that grow as measured, would test it.

*In this toy model, qudits pay only if error per operation grows by less than about two to nine times across d = 3 to 16. No measured complete operation does yet.*

## 11 WHAT WOULD SETTLE IT, AND WHAT THE THESIS DOES NOT EXPLAIN

For key distribution, one experiment would settle the central question: a four-letter alphabet and qubits run on the same fibre modes, the same detectors and the same clock, with finite-key security for both. If the model is right, the alphabet should win by about 15%; if the field results reflect something deeper than engineering, it will lose. Separating dimension from slot width in the noise-tolerance results would settle the second. For computing, the decisive missing numbers are two-qudit gate fidelity against d for gates that act on all d levels; leakage, crosstalk and readout against d; circuit-level thresholds at larger code distances; and any logical qudit whose errors fall as the code grows, which no platform has shown.

The thesis does not explain everything. Its per-mode accounting assumes one photon per letter, and says nothing about encodings that put several photons or continuous variables in each mode. It does not treat quantum networks, where entanglement swapping and repeaters may value high-dimensional entanglement differently. It does not treat qudit simulations of physical systems that are themselves many-levelled, where a qudit may be the natural unit rather than an encoding. And it does not explain why the model's 15% edge for four letters has not appeared in the field; engineering is the likely cause, but that is an inference.

> **FORECAST** — **F1 — proposed estimate, ~15%:** a large-alphabet link overtakes the qubit records per mode. Qubit links keep gaining from detector arrays, and the multicore alphabets so far lose about three times per mode, so a reversal within two years would need both a much faster clock and much lower analyser loss. **Signpost:** by 2028-12-31, a peer-reviewed paper reports a prepare-and-measure QKD link with alphabet size four or more and a composable finite-key proof whose secret key per second per spatial mode and wavelength channel exceeds that of Li et al. 2023 (115.8 Mb/s at 2.2 dB) or Grünenfelder et al. 2023 (64 Mb/s at 10 km), at a fibre loss within 1 dB of the qubit result it is compared with. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F2 — proposed estimate, ~20%:** a two-qudit gate at four levels reaches qubit-grade fidelity. The best published four-level two-qudit gate, at 97.0% in 2023, would need its error cut six-fold, though control techniques reaching that level exist for qubits on the same platforms. **Signpost:** by 2028-12-31, a peer-reviewed paper reports an entangling gate between two qudits with d of four or more that acts non-trivially on all d levels of each, with an average gate fidelity of at least 99.5% measured by randomised or interleaved randomised benchmarking, on any platform. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F3 — proposed estimate, ~20%:** a logical qudit shows error suppression with code size. The first fault-tolerantly encoded logical qutrit appeared as a preprint in November 2026, and suppression with distance needs much larger devices than a first encoding. **Signpost:** by 2029-12-31, a peer-reviewed paper reports a logical qudit with d of three or more, encoded in a stabiliser code family at two or more code distances, whose logical error per error-correction round is lower at the larger distance by more than its stated uncertainty, on any platform. Drafted by AI; awaiting the author's sign-off.

*We conjecture that a large alphabet is not free bits but a trade of modes for detections: free up to about four letters, and worth paying beyond that only where detections, pairs or quiet time are the dearer resource.*

## 12 REPORTED CLAIMS REGISTER

> **REPORTED** — **Non-independent source, not used as a premise:** the Innsbruck QUDITS project's report to its funder, covering 2023 to mid-2025, states that the quality of local qudit operations does not fall with d, and that entangling error is largely independent of d [QUDITS ’25]. It gives no numbers. The only published two-qudit numbers from the same group, in section 09, show error growing steeply with d. The ordinary explanation is that the report describes a newer gate scheme whose results are not yet published. Nothing else in this chapter depends on it.

**CHAPTER 2 · THE SIMULATION · WORKING DRAFT**

## 13 A SIMULATION NOBODY HAD RUN

The number that decides whether qudit computers pay had never been measured, even in simulation. That number is how much error a qudit surface code tolerates when its gates and measurements are noisy, round after round, as the code grows. Earlier studies established that qudit codes tolerate more noise when the checks themselves are perfect [Anwar ’14] [Marks ’17], or when only measurements are noisy [Watson ’15]. The one circuit-level qudit study found, with noisy gates and measurements, uses a five-qudit code at a single small size, too small to show a threshold [Keppens ’25].

So this chapter built the simulation. It runs a storage experiment on the rotated surface code for qubits, qutrits and five-level qudits at code sizes (distances) 3, 5, 7 and 9. Every reset, gate and measurement is faulty at the same rate *p*, for as many rounds as the code distance. The code, the raw results and the tests are published with the dossier, so anyone can rerun every number below.

> **OPEN-UNVERIFIED** — **Honest label:** that no earlier circuit-level qudit surface-code study at several distances exists is an absence of evidence from AI literature searches, ledger claim `S0`. A related 2026 preprint studies a foliated qudit toric code under noise close to measurement-only [Üstün ’26]. **Anyone who finds a prior circuit-level study gets named credit.**

*The deciding number for qudit computers had not been simulated. This is a first draft of it.*

## 14 THE DECODER PROBLEM

A surface code is read through its defects (A defect is a check that reports something wrong. Errors create defects at the ends of chains of faults; the decoder's job is to guess which faults created the defects it sees, and undo them.). For qubits, errors leave defects in pairs, and the standard decoder pairs them up. For qudits each defect carries a charge, a number between 1 and one less than the number of levels. Three or more defects can then have charges that cancel only together: three faults meeting at one check leave three defects and no pair. That pairing does not carry over to qudits was noted in 2014 [Anwar ’14].

This chapter's first attempt confirmed it the hard way. A pairing-based decoder made qudit codes look far worse than qubits, and a review traced the cause to the decoder, not the code. The fix had two steps. The first was an exact decoder that finds the cheapest set of faults consistent with the defects, solved as an integer program; it is correct but takes up to seconds per run. The second was a fast decoder built on what the exact one actually chooses. It considers single defects sent to the boundary, cancelling pairs, cancelling triples joined at a junction point, and pairs and triples sent to the boundary through a junction. For five-level qudits it also considers cancelling quadruples, because five-level charges often cancel only in fours. It then picks the cheapest combination that covers every defect.

On identical runs, the five-level decoder matched the exact one closely: 47 failures against 47 at distance 3 and 15 against 16 at distance 5, about 70 times faster. At distance 7 only 60 runs could be compared, with 2 failures each. For qutrits, over 2,316 runs at distance 7, the decoder failed 93 times against the exact decoder's 88, about 5% more. The exact decoder sometimes joins four qutrit defects in one tree, even though their charges could be paired: two nearby defects of charge 1 and two of charge 2 can be cheaper to join through one shared chain than as two long pairs. A decoder extended to build such trees failed 91 times. So the qutrit results below understate qutrit codes slightly, by roughly that margin.

> **OPEN-CAVEATED** — **Honest label:** the decoder comparisons, ledger claim `S1`, cover distances 3 to 7 with modest run counts. Even the exact decoder finds the cheapest correction, not the most likely one, so it is not the best possible decoder either. An earlier five-level sweep with the weaker decoder showed no threshold at all, so the five-level results depend heavily on the decoder; that sweep is published alongside the final one.

*Qudit codes need decoders that see groups, not pairs. With one, the picture changes.*

## 15 CHECKING THE SIMULATOR

The qubit case is the control. With the group-selection decoder, which for qubits reduces to pairing, qubit codes of neighbouring sizes cross at error rates between 0.66% and 0.76%. An AI reviewer checked the qubit decoder against the standard pairing tool on identical runs and found the same failures within statistics. A 2026 study using the field's standard tools found a crossing of about 0.7 to 0.8% for this kind of noise [Stack ’26]. Two AI reviews checked the gate rules, the commuting checks and the code distance. Every single fault, and every set of up to three faults at distance 7, is corrected.

*For qubits, the simulator reproduces the published threshold.*

## 16 WHAT THE SIMULATION SHOWS

The most robust measure here is where the distance-9 code stops beating the distance-3 code. For qubits that happens at 0.74% (95% range 0.68 to 0.79%), for qutrits at 0.85% (0.78 to 0.93%), and for five-level qudits at 0.97% (0.90% to above 1.0%). The five-level gain, about 30%, is clearly resolved. The qutrit gain, about 15%, is marginal; its decoder understates it only slightly.

At an error rate of 0.8%, qubit codes get worse as they grow: failure per run rises from 3.69% at distance 3 to 4.87% at distance 9. Five-level codes at the same error rate still get better, from 3.96% to 2.17%. Below threshold the difference compounds. At 0.5% error and distance 9, qubit codes failed in 172 of 31,500 runs (0.55%), qutrit codes in 3 of 1,500 (0.20%), and five-level codes in none of 1,000. Each qutrit also stores 1.58 bits, and each five-level qudit 2.32, in the same number of devices.

Larger codes are the real test, because small codes can flatter a result. So the qubit and five-level codes were also run at distance 11. Qubit codes of distance 9 and 11 cross at 0.76% (95% range 0.64 to 0.80%), close to their distance 3 and 9 crossing. Five-level distance-11 codes beat distance 9 at every error rate tried: 1.30% failure against 2.17% at 0.8%, 3.20% against 3.65% at 0.9%, and 5.90% against 6.70% at 1.0%. Their crossing therefore lies near or above 1.0%. The last two differences are within statistics, and in 41% of resamples the crossing falls between 0.85 and 1.0%, so the five-level gain at these sizes is between roughly 12% and 30% or more.

*(figure: Does growing the code help? Distance 9 against distance 3 — Ratio of logical failure per run at code distance 9 to that at distance 3, for each kind of code, under uniform circuit-level depolarizing noise in this dossier’s simulator. Where a line crosses 1, growing the code stops helping: near 0.7% for qubits, near 0.8% for qutrits and near 1.0% for five-level qudits. Distance-9 points rest on 1,000 to 1,500 runs (the five-level point at 0.5% had no failures and is omitted) [OPEN-CAVEATED: holds within the simulated noise model and statistics].)*

> **OPEN-CAVEATED** — **Honest label:** these results, ledger claims `S3` and `S4`, hold within the simulation's scope. That scope is uniform depolarizing noise at the same rate for every operation, one syndrome schedule, a storage experiment only, no leakage out of the qudit, and 1,000 to 31,500 runs per point at distances 9 and 11. At distance 11 the five-level decoder only considers groups whose members lie within three of the costliest single fault steps of each other, instead of four, so that it fits in memory; on 240 distance-9 runs it chose exactly as the standard version did. Intervals come from resampling each point's failure count. Larger codes, more runs and better decoders would narrow them.

*In this simulation, five-level surface codes tolerate about 30% more noise than qubit codes; qutrits probably somewhat more than qubits.*

## 17 HOW CLEAN MUST QUDIT GATES BE?

The question that matters is how much worse a qudit operation may be before the qudit code stops paying. To answer it, this chapter ran 6,000 more five-level runs and 60,000 more qubit runs at distance 9. Qubit codes at 0.5% error failed in 172 of 31,500 runs, 0.55% per stored bit. Five-level codes at 0.7% error failed in 26 of 3,000 runs: 0.87% per run, but 0.37% per stored bit, because each five-level qudit stores 2.32 bits. If five-level codes were no better per bit, about 38 failures would have been expected; seeing 26 or fewer would then happen about 2.6% of the time.

A smooth fit gives the crossover point. Across error rates of 0.5 to 0.9%, five-level failure at distance 9 rises as the error rate to the power 5.4, a fit the data accept. It matches the qubit's per-bit failure at 0.5% when five-level operations are 1.46 times as error-prone, with a 95% range of 1.39 to 1.52. Up to that factor, a five-level code of the same distance stores each bit more reliably than a qubit code, using fewer devices. For qutrits the margin is thinner: at 0.6% error their per-bit failure, 0.71%, is already above the qubit's 0.55%.

The hardware is far from this margin. The only published two-qudit gate fidelities across several levels, from trapped ions, imply errors about 2.9 times the qubit gate's for qutrits and about 13 times for five levels, once converted to this simulation's error measure [Hrmo ’23]. They concern the entangling gate alone, while the simulation scales every operation together.

> **OPEN-CAVEATED** — **Honest label:** the tolerance, ledger claim `S5`, compares codes of equal distance, 9, with the qubit at a single error rate of 0.5%; it is not optimised over code size and may differ at other distances or error rates. The range comes from resampling every failure count and refitting, and assumes the power-law form. It inherits every restriction of section 16. The conversion from the published average gate fidelity assumes uniform depolarizing gate noise. A simple scaling model that lets thresholds rise as the theoretical bound predicts gives more lenient tolerances than this simulation.

*In this simulation, five-level qudits pay only when their gates come within about 1.46 times the qubit's error. Today's best measured five-level gate is about nine times further away.*

## 18 WHAT THIS CHAPTER DOES NOT YET SHOW

It does not include leakage, crosstalk or noise that hits nearby levels more than distant ones, all of which real qudits suffer. It decodes the two error types separately, as the qubit baseline does, which leaves a known improvement unused for both. It uses one syndrome schedule and one experiment, storage of a single logical state. Its decoders are checked against the exact one at distances 3 to 7, not 9, and the qutrit decoder falls about 5% short at distance 7. Its thresholds are crossing points of codes up to distance 11, not extrapolations, and the five-level crossing between distances 9 and 11 is not yet bracketed from above. Each of these is the next piece of work, and the published code is built to take it.

*A first circuit-level answer: five-level codes earn their extra levels if their gates can be kept nearly as clean as qubits'. A good qudit decoder is not optional: with a weaker one, the five-level advantage disappeared.*

## References

- **Ali-Khan ’07** — Ali-Khan, Broadbent and Howell (2007). Encoded a key in the arrival times of energy-time entangled photon pairs from a continuous-wave source, with an alphabet of roughly 1,300 time slots: more than ten raw bits per pair at a high error rate, and about four bits per pair at 5% error with wider slots. The founding demonstration that a photon pair can carry many bits of key. No secure key rate was reported. *Phys. Rev. Lett. 98, 060503 (2007), DOI 10.1103/PhysRevLett.98.060503*

- **Pirandola ’17** — Pirandola, Laurenza, Ottaviani and Banchi (2017). Proved the maximum secret key a lossy optical channel can carry per mode without a quantum repeater: minus log2 of one minus the transmission, about 1.44 times the transmission at high loss. This is the ceiling every key-distribution link, qubit or large-alphabet, sits under. *Nat. Commun. 8, 15043 (2017), DOI 10.1038/ncomms15043*

- **Li ’23** — Li, Zhang, Tan, Lu, Liao, Huang et al., with Zhang, Peng, You, Xu and Pan (2023). Polarisation-qubit key distribution at 2.5 GHz: 115.8 Mb/s of secret key over 10 km (2.2 dB) and 22.2 Mb/s over 50 km (9.5 dB). The key-basis detectors were split into eight independent pixels, so they could count hundreds of millions of photons a second. *Nat. Photon. (2023), DOI 10.1038/s41566-023-01166-4, arXiv:2307.02364*

- **Islam ’17** — Islam, Lim, Cahall, Kim and Gauthier (2017). Four-letter time-bin key distribution with a finite-key security proof, reaching 26.2 Mb/s of secret key over 4 dB (20 km) of loss, a record at the time, with four single-pixel detectors near saturation. *Sci. Adv. 3, e1701491 (2017), DOI 10.1126/sciadv.1701491*

- **Grünenfelder ’23** — Grünenfelder, Boaron, Resta, Perrenoud, Rusca, Barreiro et al., with Zbinden (2023). Time-bin key distribution with a simplified three-state protocol at 64 Mb/s over 10 km (1.6 dB), using a fourteen-pixel superconducting detector in the key basis. *Nat. Photon. 17, 422 (2023), DOI 10.1038/s41566-023-01168-2*

- **Sheridan ’10** — Sheridan and Scarani (2010). Proved security for key distribution with d-letter alphabets and computed the tolerable error rate: 11.0% for qubits rising to 18.9% at d = 4 in the two-basis protocol. The basis of the noise-tolerance argument for large alphabets. *Phys. Rev. A 82, 030301(R) (2010), arXiv:1003.5464*

- **Sit ’17** — Sit, Bouchard, Fickler, Gagnon-Bischoff, Larocque, Heshami, Elser, Peuntinger, Günthner, Heim, Marquardt, Leuchs, Boyd and Karimi (2017). Sent two- and four-letter structured-light alphabets across 0.3 km of turbulent air in Ottawa. The four-letter link had twice the error rate (11% against 5%) yet more secret key per sifted photon (0.65 against 0.43 bits). *Optica 4, 1006 (2017), DOI 10.1364/OPTICA.4.001006*

- **dos Santos ’26** — dos Santos, Sawada, Villalba, Jara et al., with Walborn and Lima (2026). Four-letter key distribution using all four cores of a deployed multicore fibre in Concepción, reaching 6.19 × 10⁻³ secret bits per pulse at 10 dB with a composable finite-key proof, at a 2 MHz clock. Its comparison table places a single-core qubit system at about 8.9 × 10⁻³ at similar loss. *DOI 10.1103/y779-t6ry (American Physical Society, 2026), arXiv:2606.04211*

- **Mirhosseini ’15** — Mirhosseini, Magaña-Loaiza, O’Sullivan, Rodenburg, Malik, Lavery, Padgett, Gauthier and Boyd (2015). Seven-letter key distribution with orbital angular momentum of light over a 2 m laboratory link, at 2.05 bits per sifted photon. The receiver optics transmitted about 3% of the light before detection, showing an analyser cost that grows with the alphabet. *New J. Phys. 17, 033033 (2015), DOI 10.1088/1367-2630/17/3/033033, arXiv:1402.7113*

- **Zhou ’26** — Zhou, Zhou, Wu, Zeng, Yuan and Wang (2026). A preprint reporting four-letter time-bin key distribution with directly modulated lasers to 250 km of fibre, 423 secret bits per second. Its comparison with a two-letter system is modelled, not measured. Not yet peer reviewed. *arXiv:2603.12819 (2026)*

- **Boaron ’18** — Boaron, Boso, Rusca, Vulliez, Autebert, Caloz et al., with Zbinden (2018). Point-to-point time-bin key distribution with a simplified three-state protocol and finite-key analysis over 421 km of ultra-low-loss fibre (71.9 dB), at 0.25 secret bits per second. *Phys. Rev. Lett. 121, 190502 (2018), DOI 10.1103/PhysRevLett.121.190502*

- **Liu ’23** — Liu, Zhang, Jiang, Chen, Zhang, Pan et al., with Wang, Zhang and Pan (2023). Twin-field key distribution over 1,002 km of ultra-low-loss fibre, at 9.5 × 10⁻¹² secret bits per pulse (asymptotic). The distance record for any key distribution, held by a relay-type protocol. *Phys. Rev. Lett. 130, 210801 (2023), DOI 10.1103/PhysRevLett.130.210801*

- **Zahidy ’24** — Zahidy, Ribezzo, De Lazzari, Vagniluca et al. (2024). Four-dimensional key distribution combining two fibre cores with two time bins over a 52 km deployed multicore fibre loop in L’Aquila at about 22 dB, with finite-key security. It compared itself with a single two-dimensional channel on the same hardware, not with parallel qubit links. *Nat. Commun. 15, 1651 (2024), DOI 10.1038/s41467-024-45876-x*

- **Da Lio ’21** — Da Lio, Cozzolino, Biagi et al. (2021). Path-encoded four-letter key distribution over a 2 km multicore fibre, about 6.3 Mb/s against 3.7 Mb/s for a two-letter path encoding on the same setup. Like the other multicore experiments, it compared with a single two-letter channel, not with parallel qubits. *npj Quantum Inf. (2021), DOI 10.1038/s41534-021-00398-y, arXiv:2103.05992*

- **Zhong ’15** — Zhong, Zhou, Horansky, Lee, Verma, Lita et al., with Shapiro and Wong (2015). Energy-time entangled key distribution from a continuous-wave pair source with frames of 1,024 slots of 80 ps: 6.9 secret bits per detected pair and 2.7 Mb/s over 20 km of fibre, with security proven against collective Gaussian attacks. *New J. Phys. 17, 022002 (2015), DOI 10.1088/1367-2630/17/2/022002*

- **Chang ’26** — Chang et al. (2026). Time-frequency entangled photons with a local dimension of up to 1,021, with 668-dimensional entanglement (5.7 ebits) certified, and an estimated composable key-rate potential under collective attacks of 15.6 thousand per second (unit written as kB/s and not defined) at dimension 232. *Sci. Adv. 12, eaee1333 (2026), DOI 10.1126/sciadv.aee1333, arXiv:2603.18212*

- **Ecker ’19** — Ecker, Bouchard, Bulla, Brandt, Kohout, Steinlechner, Fickler, Malik, Guryanova, Ursin and Huber (2019). Showed that high-dimensional entanglement can be certified through far more noise than two-dimensional entanglement: in time-energy alphabets of up to 80 letters, with up to 93% of the signal replaced by noise. The basis of the noise-robustness argument for large alphabets. *Phys. Rev. X 9, 041042 (2019), DOI 10.1103/PhysRevX.9.041042*

- **Bulla ’23** — Bulla, Pivoluska, Hjorth, Kohout, Lang, Ecker, Neumann, Bittermann, Kindler, Huber, Bohmann and Ursin (2023). Energy-time entanglement over a 10.2 km free-space link in Vienna, certified at dimensions 4 to 36. Positive key required at least four letters, and more as dawn background light rose. *Phys. Rev. X 13, 021001 (2023), DOI 10.1103/PhysRevX.13.021001, arXiv:2204.07536*

- **Anwar ’14** — Anwar, Brown, Campbell and Browne (2014). Decoders for qudit surface codes: simulated thresholds rising from 8.4% for qubits toward about 18% at large d with a refined decoder and about 30% with an enhanced one, under noise that holds total error per qudit fixed and assumes perfect error detection. *New J. Phys. 16, 063038 (2014), DOI 10.1088/1367-2630/16/6/063038*

- **Campbell ’12** — Campbell, Anwar and Browne (2012). Magic-state distillation for every prime dimension: a five-level protocol tolerates 36.3% input noise, well above qubit protocols of the time. The comparison was with qubit protocols from 2005. *Phys. Rev. X 2, 041021 (2012), arXiv:1205.3104*

- **Campbell ’14** — Campbell (2014). Showed that magic-state distillation overhead can fall as the qudit dimension grows, compared against both the qubit 15-to-1 protocol and modern qubit block codes, with noisy input states. *Phys. Rev. Lett. 113, 230501 (2014), DOI 10.1103/PhysRevLett.113.230501, arXiv:1406.3055*

- **Prakash ’25** — Prakash and Saha (2025). A qutrit magic-state distillation code, [[20,7,2]] over three levels, with yield parameter 1.51, which the authors show outperforms all known qubit triorthogonal codes smaller than a few hundred qubits. *Quantum 9, 1768 (2025), DOI 10.22331/q-2025-06-12-1768, arXiv:2403.06228*

- **Keppens ’25** — Keppens, Eggerickx, Levajac, Simion and Sorée (2025). A circuit-level comparison of the five-qudit perfect code at distance three with flag qudits, for d = 2, 3 and 5: thresholds of order 10⁻⁴, comparable across d, and logical error per stored bit 0.57 to 0.87 times the qubit value. *Phys. Rev. A 112, 032435 (2025), DOI 10.1103/2w52-qd2j, arXiv:2502.05992*

- **Kabir ’25** — Kabir et al. (2025). A preprint presenting a qudit stabiliser simulator, Sdim; under perfect checks it finds logical error of the five-qudit perfect code falling as the dimension rises from three to seven. *arXiv:2511.12777 (2025)*

- **Godwood ’26** — Godwood, Kürkçüoğlu, Perdue, Maneyro and Roggero (2026). Counted non-Clifford gates for simulating diagonal quadratic evolution of a discretised scalar field with qubit and qudit encodings: qubits asymptotically cheaper for linear-combination-of-unitaries methods, qudits needing an exponential synthesis advantage for product formulas, and constant-factor qudit savings at small d. *Phys. Rev. A 114, 022427 (2026), DOI 10.1103/832q-bqlx, arXiv:2604.26792*

- **Rosenfeld ’25** — Rosenfeld, Gidney et al. (2025). A preprint reporting magic-state cultivation on Google’s 105-qubit Willow processor with a distance-3 colour code, raising magic-state fidelity to 0.9999 from an injection error of 4.4 × 10⁻³, keeping about 8% of attempts. *arXiv:2512.13908 (2025)*

- **Hrmo ’23** — Hrmo, Wilhelm, Gerster, van Mourik, Huber, Blatt, Schindler, Monz and Ringbauer (2023). A native entangling gate between two trapped-ion qudits, with fidelity 99.6% for qubits, 98.7% for qutrits, 97.0% for ququarts and 93.7% for five levels. The only published two-qudit gate fidelities across several d on one platform. *Nat. Commun. 14, 2242 (2023), DOI 10.1038/s41467-023-37375-2*

- **Ringbauer ’22** — Ringbauer, Meth, Postler, Stricker, Blatt, Schindler and Monz (2022). A universal qudit processor in trapped calcium ions with up to seven levels per ion. Single-qudit operation error grew from about 0.2% at d = 3 to 1% at d = 5, because each operation needs more pulses. *Nat. Phys. 18, 1053 (2022), DOI 10.1038/s41567-022-01658-0*

- **Wang ’25** — Wang, Parker, Champion and Blok (2025). Controlled and read out a superconducting transmon up to ten levels. The energy relaxation time fell from 64 µs on the lowest transition to 13 µs on the ninth, and the higher levels decayed more during readout. *Phys. Rev. Applied 23, 034046 (2025), arXiv:2407.17407*

- **Champion ’25** — Champion, Wang, Parker and Blok (2025). Efficient control of a transmon qudit using spin-like rotations: full qudit Clifford operations reached 0.985 fidelity at d = 3, 0.874 at d = 5 and 0.57 at d = 8. *Phys. Rev. X 15, 021096 (2025)*

- **Goss ’22** — Goss, Morvan, Marinelli, Mitchell, Nguyen, Naik, Chen, Jünger, Kreikebaum, Santiago, Wallman and Siddiqi (2022). High-fidelity two-qutrit entangling gates on superconducting circuits: 97.3% process fidelity for the best variant and 95.2% for the standard controlled-phase gate, below routine two-qubit gates. *Nat. Commun. 13, 7481 (2022), arXiv:2206.07216*

- **Brock ’25** — Brock, Singh, Eickbusch, Sivak, Ding, Frunzio, Girvin and Devoret (2025). Error-corrected a qubit, a qutrit and a ququart encoded in a microwave cavity with the GKP code, each beyond break-even by about 1.8 times. The protected lifetimes fell as d rose, so per stored bit the qubit lasted longest. *Nature 641, 612 (2025), DOI 10.1038/s41586-025-08899-y, arXiv:2409.15065*

- **Tirler ’26** — Tirler, Heinz, Gerster, John, Pareek, Gollerthan, Meth, Müller and Ringbauer (2026). A preprint reporting the first fault-tolerantly encoded logical qutrit in trapped ions, with 81 logical operations at 99.23% average fidelity and a fault-tolerant magic state at 96%. Not yet peer reviewed. *arXiv:2611.35242 (2026)*

- **DeBry ’25** — DeBry, Meister, Valdes Martinez, Bruzewicz, Shi, Reens, McConnell, Chuang and Chiaverini (2025). Used six levels of one trapped ion to carry an error-corrected qubit beyond break-even, an example of many levels spent on redundancy rather than on a larger alphabet. *arXiv:2503.13908 (2025)*

- **QUDITS ’25** — QUDITS project, Universität Innsbruck (ERC grant 101039522), periodic report (2025). The project's report to its funder, covering January 2023 to June 2025, states that local-operation quality does not fall with qudit dimension and that entangling error is largely independent of it. It gives no numbers. Recorded as the project's own claim. *CORDIS, cordis.europa.eu/project/id/101039522/reporting*

- **Marks ’17** — Marks, Jochym-O’Connor and Gheorghiu (2017). Compared qudit colour and surface codes under code-capacity depolarizing noise (perfect checks): thresholds rise with qudit dimension, the colour code levelling off near 17.1% against 9.75% for qubits. *New J. Phys. 19, 113022 (2017), DOI 10.1088/1367-2630/aa939a, arXiv:1701.02335*

- **Watson ’15** — Watson, Anwar and Browne (2015). A fast fault-tolerant decoder for qubit and qudit surface codes under noisy syndrome measurement (phenomenological noise), with thresholds that rise with qudit dimension; it notes that matching decoders do not carry over directly to qudits. *arXiv:1411.3028 (2014)*

- **Üstün ’26** — Üstün, Devitt and Saied (2026). A preprint on a foliated qudit toric code under noise close to measurement-only, reporting thresholds of about 2.3%, 3.2% and 4.1% for dimensions 3, 5 and 7. Not a circuit-level surface-code study at several distances. *arXiv:2607.13784 (2026)*

- **Stack ’26** — Authors of the preprint 'Real-Time Quantum Error Correction System Stack' (2026). A preprint that simulated rotated surface codes at distances 3 to 17 under circuit-level depolarizing noise with Stim and PyMatching and found a threshold crossing of about 0.7 to 0.8%, consistent with the 0.7 to 1.1% range it cites for this family of noise models. *arXiv:2605.30765 (2026)*
