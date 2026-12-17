"""Gate-error tolerance at distance 9 (claim S5).
Five-level failure per run at distance 9 is fitted as f(p) = A p^b (Poisson maximum
likelihood over p = 0.005-0.009). The tolerance is p*/p_ref, where f(p*)/log2(5) equals the
qubit failure per bit at p_ref = 0.005 (qubits store 1 bit). Uncertainty: parametric
bootstrap of every count (five-level points and the qubit reference), 2000 resamples."""
import json, collections, math, numpy as np
from scipy.optimize import minimize
A = collections.defaultdict(lambda: [0, 0]); seen = set()
for f in ("results2.jsonl", "results3.jsonl", "results5.jsonl"):
    for r in map(json.loads, open(f)):
        if r["L"] != 9: continue
        if f == "results2.jsonl" and r["q"] != 2: continue
        if f == "results3.jsonl" and r["q"] != 5: continue
        k = (f, r["q"], r["p"], r["chunk"])
        if k in seen: continue
        seen.add(k); A[(r["q"], r["p"])][0] += r["fails"]; A[(r["q"], r["p"])][1] += r["shots"]
PS = [0.005, 0.006, 0.007, 0.008, 0.009]
five = [(p, *A[(5, p)]) for p in PS]
qref = A[(2, 0.005)]
def fit(pts):
    x = np.log([p for p, _, _ in pts]); k = np.array([a for _, a, _ in pts], float); n = np.array([s for _, _, s in pts], float)
    def nll(t):
        lam = n * np.exp(t[0] + t[1] * x); return float(np.sum(lam - k * np.log(lam + 1e-300)))
    r = minimize(nll, [math.log(0.01) - 4 * math.log(0.007), 4.0], method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 4000})
    return r.x
def tol(pts, kq, nq):
    a, b = fit(pts); target = (kq / nq) * math.log2(5)
    pstar = math.exp((math.log(target) - a) / b)
    return pstar / 0.005, a, b
T, a, b = tol(five, *qref)
rng = np.random.default_rng(0); bs = []
for _ in range(2000):
    pts = [(p, rng.binomial(n, max(k, 0.5) / n if k == 0 else k / n), n) for p, k, n in five]
    kq = rng.binomial(qref[1], qref[0] / qref[1]); bs.append(tol(pts, kq, qref[1])[0])
lo, hi = np.percentile(bs, [2.5, 97.5])
out = dict(five_level={str(p): [k, n] for p, k, n in five}, qubit_ref=qref, slope=b, tolerance=T, ci95=[lo, hi],
           qubit_per_bit=qref[0] / qref[1], five_per_bit_at_0p007=A[(5, 0.007)][0] / A[(5, 0.007)][1] / math.log2(5))
print(json.dumps(out, indent=1)); json.dump(out, open("tolerance.json", "w"), indent=1)
