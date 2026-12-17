# Circuit-level qudit surface code simulator (Chapter 2 provenance)

Everything needed to rerun Chapter 2's numbers on a laptop (Python 3, numpy, scipy, pymatching).

- `qudit_surface.py` — rotated qudit surface code for prime q: layout and stabiliser coefficients,
  non-interleaved syndrome circuit, uniform generalised-depolarizing circuit noise, Pauli-frame
  simulator, detector graph built from unit faults, and decoders:
  - `MILPDecoder` — exact minimum-weight Z_q chain (integer program). Slow; the reference.
  - `FastSteinerDecoder` — group selection: singles to boundary, neutral pairs, pairs to boundary
    through a junction, neutral triples through a junction; exact cover by a small ILP. Used for q = 2, 3.
  - `Fast4VDecoder` — adds irreducible neutral 4-groups and non-neutral triples to boundary. Used for q = 5.
  - `Experiment.decode` (iterated matching), `ClusterMILPDecoder`, `HybridDecoder`, `SteinerDecoder`,
    `Fast4Decoder` — earlier variants kept for the record; the first three are known to be flawed.
- `sweep2.py` (q = 2, 3; results2.jsonl also holds a superseded five-level sweep with the weaker FastSteinerDecoder, which shows no five-level threshold) and `sweep3.py` (q = 5, Fast4VDecoder): the sweeps; resumable, independent seed per chunk,
  time-outs counted as failures, code version (hash) recorded per row.
- `results2.jsonl`, `results3.jsonl`: raw results. `agg3.py` → `final_table.json`.
- `t4.py`, `t5.py`: every single fault is corrected; random 2- and 3-fault sets.
- `t15.py`, `t19.py`: fast decoders against the exact decoder on identical shots.
- `review.md`: an independent AI code-and-novelty review of the first version (before the fast decoders),
  including findings that withdrew three early claims.

Known limitations: memory-Z experiment only; non-interleaved schedule; X and Z decoded separately
(no Y correlations, as for the MWPM qubit baseline); uniform depolarizing noise per location (it gives
qudit faults a higher chance of a harmful X part, which biases against qudits); no leakage; distance-9
points have 1,000–1,500 shots; the fast decoders are near-exact, verified against the exact decoder at
distance 5 (and spot-checked at 7), not at 9.

Revisions after the Chapter 2 hostile review (verification/redteam_chapter2.md):
- results3.jsonl keeps only unique chunks produced by code version 8f4d9ea52d; superseded rows (duplicates and an earlier
  decoder version) are in results3_superseded_rows.jsonl. q = 2, 3 rows come from version 5f0a889483, which differs
  from the current file only by later-appended decoder classes and a no-op hook.
- agg4.py: deduplicated aggregation and parametric-bootstrap 95% intervals on crossing points (crossings.json).
- t22.py: production decoders against the exact decoder at distance 7 (qutrit FastSteiner 15 vs exact 11 failures in
  400 runs; five-level Fast4V 2 vs 2 in 60 runs).
- t4.py / t5.py exercise the old iterated-matching decoder only.

Second revision (16 Dec, evening):
- Fast4GDecoder (qudit_surface.py): every charge-neutral 4-group, with the exact two-junction tree.
  The exact decoder sometimes joins four qutrit defects in one tree although their charges could be
  paired ({1,1 | 2,2}: the shared segment carries charge 2). Its inner search is in C (tj.c; build
  with `gcc -O3 -shared -fPIC -o libtj.so tj.c`; loaded only when Fast4GDecoder is used).
  Fast4VDecoder output is unchanged from the published version (checked run for run at distances 5 and 7).
- t25.py: FastSteiner vs Fast4G vs exact on qutrits, distance 7, p = 0.008, seeds 101 and 102:
  2,316 runs, failures 93 / 91 / 88. The qutrit decoder understates qutrits by about 5%; the earlier
  15 vs 11 (400 runs) was a small-sample overstatement. No qutrit re-sweep was run.
- sweep5.py -> results5.jsonl: 60,000 extra qubit runs (p = 0.005, 0.006) and 6,000 extra five-level
  runs (p = 0.006, 0.007, 0.008), all at distance 9, independent seeds (chunk indices from 1000).
  agg4.py now reads results2, results3 and results5.
- tol.py -> tolerance.json: power-law fit of five-level distance-9 failure (p = 0.005-0.009) against
  the qubit's per-bit failure at p = 0.005; tolerance 1.46 (95% 1.39-1.52, parametric bootstrap).
- t23.py / t24.py: diagnosis of decoder disagreements (cost per connected piece of the exact correction).

Distance 11 (17 Dec):
- qudit_surface.py: group scoring (_junction_min, quadruple splits) computed in row chunks of 4,096 so
  memory stays bounded; results identical to the previous version run for run (FastSteiner q=2,3;
  Fast4V q=5 at distances 7 and 9; Fast4G q=3).
- sweep6.py -> results6.jsonl: qubit distance 11 at p = 0.006-0.008 (6,000 runs each); five-level
  distance 11 at 0.008 (1,000), 0.009 (2,000), 0.010 (1,000) and distance 9 at 0.009 (+1,000) and
  0.010 (+400), with Fast4VDecoder(local_edges=3): identical decisions to local_edges=4 on 240
  distance-9 runs; groups selected by the default decoder spanned at most 3 steps.
- agg4.py adds distance 9/11 and 3/11 crossings. Qubit 9/11: 0.76% (95% 0.64-0.80). Five-level:
  distance 11 below distance 9 at 0.8, 0.9 and 1.0%; crossing near or above 1.0%.
