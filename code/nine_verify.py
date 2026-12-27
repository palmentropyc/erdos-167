# Independent check of nine_cert.json, straight from Puleo's Definition 2.1 (does not import nine.py).
# It runs over ALL labelled configurations, finds a certificate for an isomorphic one and re-checks it.
import json
from itertools import combinations, permutations, product
C=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','cert','nine_cert.json'))); E=lambda a,b: frozenset((a,b))
table={}
for c in C:
    for p in permutations(range(1,7)):
        f=lambda z: p[z-1] if isinstance(z,int) and z>0 else z
        key=tuple((frozenset(map(f,c['Q'][i])),frozenset(map(f,c['missing'][i]))) for i in range(3))
        for s in permutations(range(3)):
            k2=tuple(key[s[i]] for i in range(3))
            if k2 not in table: table[k2]=(c,p,s)
def check(Q,miss,c,p,s):
    inv={s[i]:i for i in range(3)}          # certificate index -> our index
    def f(z):
        if isinstance(z,str): return 'v%d'%inv[int(z[1])]
        return p[z-1] if z>0 else 0
    # edges known to exist: v_i to N(v_i); all pairs inside N(v_i) except the missing one
    known=set(); inside=[]
    for i in range(3):
        nb=list(Q[i])+[0]
        known|={E('v%d'%i,z) for z in nb}
        inside.append({E(a,b) for a,b in combinations(nb,2)}-{miss[i]}); known|=inside[i]
    S=[[f(z) for z in t] for t in c['S']]; X={E(*[f(z) for z in e]) for e in c['X']}; V0={f(z) for z in c['V0']}
    se=[E(a,b) for t in S for a,b in combinations(t,2)]
    if len(set(se))!=3*len(S) or not set(se)<=known or not X<=known: return False
    if len(X)>2*len(S): return False                                    # (i)
    for v in V0:                                                        # (ii)
        i=int(v[1])
        for e in inside[i]:
            a,b=tuple(e)
            if e not in X and E(v,a) not in X and E(v,b) not in X: return False
    return all(e in X for e in set(se) if not e&V0)                     # (iii)
four=[frozenset(q) for q in combinations(range(1,7),4)]
n=bad=0
for Q in product(four,repeat=3):
    for m in product(*[[frozenset(x) for x in combinations(sorted(q),2)] for q in Q]):
        if any(m[j]<=Q[i] and m[j]!=m[i] for i in range(3) for j in range(3)): continue   # a non-edge inside Qi must be the missing pair of vi
        n+=1; k=tuple((Q[i],m[i]) for i in range(3))
        if k not in table or not check(Q,m,*table[k]): bad+=1
print('labelled configurations',n,'failures',bad)
# control: a damaged certificate must be rejected
c=dict(C[0]); c['X']=c['X'][:-1]; q=[frozenset(x) for x in c['Q']]; mm=[frozenset(x) for x in c['missing']]
ctl=check(q,mm,c,tuple(range(1,7)),(0,1,2)); print('damaged certificate accepted:',ctl)
raise SystemExit(1 if bad or ctl else 0)
