import numpy as np
from qudit_surface import Experiment
for q in [2,3,5]:
  for L in [3,5,7]:
    e=Experiment(L,q); e.set_p(0.003)
    bad=0; tot=0; ex=None
    for a in range(1,q):
        det=(a*e.unit_det)%q; lg=(a*e.unit_log)%q
        corr=e.decode(det)
        f=np.nonzero((lg+corr)%q)[0]; bad+=len(f); tot+=len(lg)
        if len(f) and ex is None: ex=(a,f[0],e.faults[f[0]],np.nonzero(det[f[0]])[0],det[f[0]][np.nonzero(det[f[0]])[0]],lg[f[0]],corr[f[0]])
    print(q,L,"single-fault failures",bad,"/",tot, ex)
