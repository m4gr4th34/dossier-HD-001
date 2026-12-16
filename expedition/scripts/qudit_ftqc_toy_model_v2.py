"""
TOY MODEL v2 -- NOT A PREDICTION.  (Dossier HD-001, chapter 1, claim M5.)
Revised after red-team round 1: continuous code distance (no odd-integer steps),
two explicit threshold assumptions, both transmon fits shown, no curve attributed
to an unpublished claim.

Question: how many physical devices does it take to store one logical BIT at a
target failure rate, qudit surface code vs qubit surface code, if the error per
qudit operation grows with d in a given way?

Assumptions (each a simplification, stated so it can be attacked):
 * Logical error per logical unit per round: pL = A (p/p_th)^((D+1)/2), A = 0.1.
   D is treated as continuous (the distance that would just meet the target).
 * Devices per logical unit: 2 D^2 (rotated surface code incl. ancillas).
   Each qudit counts as ONE device (favours qudits).
 * Storing B bits: qubits need B logical qubits, each failing with prob <= eps;
   qudits need B/log2 d logical qudits, each may fail with prob <= eps*log2 d.
   eps = 1e-12 per bit per round.
 * Threshold, two cases:
     'hashing' : p_th(d) = 1% * R(d), R(d) = Z_d shift-channel hashing bound / qubit
                 value (optimistic; code-capacity-style scaling).
     'flat'    : p_th(d) = 1% for all d (no threshold gain).
 * Error growth models p(d), with qubit error p2:
     flat       : p2                     (hypothetical: no growth)
     log        : p2 * log2 d
     linear     : p2 * (d-1)
     ion2q      : p2 * (d/2)^b, b fitted to Hrmo et al. 2023 two-qudit gate
                  infidelities d = 2..5 (0.4, 1.3, 3.0, 6.3 %)
     tr_native  : p2 * (d/2)^b, b fitted to Champion et al. native-gate RB
                  errors d = 3, 5, 8 (arXiv:2405.15857 v1: 0.29, 0.69, 1.05 %)
     tr_cliff   : p2 * (d/2)^b, b fitted to Champion et al. PRX 15, 021096 (2025)
                  full qudit Clifford infidelities d = 3, 5, 8 (1.5, 12.6, 43 %)
   The transmon fits have no d = 2 point; they are extrapolated to the qubit baseline.
"""
import math, json, sys
import numpy as np

A, EPS, PTH2 = 0.1, 1e-12, 0.01
DS = [3, 4, 5, 8, 16]

def H2(p):
    return 0.0 if p <= 0 or p >= 1 else -p*math.log2(p)-(1-p)*math.log2(1-p)

def hashing(d):
    lo, hi = 1e-9, (d-1)/d
    f = lambda p: 2*(H2(p)+p*math.log2(d-1)) - math.log2(d)
    for _ in range(200):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo

def pth(d, mode):
    return PTH2*hashing(d)/hashing(2) if mode == 'hashing' else PTH2

def units_per_bit(d, p, mode):
    t = pth(d, mode)
    if p >= t: return math.inf
    half = math.log(EPS*math.log2(d)/A)/math.log(p/t)      # (D+1)/2
    D = max(2*half - 1, 1.0)
    return 2*D*D/math.log2(d)

def fit(data):
    x = np.log(np.array(list(data.keys()), float)/2); y = np.log(np.array(list(data.values()), float))
    return float(np.polyfit(x, y, 1)[0])

FITS = {
    'ion2q':     fit({2: 0.004, 3: 0.013, 4: 0.030, 5: 0.063}),
    'tr_native': fit({3: 1-0.9971, 5: 1-0.9931, 8: 1-0.9895}),
    'tr_cliff':  fit({3: 1-0.985, 5: 1-0.874, 8: 1-0.57}),
}
def p_of(model, d, p2):
    if model == 'flat': return p2
    if model == 'log': return p2*math.log2(d)
    if model == 'linear': return p2*(d-1)
    return p2*(d/2)**FITS[model]

def breakeven_ratio(d, p2, mode):
    """Largest p(d)/p2 at which a d-level qudit still needs no more devices per bit."""
    base = units_per_bit(2, p2, mode)
    lo, hi = 1e-3, 1e4
    for _ in range(200):
        mid = math.sqrt(lo*hi)
        lo, hi = (mid, hi) if units_per_bit(d, p2*mid, mode) <= base else (lo, mid)
    return lo

if __name__ == '__main__':
    out = {'fits': FITS, 'table': {}, 'breakeven': {}}
    print("Fitted exponents b in p(d) = p2 (d/2)^b:", {k: round(v, 2) for k, v in FITS.items()})
    for mode in ['hashing', 'flat']:
        for p2 in [1e-3, 3e-3]:
            base = units_per_bit(2, p2, mode)
            key = f"{mode}|{p2:g}"; out['table'][key] = {}
            print(f"\n=== threshold {mode}, qubit error {p2:g}: devices per logical bit / qubit case ===")
            for m in ['flat', 'log', 'linear', 'ion2q', 'tr_native', 'tr_cliff']:
                row = {}
                for d in DS:
                    u = units_per_bit(d, p_of(m, d, p2), mode)
                    row[d] = None if u == math.inf else round(u/base, 3)
                out['table'][key][m] = row
                print(f"  {m:10s}", "  ".join(f"d={d}:{'fail' if v is None else f'{v:.2f}'}" for d, v in row.items()))
            be = {d: breakeven_ratio(d, p2, mode) for d in DS}
            out['breakeven'][key] = {d: {'ratio': round(r, 3), 'log2d': round(math.log2(d), 3),
                                         'beta': round(math.log(r)/math.log(d/2), 2)} for d, r in be.items()}
            print("  break-even: allowed p(d)/p2 =", {d: round(r, 2) for d, r in be.items()},
                  " vs log2 d =", {d: round(math.log2(d), 2) for d in DS})
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'qudit_ftqc_toy_model_v2.json', 'w'), indent=1)
