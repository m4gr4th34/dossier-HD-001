import numpy as np, sys, time, collections
import qudit_surface as qs
from scipy.optimize import milp, LinearConstraint, Bounds
q,L,p,N,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
e=qs.Experiment(L,q); e.set_p(p); B=e.ndet
det,lg=e.run(N,p,np.random.default_rng(seed))
f=getattr(qs,sys.argv[6] if len(sys.argv)>6 else "FastSteinerDecoder")(e); m=qs.MILPDecoder(e)
# instrument: exact solution edges & cost; fast cost
def exact(D):
    m_=m; nz=np.nonzero(D)[0]; dist=e.dist
    near=np.min(dist[nz][:, :B+1],axis=0); lim=np.max(dist[nz,B])+1e-9
    kn=near<=lim; cols=np.array([c for c,(u,v) in enumerate(m.keys) if kn[u] and kn[v]]); rows=np.nonzero(kn[:B])[0]
    from scipy.sparse import hstack, identity, csr_matrix as csr
    A=m.A[rows][:,cols]; mc,r=len(cols),len(rows)
    c=np.concatenate([np.zeros(mc),m.w[cols],np.zeros(r)])
    Aeq=hstack([A,csr((r,mc)),-q*identity(r)]); beq=D[rows].astype(float)
    Afy=hstack([identity(mc),-(q-1)*identity(mc),csr((mc,r))])
    deg=np.asarray(np.abs(A).sum(axis=1)).ravel()
    res=milp(c,constraints=[LinearConstraint(Aeq,beq,beq),LinearConstraint(Afy,-np.inf,0)],integrality=np.ones(2*mc+r),
             bounds=Bounds(np.concatenate([np.zeros(2*mc),-np.ceil(deg)]),np.concatenate([np.full(mc,q-1),np.ones(mc),np.ceil(deg)])))
    fv=np.rint(res.x[:mc]).astype(int); used=[m.keys[cols[i]] for i in np.nonzero(fv)[0]]
    return int((-(fv@m.lpu[cols]))%q), res.fun, used
# fast cost: re-run its milp internals by monkeypatch
import scipy.optimize as so
cap={}
orig=qs.milp
def spy(c,*a,**k):
    r=orig(c,*a,**k); cap['cost']=r.fun; return r
qs.milp=spy
stats=collections.Counter(); t=time.time(); n=0; rows=[]
for s,D in enumerate(det):
    cap.clear(); cf=f.decode_one(D); fc=cap.get('cost',0.0)
    qs.milp=orig; cm,ec,used=exact(D); qs.milp=spy
    n+=1
    if cf!=cm:
        # components
        adj=collections.defaultdict(set)
        for u,v in used: adj[u].add(v); adj[v].add(u)
        seen=set(); comps=[]
        for u in adj:
            if u in seen: continue
            st=[u]; comp=set()
            while st:
                x=st.pop()
                if x in comp: continue
                comp.add(x); st.extend(adj[x])
            seen|=comp
            dd=[x for x in comp if x!=B and D[x]%q]
            comps.append((len(dd), B in comp, len(comp)))
        ff=(lg[s]+cf)%q!=0; mf=(lg[s]+cm)%q!=0
        rows.append((s,round(fc,2),round(ec,2),ff,mf,sorted(comps,reverse=True)[:3]))
    if time.time()-t>520: break
print("shots",n,"differ",len(rows))
for r in rows: print(r)
