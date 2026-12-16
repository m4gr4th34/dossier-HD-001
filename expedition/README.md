# Expedition — provenance, not the paper

These files are the raw working material behind Chapter 1. They are kept for provenance: anyone can see what the AI research passes read, computed and could not verify. They are not the paper, and they are not reviewed.

- `research_notes/qkd_notes.md` — first research pass on key distribution (bounds, thresholds, experimental record, equal-resource model).
- `research_notes/qudit_ftqc_notes.md` — first research pass on qudit fault tolerance (theory, platforms, toy model).
- `research_notes/second_pass_verification.md` — second pass: 23 load-bearing numbers re-read from primary sources.
- `scripts/qkd_calc.py` — bounds, thresholds, normalisation of published results, and the equal-resource model (claims M1–M4).
- `scripts/qudit_ftqc_toy_model.py` and its output — the toy surface-code model (claim M5).

Errors later found in these notes (corrected on the page, left as written here):
- Goss et al. 2022: 97.3% is the CZ† gate; the standard CZ is 95.2%.
- Wang et al. 2024/2025: the ~16% loss of |9⟩ is decay during readout, not separately attributed to readout-induced decay; published in Phys. Rev. Applied 23, 034046.
- Islam et al. 2017: 4 dB corresponds to 20 km.
- Champion et al.: arXiv v1 numbers differ from the PRX values (per-native-gate vs full Clifford); the page uses PRX.
- Keppens et al.: the "comparable ~1e-4 thresholds" appear only in the abstract.
- Notes state "2d−1 delay interferometers" for time-bin X basis; Islam used 3 at d = 4. Not used on the page.
