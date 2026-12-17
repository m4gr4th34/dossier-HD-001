import numpy as np, time, sys
import qudit_surface as qs
for q,L,p,N in [(5,5,0.005,1500),(3,5,0.008,800)]:
    e=qs.Experiment(L,q); e.set_p(p)
    det,lg=e.run(N,p,np.random.default_rng(99))
    for name,Dc in [("fast",qs.FastSteinerDecoder(e)),("fast4",qs.Fast4Decoder(e)),("fast4v",qs.Fast4VDecoder(e))]:
        t=time.time(); c=np.array([-99 if v is None else v for v in (Dc.decode_one(d) for d in det)])
        print(q,L,p,name,np.count_nonzero((lg+c)%q),f"{(time.time()-t)/N*1000:.1f}ms",flush=True)
