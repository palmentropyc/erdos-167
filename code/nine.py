# u: 9-vertex whose low neighbours are exactly v1,v2,v3 (5-vertices subsumed by u).
# N(u)={v1,v2,v3} u Q, |Q|=6 ; N(vi)={u} u Qi, |Qi|=4, G[N(vi)] = K5 or K5-e (missing pair inside Qi).
# test: is some V0 subset of {v1,v2,v3} reducible (S: matchings Mi in N(vi), X = X_H + star edges at vi)?
from itertools import combinations, product, permutations
import sys
Q=range(1,7); U=0
four=[frozenset(c) for c in combinations(Q,4)]
def configs():
    seen=set()
    for t in product(four,repeat=3):
        if list(map(sorted,t))!=sorted(map(sorted,t)): continue
        opts=[]
        for q in t: opts.append([None]+[frozenset(p) for p in combinations(sorted(q),2)])
        for ms in product(*opts):
            miss={m for m in ms if m}
            ok=all(sum(1 for m in miss if m<=t[i])<=1 and (ms[i] is not None or not any(m<=t[i] for m in miss)) for i in range(3))
            if not ok: continue
            key=min(tuple(sorted((tuple(sorted(p[x-1] for x in t[i])),tuple(sorted(p[x-1] for x in ms[i])) if ms[i] else ()) for i in range(3))) for p in PERM)
            if key in seen: continue
            seen.add(key); yield t,ms
PERM=list(permutations(range(1,7)))
def vc(vs,edges):
    vs=list(vs)
    for k in range(len(vs)+1):
        for c in combinations(vs,k):
            s=set(c)
            if all(e&s for e in edges): return k
def reducible(t,ms):
    miss={m for m in ms if m}
    nb=[frozenset(q)|{U} for q in t]
    H=[[frozenset(e) for e in combinations(sorted(n),2) if frozenset(e) not in miss] for n in nb]
    mats=[[ (a,b) for a,b in combinations(h,2) if not a&b] for h in H]
    allE=sorted({e for h in H for e in h},key=sorted)
    for sub in ((0,1,2),(0,1),(0,2),(1,2)):
        for Ms in product(*[mats[i] for i in sub]):
            Mset={e for M in Ms for e in M}
            if len(Mset)<2*len(sub): continue
            bud=2*2*len(sub)
            for x in range(0,3):
                rest=[e for e in allE if e not in Mset]
                for ex in combinations(rest,x):
                    XH=Mset|set(ex); c=len(XH)
                    for i in sub:
                        c+=vc(nb[i],[e for e in H[i] if e not in XH])
                        if c>bud: break
                    if c<=bud: return sub,Ms,ex,c,bud
    return None
if __name__=='__main__':
    n=bad=0
    for t,ms in configs():
        n+=1; r=reducible(t,ms)
        if r is None:
            bad+=1; print('NOT(by v-sets):',[sorted(q) for q in t],[sorted(m) if m else None for m in ms])
    print('configs',n,'not reducible by subsets of {v1,v2,v3}:',bad)
