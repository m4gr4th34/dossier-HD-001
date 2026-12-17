import numpy as np, time, sys
import qudit_surface as qs
q,L,p,N,dec,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6])
e=qs.Experiment(L,q); e.set_p(p)
det,lg=e.run(N,p,np.random.default_rng(seed))
f=getattr(qs,dec)(e); m=qs.MILPDecoder(e)
t=time.time(); cf=[];cm=[]
for d in det:
    cf.append(f.decode_one(d)); cm.append(m.decode_one(d))
    if time.time()-t>500: break
n=len(cm); cf=np.array([-99 if v is None else v for v in cf]); cm=np.array([-99 if v is None else v for v in cm])
print(f"q={q} L={L} p={p} {dec} seed={seed}: shots {n}, fast fails {np.count_nonzero((lg[:n]+cf)%q)}, exact fails {np.count_nonzero((lg[:n]+cm)%q)}, decisions differ {np.count_nonzero(cf!=cm)}",flush=True)
