# writes nine_cert.json: for every configuration (up to relabelling Q) with G[N(vi)] = K5 - xiyi, i=1,2,3,
# a set V0, triangles S and edges X showing V0 reducible.
import json
from nine import configs, reducible, U
from itertools import combinations
def vcset(vs,edges):
    vs=list(vs)
    for k in range(len(vs)+1):
        for c in combinations(vs,k):
            if all(e&set(c) for e in edges): return c
out=[]; none=0
for t,ms in configs():
    if any(m is None for m in ms): continue
    r=reducible(t,ms)
    if r is None: none+=1; print('NO CERTIFICATE',t,ms); continue
    sub,Ms,ex,c,bud=r
    miss=set(ms); X=set(ex); S=[]
    for i,M in zip(sub,Ms):
        for e in M: S.append(['v%d'%i]+sorted(e)); X.add(e)
    X2=[sorted(e) for e in X]
    for i in sub:
        nb=set(t[i])|{U}
        H=[frozenset(p) for p in combinations(sorted(nb),2) if frozenset(p) not in miss and frozenset(p) not in X]
        X2+=[['v%d'%i,z] for z in vcset(nb,H)]
    out.append(dict(Q=[sorted(q) for q in t],missing=[sorted(m) for m in ms],V0=['v%d'%i for i in sub],S=S,X=X2))
json.dump(out,open('../cert/nine_cert.json','w'),indent=0)
print('certificates',len(out),'without',none)
