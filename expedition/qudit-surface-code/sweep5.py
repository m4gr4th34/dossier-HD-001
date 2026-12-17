"""Sweep v5: extra distance-9 runs to resolve the gate-error tolerance (claim S5).
Qubit (q=2, FastSteinerDecoder, which for q=2 is pairing) at p=0.005, 0.006;
five-level (q=5, Fast4VDecoder) at p=0.006, 0.007, 0.008.
Seeds crc32 of q-L-p-chunk with chunk indices disjoint from sweeps v2/v3 (start at 1000),
so these runs are independent of earlier ones. Resumable; split across workers."""
import json, sys, time, os, hashlib, zlib, numpy as np
import qudit_surface as qs
VER = hashlib.sha1(open("qudit_surface.py", "rb").read()).hexdigest()[:10]
OUT = "results5.jsonl"
PLAN = [(2, 0.005, 30000), (2, 0.006, 30000), (5, 0.007, 2000), (5, 0.006, 2000), (5, 0.008, 2000)]
def jobs():
    J = []
    for q, p, n in PLAN:
        ch = 1000 if q == 2 else 100
        for c in range(n // ch): J.append((q, 9, p, ch, 1000 + c))
    # interleave five-level chunks so every point grows together
    two = [j for j in J if j[0] == 2]; five = [j for j in J if j[0] == 5]
    five.sort(key=lambda j: (j[4], j[2]))
    return two + five
def have():
    s = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l); s.add((r["q"], r["L"], r["p"], r["chunk"]))
    return s
if __name__ == "__main__":
    wid, nw, budget = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    dl = time.time() + budget; done = have(); cache = {}
    for idx, (q, L, p, n, c) in enumerate(jobs()):
        if idx % nw != wid or (q, L, p, c) in done: continue
        if time.time() > dl: break
        if (q, L) not in cache: cache[(q, L)] = qs.Experiment(L, q)
        e = cache[(q, L)]; e.set_p(p)
        D = qs.FastSteinerDecoder(e) if q == 2 else qs.Fast4VDecoder(e)
        det, lg = e.run(n, p, np.random.default_rng(zlib.crc32(f"{q}-{L}-{p}-{c}".encode())))
        t = time.time(); fails = 0; nn = 0
        for d, l in zip(det, lg):
            v = D.decode_one(d); nn += 1
            if v is None or (l + v) % q: fails += 1
        r = dict(q=q, L=L, p=p, chunk=c, shots=nn, fails=fails, rounds=L, ver=VER,
                 decoder=type(D).__name__, secs=round(time.time() - t, 1))
        open(OUT, "a").write(json.dumps(r) + "\n"); print(r, flush=True)
