import json, math, collections
A=collections.defaultdict(lambda:[0,0])
for f,qs_ in [('results2.jsonl',(2,3)),('results3.jsonl',(5,))]:
    for r in map(json.loads,open(f)):
        if r['q'] in qs_ and r['L'] in (3,5,7,9):
            k=(r['q'],r['L'],r['p']); A[k][0]+=r['fails']; A[k][1]+=r['shots']
PS=sorted({k[2] for k in A}); Ls=[3,5,7,9]
tab={}
for q in (2,3,5):
    print(f"\nq={q}: failure per run of L rounds, %  (shots)")
    for p in PS:
        row=f" p={p:.3f}"
        for L in Ls:
            f,n=A.get((q,L,p),[0,0])
            if n: P=f/n; s=math.sqrt(max(P,1/n)*(1-P)/n); tab[(q,L,p)]=(f,n); row+=f"  L{L}:{100*P:5.2f}±{100*s:4.2f}"
            else: row+=f"  L{L}:   --     "
        print(row)
print("\nCrossings p* (P(L)=P(L+2), interpolated):")
for q in (2,3,5):
    out=[]
    for La,Lb in [(3,5),(5,7),(7,9)]:
        r=[(p,math.log((tab[(q,Lb,p)][0]+.5)/tab[(q,Lb,p)][1]/((tab[(q,La,p)][0]+.5)/tab[(q,La,p)][1]))) for p in PS if (q,La,p) in tab and (q,Lb,p) in tab]
        xs=None
        for (p1,y1),(p2,y2) in zip(r,r[1:]):
            if y1<0<=y2: xs=p1+(0-y1)*(p2-p1)/(y2-y1); break
        out.append(f"L{La}/L{Lb}: {('%.4f'%xs) if xs else '> '+str(max(p for p,_ in r))}")
    print(f" q={q}: "+"; ".join(out))
json.dump({f"{k[0]}|{k[1]}|{k[2]}":v for k,v in tab.items()},open('final_table.json','w'),indent=1)
