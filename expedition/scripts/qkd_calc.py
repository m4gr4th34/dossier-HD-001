"""Arithmetic for the QKD subtopic of the HD-encoding dossier.
All models are simple, stated, and asymptotic unless noted."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar

log2 = np.log2
def h(p):
    p = np.clip(p, 1e-15, 1-1e-15)
    return -p*log2(p)-(1-p)*log2(1-p)
def hd(e, d):  # d-ary entropy of symbol error e spread uniformly over d-1 wrong symbols
    return h(e) + e*log2(d-1) if e > 0 else 0.0

print("=== 1. Per-mode bounds ===")
for dB in [2.2, 4, 10, 20, 22, 34, 42.5, 55.1]:
    eta = 10**(-dB/10)
    plob = -log2(1-eta); tgw = log2((1+eta)/(1-eta))
    print(f"{dB:5.1f} dB eta={eta:.3e} PLOB={plob:.3e} TGW={tgw:.3e} bits/mode")

print("\n=== 2. Thresholds (asymptotic, one-way PP), two-basis r=log2 d - 2 h_d(Q) ===")
def r2b(Q, d): return log2(d) - 2*hd(Q, d)
for d in [2,3,4,5,7,8,11,16,32,64,256,1024]:
    Qt = brentq(lambda Q: r2b(Q, d), 1e-6, 0.999*(1-1/d))
    print(f"d={d:5d} 2-basis threshold Q={100*Qt:6.2f}%  r(Q=0)={log2(d):.2f}  r(Q=5%)={r2b(0.05,d):.3f} r(Q=10%)={r2b(0.10,d) if Qt>0.1 else float('nan'):.3f}")

# (d+1)-basis Sheridan-Scarani I_E formula (d prime)
def IE_full(Q, d):
    a = 1 - (d+1)/d*Q
    return -(a)*(log2(1-Q-Q/d)-log2(1-Q)) - (Q/d)*(log2(Q/(d*d-d))-log2(1-Q)) - Q*log2(1/d)
def rfull(Q, d): return log2(d) - hd(Q, d) - IE_full(Q, d)
for d in [2,3,5,7,11]:
    Qt = brentq(lambda Q: rfull(Q, d), 1e-4, 0.5)
    print(f"d={d:3d} (d+1)-basis threshold Q={100*Qt:6.2f}%")

print("\n=== 2b. Finite-key (Sheridan-Scarani 2010 form, Q=3%, eps=1e-10, EC at Shannon limit) ===")
def rN(n, d, Q, eps=1e-10):
    return log2(d) - 2*hd(Q, d) - (1/n)*log2(2/eps) - (2/n)*log2(1/eps) - (2*log2(d)+3)*np.sqrt(log2(2/eps)/n)
for d in [2,4,16]:
    nmin = brentq(lambda ln: rN(10**ln, d, 0.03), 1, 15)
    print(f"d={d:3d}: r_inf={r2b(0.03,d):.3f}; n=1e6 r={rN(1e6,d,0.03):.3f}; n=1e8 r={rN(1e8,d,0.03):.3f}; min n for r>0 ~1e{nmin:.2f}; finite/asym at 1e6 = {rN(1e6,d,0.03)/r2b(0.03,d):.2f}")

print("\n=== 3. Normalising published results ===")
rows = [
 # name, Mbps, clock_symbols(Hz), bins per symbol, loss dB, modes(spatial)
 ("Islam17 d4 time-bin 4dB", 26.2e6, 625e6, 4, 4.0, 1),
 ("Islam17 d4 time-bin 10dB (paired by dosSantos table)", 7.71e6, 625e6, 4, 10.0, 1),
 ("Li23 pol qubit 10km", 115.8e6, 2.5e9, 1, 2.2, 1),
 ("Li23 pol qubit 50km", 22.2e6, 2.5e9, 1, 9.5, 1),
 ("Li23 pol qubit 101km", 2.6e6, 2.5e9, 1, 19.6, 1),
 ("Grunenfelder23 time-bin qubit 10km", 64e6, 2.5e9, 2, 1.58, 1),  # 2.5 GHz state rate, 100ps bins + 100ps gap
 ("Grunenfelder23 time-bin qubit 102km", 3.0e6, 2.5e9, 2, 16.34, 1),
 ("DaLio21 d4 path MCF 2km", 6.308e6, 595e6, 1, 5.8, 4),
 ("Zahidy24 d4 core+time 52km", 51.5e3, 487e6, 2, 22.0, 2),
 ("dosSantos26 d4 core-mode 10dB (finite)", 12.4e3, 2e6, 1, 10.0, 4),
 ("Zhou26 DML d4 time-phase 200km", 4.33e3, 312.5e6, 4, 34.0, 1),
 ("Zhou26 DML d4 time-phase 250km", 422.68, 312.5e6, 4, 42.5, 1),
 ("Zhong15 energy-time 20km (CW SPDC)", 2.7e6, np.nan, np.nan, np.nan, 1),
]
for n, R, f, bins, dB, sm in rows:
    if np.isnan(f):
        print(f"{n}: {R/1e6:.2f} Mbps, 6.9 bits/coincidence -> coincidences/s ~ {R/6.9:.3e}")
        continue
    per_sym = R/f; per_mode = per_sym/(bins*sm); eta = 10**(-dB/10)
    print(f"{n}: {R:.3e} b/s; {per_sym:.2e} b/symbol; {per_mode:.2e} b/(time-bin x spatial mode); PLOB/mode={-log2(1-eta):.2e}; fraction of PLOB={per_mode/(-log2(1-eta)):.2e}")

print("\n=== 3b. Same-axis comparison at ~10 dB (from dos Santos Table III), per spatial-mode-pulse ===")
li10 = 8.9e-3  # bits/pulse, 1 core, polarization, finite
ds = 6.19e-3   # bits/pulse over 4 cores
print(f"dosSantos 4D over 4 cores: {ds:.2e}/pulse total = {ds/4:.2e} per core-pulse; with 4 detectors -> {ds/4:.2e} per detector-pulse")
print(f"4 x parallel polarization BB84 (Li-class): {4*li10:.2e}/pulse-slot total; ratio parallel/HD = {4*li10/ds:.1f}x; with 4x4=16 passive detectors -> {4*li10/16:.2e} per detector-pulse; with 4x2=8 (active basis) -> {4*li10/8:.2e}")
print(f"Single-core qubit alone vs 4-core HD: {li10/ds:.2f}x")
print(f"Zahidy 22dB per symbol {51.5e3/487e6:.2e}; Li scaled from 19.6 dB to 22 dB (linear in eta): {2.6e6/2.5e9*10**(-(22-19.6)/10):.2e}")

print("\n=== 4. Head-to-head model: decoy BB84 (asymptotic, ideal decoy), weak coherent pulses ===")
# Resources: bin rate B (jitter-limited slots/s), channel*detector transmittance eta,
# misalignment e_d, dark count prob per bin pd, detectors with dead time tau (nonparalyzable), N_det.
def key_per_frame(eta, d, ed, pd, mu):
    Y0 = d*pd                       # dark count anywhere in frame
    Y1 = eta + Y0
    e1 = (ed*eta + Y0*(d-1)/d)/Y1
    Qmu = 1-np.exp(-eta*mu) + Y0
    Emu = (ed*(1-np.exp(-eta*mu)) + Y0*(d-1)/d)/Qmu
    Q1 = mu*np.exp(-mu)*Y1
    k = Q1*(log2(d) - hd(e1, d)) - 1.1*Qmu*hd(Emu, d)
    return max(k, 0.0), Qmu
def best(eta, d, ed, pd, frame_rate, Ndet, tau):
    def neg(mu):
        k, Qm = key_per_frame(eta, d, ed, pd, mu)
        lam = frame_rate*Qm/Ndet               # detections per detector per s
        sat = 1/(1+lam*tau)                    # nonparalyzable dead-time throughput factor
        return -(k*frame_rate*sat)
    res = minimize_scalar(neg, bounds=(1e-3, 1.5), method='bounded')
    k, Qm = key_per_frame(eta, d, ed, pd, res.x)
    return -res.fun, res.x, frame_rate*Qm  # key/s, mu, offered detection rate
B = 2.5e9; ed = 0.01; pd = 1e-8  # per-bin dark prob (~25 Hz at 2.5 GHz)
scen = [("no dead time", 0.0), ("single-pixel SNSPD tau=20ns", 20e-9), ("8-pixel SNSPD tau_eff=0.7ns(Li23 fit)", 0.7e-9)]
for label, tau in scen:
    print(f"-- {label}; B=2.5 GHz bins; detectors as listed")
    for dB in [2, 10, 20, 40]:
        eta = 10**(-dB/10)
        qpol, _, _ = best(eta, 2, ed, pd, B, 2, tau)          # polarization/phase qubit: 1 bin per symbol, 2 Z detectors
        qtb, _, _ = best(eta, 2, ed, pd, B/2, 1, tau)         # time-bin qubit: 2 bins/frame, 1 timing detector for Z
        out = f"{dB:3d} dB: pol-qubit {qpol:.3e}  tb-qubit {qtb:.3e}"
        for d in [4, 16, 64]:
            k, mu, D = best(eta, d, ed, pd, B/d, 1, tau)      # d-bin time frame, 1 timing detector for Z
            out += f" | tb-d{d} {k:.3e} ({k/qpol:.2f}x pol, {k/qtb:.2f}x tb)"
        print(out)

print("\n=== 4b. Fixed detector budget: d=4, detectors=4 each single-pixel tau=20ns, B=2.5 GHz ===")
for dB in [2, 4, 10, 20]:
    eta = 10**(-dB/10)
    hd4, _, _ = best(eta, 4, ed, pd, B/4, 4, 20e-9)     # Islam-like: 4 detectors behind 1:4 splitter for time basis
    pol2x, _, _ = best(eta, 2, ed, pd, B, 4, 20e-9)     # one polarization qubit channel with 4 detectors (2 per basis -> treat as 4 sharing load)
    print(f"{dB} dB: HD d4 time-bin {hd4:.3e} b/s vs pol-qubit {pol2x:.3e} b/s -> HD/qubit {hd4/pol2x:.2f}")

print("\n=== 4c. Spatial: 4 cores, each 2.5 GHz. HD core-mode d=4 (4 det) vs 4x parallel qubit (8 det) vs 2x parallel qubit (4 det) ===")
for tau in [0, 20e-9]:
    for dB in [2, 10, 20]:
        eta = 10**(-dB/10)
        hdc, _, _ = best(eta, 4, ed, pd, B, 4, tau)
        par4 = 4*best(eta, 2, ed, pd, B, 2, tau)[0]
        par2 = 2*best(eta, 2, ed, pd, B, 2, tau)[0]
        print(f"tau={tau*1e9:.0f}ns {dB} dB: HD-core {hdc:.3e}  4xqubit {par4:.3e} ({par4/hdc:.2f}x)  2xqubit(same 4 det) {par2:.3e} ({par2/hdc:.2f}x)")

print("\n=== 4d. Analytic ratios, zero error, unsaturated, one photon per frame ===")
for d in [2,4,8,16,64,1024]:
    print(f"d={d}: per-bin key vs polarization qubit = log2 d / d = {log2(d)/d:.3f}; vs time-bin qubit = 2 log2 d/d = {2*log2(d)/d:.3f}; per-detection = {log2(d):.0f}x")

print("\n=== 5. Photon-starved energy-time: per-coincidence information vs frame size (Zhong15-like) ===")
# CW SPDC, pair probability per bin p=3e-4 (Zhong: 0.03%/bin, 80 ps bins). Frame N bins. bits per frame log2 N but frames/s = 1/(N*80ps).
p = 3e-4; tb = 80e-12; etaA = etaB = 10**(-3/10)*0.9
for N in [2, 16, 64, 256, 1024, 4096]:
    pairs_per_frame = p*N
    coinc_per_s = (1/(N*tb))*(1-np.exp(-pairs_per_frame))*etaA*etaB
    print(f"N={N:5d}: frames/s={1/(N*tb):.2e}, P(pair in frame)={1-np.exp(-pairs_per_frame):.3f}, coinc/s={coinc_per_s:.2e}, ideal bits/coinc={log2(N):.0f}, ideal raw b/s={coinc_per_s*log2(N):.2e}")
print("  (qubit time-bin analogue N=2 throws away timing info: same pair flux, 1 bit/coinc)")

print("\n=== 6. Isotropic-noise entanglement thresholds ===")
for d in [2,3,4,5,7,10,20,40,80]:
    # rho = p|phi_d><phi_d| + (1-p) I/d^2 ; entangled iff p > 1/(d+1) -> tolerable noise fraction 1-1/(d+1)
    pc = 1/(d+1)
    # entanglement of formation lower bound unused; report max ebits log2 d
    print(f"d={d}: tolerable white-noise weight (isotropic model) = {1-pc:.3f}; max ebits/pair = {log2(d):.2f}")
