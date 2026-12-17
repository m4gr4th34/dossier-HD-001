import numpy as np
from qudit_surface import Experiment
rng=np.random.default_rng(0)
for q in [2,3,5]:
  L=7; e=Experiment(L,q); e.set_p(0.003)
  nf=len(e.faults); N=20000
  for k in [2,3]:
    idx=rng.integers(0,nf,(N,k)); vals=rng.integers(1,q,(N,k))
    det=np.zeros((N,e.ndet),dtype=np.int64); lg=np.zeros(N,dtype=np.int64)
    for j in range(k):
        det=(det+vals[:,j,None]*e.unit_det[idx[:,j]])%q; lg=(lg+vals[:,j]*e.unit_log[idx[:,j]])%q
    corr=e.decode(det); f=np.nonzero((lg+corr)%q)[0]
    print(q,k,"faults: failure frac",len(f)/N)
    if len(f) and q>2 and k==2:
        s=f[0]; print("  example",[e.faults[i] for i in idx[s]],vals[s], [ (np.nonzero(e.unit_det[i])[0].tolist(), e.unit_det[i][np.nonzero(e.unit_det[i])[0]].tolist(), int(e.unit_log[i])) for i in idx[s]], "lg",lg[s],"corr",corr[s])
