"""
TOY MODEL -- NOT A PREDICTION.
Compare qubit vs Z_d qudit surface codes on: physical units per logical BIT
needed to reach a target failure probability, under different assumptions
for how physical error per operation grows with d.

Assumptions (all simplifications, stated so they can be attacked):
 * Logical error per logical unit per round: pL = A * (p/p_th(d))^((D+1)/2), A=0.1.
 * Physical units per logical unit: 2*D^2 (rotated surface code incl. ancillas).
 * p_th(d) = p_th(2) * R(d), where R(d) is the ratio of the Z_d bit-flip hashing
   bound to the qubit one (optimistic: real decoders sit below hashing; Anwar et al.
   2014 and Duclos-Cianci & Poulin 2013 show thresholds rising with d roughly along
   this trend for code-capacity / uniform-shift noise). p_th(2) = 1% (circuit level).
   Circuit-level qudit thresholds have NOT been established for d>2 at large distance.
 * Fair comparison: store B logical bits. Qubits: B logical qubits, each must fail
   with prob <= eps. Qudits: B/log2(d) logical qudits, each may fail with
   prob <= eps*log2(d). Target eps = 1e-12 per bit per round.
 * Noise models for p(d) (error per qudit-operation, total over all error types):
     flat      : p(d) = p2                                 (Innsbruck ERC claim)
     log       : p(d) = p2 * log2(d)                       (break-even-ish benchmark)
     linear    : p(d) = p2 * (d-1)
     hrmo_fit  : power law fitted to Hrmo et al. 2023 two-qudit gate errors d=2..5
     champion  : power law fitted to Champion et al. PRX 2025 transmon native
                 displacement-gate errors d=3,5,8
"""
import math
import numpy as np

def H2(p):
    return 0.0 if p in (0, 1) else -p*math.log2(p)-(1-p)*math.log2(1-p)

def hashing_bitflip(d):
    # Independent X-type and Z-type Z_d shift channels, each: with prob p one of
    # d-1 nontrivial shifts uniformly (Anwar et al. 2014 noise model).
    # Quantum hashing rate = log2 d - 2*[H2(p) + p*log2(d-1)]; bound where it hits 0.
    # d=2 gives the familiar 11.0% (Anwar et al. quote 11.0028%).
    lo, hi = 1e-9, (d-1)/d
    f = lambda p: 2*(H2(p) + p*math.log2(d-1)) - math.log2(d)
    for _ in range(200):
        mid = (lo+hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return lo

# --- fit power laws to measured data -------------------------------------
hrmo = {2: 1-0.996, 3: 1-0.987, 4: 1-0.970, 5: 1-0.937}   # Hrmo et al. Nat Commun 2023
champ = {3: 1-0.9971, 5: 1-0.9931, 8: 1-0.9895}           # Champion et al. PRX 2025
def fit_power(data):
    x = np.log(np.array(list(data.keys()), float))
    y = np.log(np.array(list(data.values()), float))
    b, a = np.polyfit(x, y, 1)
    return b, math.exp(a)
b_h, a_h = fit_power(hrmo)
b_c, a_c = fit_power(champ)

def p_of_d(model, d, p2):
    if model == 'flat': return p2
    if model == 'log': return p2*math.log2(d)
    if model == 'linear': return p2*(d-1)
    if model == 'hrmo_fit': return p2*(d/2)**b_h
    if model == 'champion': return p2*(d/2)**b_c
    raise ValueError

def units_per_bit(d, p, pth2=0.01, A=0.1, eps=1e-12):
    pth = pth2*hashing_bitflip(d)/hashing_bitflip(2)
    if p >= pth: return math.inf, None, pth
    target = eps*math.log2(d)
    D = 3
    while A*(p/pth)**((D+1)/2) > target:
        D += 2
        if D > 999: return math.inf, None, pth
    return 2*D*D/math.log2(d), D, pth

if __name__ == '__main__':
    print("Hashing-bound (Z_d shift channel) and threshold ratio vs qubit:")
    for d in [2,3,4,5,7,8,16]:
        print(f"  d={d:2d} hashing={hashing_bitflip(d):.4f} ratio={hashing_bitflip(d)/hashing_bitflip(2):.2f}")
    print(f"\nPower-law fits: Hrmo two-qudit err ~ d^{b_h:.2f};  Champion native gate err ~ d^{b_c:.2f}")
    for p2 in [1e-3, 3e-3]:
        print(f"\n=== qubit physical error p2 = {p2:g}, qubit p_th = 1%, eps=1e-12/bit/round ===")
        base,_,_ = units_per_bit(2, p2)
        print(f"{'model':10s} " + " ".join(f"d={d:<9d}" for d in [2,3,4,5,8,16]))
        for m in ['flat','log','linear','hrmo_fit','champion']:
            row=[]
            for d in [2,3,4,5,8,16]:
                u,D,_ = units_per_bit(d, p_of_d(m,d,p2))
                row.append("  fail    " if u==math.inf else f"{u/base:5.2f}(D{D:<2d})")
            print(f"{m:10s} " + " ".join(row))
        print("(entries = physical units per logical bit, relative to qubits; <1 means qudit wins)")
    # Break-even exponent: for p(d)=p2*(d/2)^beta, find beta at which d=4 or 8 ties qubit
    print("\nBreak-even growth exponent beta (p(d)=p2*(d/2)^beta) where qudit ties qubit:")
    for p2 in [1e-3, 3e-3]:
        base,_,_ = units_per_bit(2, p2)
        for d in [3,4,8]:
            betas = np.linspace(0,4,401)
            be = None
            for b in betas:
                u,_,_ = units_per_bit(d, p2*(d/2)**b)
                if u > base: be=b; break
            print(f"  p2={p2:g} d={d}: qudit stops winning at beta~{be}")

    # ---- Sensitivity: NO threshold gain with d (circuit-level qudit thresholds unknown;
    # Keppens et al. 2025 report "comparable" ~1e-4 pseudo-thresholds for d=2,3,5).
    print("\nSENSITIVITY: threshold ratio forced to 1 (no threshold gain with d), p2=1e-3")
    def units_flat_th(d,p,pth2=0.01,A=0.1,eps=1e-12):
        if p>=pth2: return math.inf,None
        D=3
        while A*(p/pth2)**((D+1)/2) > eps*math.log2(d):
            D+=2
            if D>999: return math.inf,None
        return 2*D*D/math.log2(d),D
    base,_ = units_flat_th(2,1e-3)
    for m in ['flat','log','linear','champion']:
        row=[]
        for d in [3,4,8]:
            u,D = units_flat_th(d,p_of_d(m,d,1e-3))
            row.append("fail" if u==math.inf else f"d={d}:{u/base:.2f}(D{D})")
        print(f"  {m:9s} "+"  ".join(row))
