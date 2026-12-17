import json, math, collections, numpy as np
rng=np.random.default_rng(0)
A=collections.defaultdict(lambda:[0,0])
for f,qs_ in [('results2.jsonl',(2,3)),('results3.jsonl',(5,)),('results5.jsonl',(2,5)),('results6.jsonl',(2,5))]:
    seen=set()
    for r in map(json.loads,open(f)):
        k=(r['q'],r['L'],r['p'],r['chunk'])
        if r['q'] not in qs_ or k in seen: continue
        seen.add(k); A[(r['q'],r['L'],r['p'])][0]+=r['fails']; A[(r['q'],r['L'],r['p'])][1]+=r['shots']
PS=[0.005,0.006,0.007,0.008,0.009,0.010,0.011,0.012]
def cross(P,q,La,Lb):
    r=[(p,math.log((P[(q,Lb,p)]+1e-4)/(P[(q,La,p)]+1e-4))) for p in PS if (q,La,p) in P and (q,Lb,p) in P]
    for (p1,y1),(p2,y2) in zip(r,r[1:]):
        if y1<0<=y2: return p1+(0-y1)*(p2-p1)/(y2-y1)
    return None
P0={k:v[0]/v[1] for k,v in A.items()}
res={}
for q in (2,3,5):
    for La,Lb in [(3,5),(5,7),(7,9),(3,9),(9,11),(3,11)]:
        bs=[]
        for _ in range(2000):
            P={k:rng.binomial(v[1],P0[k])/v[1] for k,v in A.items() if k[0]==q}
            bs.append(cross(P,q,La,Lb))
        got=[b for b in bs if b is not None]
        lo,hi=(np.percentile(got,[2.5,97.5]) if len(got)>50 else (None,None))
        c0=cross(P0,q,La,Lb); res[(q,La,Lb)]=(c0,lo,hi,len(got)/len(bs))
        print(f"q={q} L{La}/L{Lb}: {('%.4f'%c0) if c0 else 'none'}  95%: {('%.4f-%.4f'%(lo,hi)) if lo else 'n/a'}  (crossing found in {100*len(got)/len(bs):.0f}% of resamples)")
for k in [(5,3,0.008),(5,9,0.008),(2,3,0.008),(2,9,0.008),(2,9,0.005),(3,9,0.005),(5,9,0.005),(5,9,0.007),(5,9,0.006),(3,9,0.006),(2,9,0.006),(5,9,0.009),(5,7,0.005),(5,5,0.008),(5,7,0.008)]:
    f,n=A[k]; print(k,f,'/',n,f'{100*f/n:.2f}%')
json.dump({f"{k[0]}|{k[1]}|{k[2]}":v for k,v in A.items()},open('final_table.json','w'),indent=1)
json.dump({f"{k[0]}|{k[1]}|{k[2]}":v for k,v in res.items()},open('crossings.json','w'),indent=1)
