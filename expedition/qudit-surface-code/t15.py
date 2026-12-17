import numpy as np, time
import qudit_surface as qs
for q,L,p,N in [(2,5,0.006,600),(3,3,0.009,2000),(5,3,0.006,2000),(3,5,0.009,300),(3,7,0.006,100)]:
    e=qs.Experiment(L,q); e.set_p(p)
    rng=np.random.default_rng(7); det,lg=e.run(N,p,rng)
    out={}
    for name,Dc in [("steiner",qs.SteinerDecoder(e)),("milp",qs.MILPDecoder(e))]:
        t=time.time(); c=np.array([(-99 if v is None else v) for v in (Dc.decode_one(d) for d in det)])
        out[name]=c
        print(q,L,p,name,"fails",np.count_nonzero((lg+c)%q),"none",np.count_nonzero(c==-99),f"{(time.time()-t)/N*1000:.1f}ms",getattr(Dc,'stats',''),flush=True)
    m=qs.matching_fails=np.count_nonzero((lg+e.decode(det))%q); print("   iterated-matching fails",m, " steiner/milp disagree",np.count_nonzero(out['steiner']!=out['milp']))
