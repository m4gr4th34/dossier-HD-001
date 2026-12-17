import numpy as np, time, sys
import qudit_surface as qs
q,L,p,N,seed,tl=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])
e=qs.Experiment(L,q); e.set_p(p)
det,lg=e.run(N,p,np.random.default_rng(seed))
ds={n:getattr(qs,n)(e) for n in ("FastSteinerDecoder","Fast4GDecoder","MILPDecoder")}
out={n:[] for n in ds}; t=time.time()
for d in det:
    for n,D in ds.items():
        v=D.decode_one(d); out[n].append(-99 if v is None else v)
    if time.time()-t>tl: break
n=len(out["MILPDecoder"])
fails={k:int(np.count_nonzero((lg[:n]+np.array(v))%q)) for k,v in out.items()}
print(f"q={q} L={L} p={p} seed={seed} shots={n} fails={fails}",flush=True)
