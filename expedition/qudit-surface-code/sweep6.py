"""Sweep v6: distance 11. Five-level (q=5) at p = 0.008, 0.009, 0.010 (and distance 9 at 0.010) with Fast4VDecoder(local_edges=3),
plus five-level distance 9 at p = 0.009 (more runs, same decoder) and a qubit control at distance 11
(FastSteinerDecoder, which for q=2 is pairing). local_edges=3 (groups whose members lie within three
of the costliest single steps) instead of 4: it chose identically to the default on 240 distance-9 runs
(p = 0.008, 0.009) and keeps distance-11 decoding within memory and time; groups the default decoder
actually selected at distances 9 and 11 spanned at most 3 steps. Chunk indices from 2000 (independent
seeds). Resumable; split across workers."""
import json, sys, time, os, hashlib, zlib, numpy as np
import qudit_surface as qs
VER = hashlib.sha1(open("qudit_surface.py", "rb").read()).hexdigest()[:10]
OUT = "results6.jsonl"
PLAN = [(2, 11, 0.006, 6000, 1000), (2, 11, 0.007, 6000, 1000), (2, 11, 0.008, 6000, 1000),
        (5, 11, 0.008, 1000, 50), (5, 11, 0.009, 2000, 50), (5, 9, 0.009, 1000, 100),
        (5, 11, 0.010, 1000, 50), (5, 9, 0.010, 400, 100)]
def jobs():
    J = []
    for q, L, p, n, ch in PLAN:
        for c in range(n // ch): J.append((q, L, p, ch, 2000 + c))
    two = [j for j in J if j[0] == 2]; five = [j for j in J if j[0] == 5]
    five.sort(key=lambda j: (j[4], j[1], j[2]))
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
        if (q, L) not in cache: cache = {(q, L): qs.Experiment(L, q)}
        e = cache[(q, L)]; e.set_p(p)
        D = qs.FastSteinerDecoder(e) if q == 2 else qs.Fast4VDecoder(e, local_edges=3)
        det, lg = e.run(n, p, np.random.default_rng(zlib.crc32(f"{q}-{L}-{p}-{c}".encode())))
        t = time.time(); fails = 0; nn = 0
        for d, l in zip(det, lg):
            v = D.decode_one(d); nn += 1
            if v is None or (l + v) % q: fails += 1
        r = dict(q=q, L=L, p=p, chunk=c, shots=nn, fails=fails, rounds=L, ver=VER,
                 decoder=type(D).__name__ + ("(local_edges=3)" if q != 2 else ""), secs=round(time.time() - t, 1))
        open(OUT, "a").write(json.dumps(r) + "\n"); print(r, flush=True)
