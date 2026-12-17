"""Sweep v2: FastSteinerDecoder for every q (incl. q=2), independent seeds per point,
None (time-out) counted as failure, code version recorded. Resumable; split across workers."""
import json, sys, time, os, hashlib, zlib, numpy as np
import qudit_surface as qs
VER = hashlib.sha1(open("qudit_surface.py", "rb").read()).hexdigest()[:10]
OUT = "results3.jsonl"
PS = [0.005, 0.006, 0.007, 0.008, 0.009, 0.010, 0.011, 0.012]
SHOTS = {3: 20000, 5: 8000, 7: 3000, 9: 1000}
CHUNK = {3: 5000, 5: 1000, 7: 300, 9: 100}
def jobs():
    J = []
    for L in (3, 5, 7, 9):
        for q in (5,):
            for p in (PS if L <= 5 else PS[:6]):
                for c in range(SHOTS[L] // CHUNK[L]):
                    J.append((q, L, p, CHUNK[L], c))
    return J
def have():
    s = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            r = json.loads(l); s.add((r["q"], r["L"], r["p"], r["chunk"]))
    return s
if __name__ == "__main__":
    wid, nw, budget = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    dl = time.time() + budget
    done = have(); cache = {}
    for idx, (q, L, p, n, c) in enumerate(jobs()):
        if idx % nw != wid or (q, L, p, c) in done: continue
        if time.time() > dl: break
        if (q, L) not in cache: cache[(q, L)] = qs.Experiment(L, q)
        e = cache[(q, L)]; e.set_p(p); D = qs.Fast4VDecoder(e)
        seed = zlib.crc32(f"{q}-{L}-{p}-{c}".encode())
        det, lg = e.run(n, p, np.random.default_rng(seed))
        t = time.time(); fails = 0; nn = 0
        for d, l in zip(det, lg):
            v = D.decode_one(d); nn += 1
            if v is None or (l + v) % q: fails += 1
            if time.time() > dl + 45: break
        r = dict(q=q, L=L, p=p, chunk=c, shots=nn, fails=fails, rounds=L, ver=VER, secs=round(time.time() - t, 1))
        if nn == n: open(OUT, "a").write(json.dumps(r) + "\n")
        print(r, flush=True)
