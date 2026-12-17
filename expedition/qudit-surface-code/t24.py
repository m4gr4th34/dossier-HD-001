import numpy as np, collections
import qudit_surface as qs
exec(open('t23.py').read().split("# fast cost")[0].replace("q,L,p,N,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])","q,L,p,N,seed=3,7,0.008,400,7").replace("f=getattr(qs,sys.argv[6] if len(sys.argv)>6 else \"FastSteinerDecoder\")(e)","f=qs.Fast4GDecoder(e)"))
D=det[140]; cm,ec,used=exact(D)
adj=collections.defaultdict(set)
for u,v in used: adj[u].add(v); adj[v].add(u)
seen=set(); nz=list(np.nonzero(D)[0])
for u in list(adj):
    if u in seen: continue
    st=[u]; comp=set()
    while st:
        x=st.pop()
        if x in comp: continue
        comp.add(x); st.extend(adj[x])
    seen|=comp
    dd=[x for x in comp if x!=B and D[x]%q]
    print("comp defects",dd,"charges",[int(D[x]%q) for x in dd],"bnd",B in comp,"nodes",len(comp))
    if len(dd)==4:
        idx=[nz.index(x) for x in dd]
        print("  pairwise dist", np.round(e.dist[np.ix_(dd,dd)],2), "cap",f.cap, "dB",np.round(e.dist[dd,B],2))
        ecost=sum(e.matching_weight[k] if k in e.matching_weight else 0 for k in [])
print("----")
W={}
for u,v in used: W[(u,v)]=m.w[m.keys.index((u,v))]
adj=collections.defaultdict(set)
for u,v in used:
    if u!=B and v!=B: adj[u].add(v); adj[v].add(u)
    else: adj[u if v==B else v].add('B')
seen=set(); tot=0
for u in list(adj):
    if u=='B' or u in seen: continue
    st=[u]; comp=set()
    while st:
        x=st.pop()
        if x in comp or x=='B': continue
        comp.add(x); st.extend(adj[x])
    seen|=comp
    ce=sum(w for (a,b),w in W.items() if a in comp or b in comp)
    dd=[x for x in comp if D[x]%q]
    bnd=any('B' in adj[x] for x in comp)
    # fast-estimate
    if len(dd)==1: est=e.dist[dd[0],B]
    elif len(dd)==2 and not bnd: est=e.dist[dd[0],dd[1]]
    else:
        t=sum(e.dist[x,:B+1] for x in dd)+(e.dist[:B+1,B] if bnd else 0); est=t.min()
    tot+=ce
    print(len(dd),"bnd" if bnd else "   ",[int(D[x]%q) for x in dd],"nodes",len(comp),"exact %.2f  one-junction %.2f"%(ce,est))
print("total",tot,ec)
