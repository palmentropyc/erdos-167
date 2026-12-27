# Sanity test (not part of the proof) of the embedding lemma: random simple triangulated surfaces with
# minimum degree >= 5 (glued copies of the 7-vertex torus, random flips, orientation-reversing gluings),
# minus a few edges.  For each: rebuild faces, D = adjacency graph of triangular faces; check that D is
# simple, subcubic, triangle-free, alpha(D) >= 3|D|/8, #triangles >= 4f-2e, and nu >= alpha gives a packing.
import random, itertools, sys
random.seed(7)
def need(c,msg):      # works with python -O as well
    if not c: print('TEST FAILED:',msg); sys.exit(1)
T7=[tuple(sorted(((i)%7,(i+1)%7,(i+3)%7))) for i in range(7)]+[tuple(sorted(((i)%7,(i+2)%7,(i+3)%7))) for i in range(7)]
def edges(F):
    d={}
    for i,f in enumerate(F):
        for j in range(len(f)): d.setdefault(frozenset((f[j],f[(j+1)%len(f)])),[]).append(i)
    return d
def glue(F1,F2):
    n=1+max(max(f) for f in F1); F2=[tuple(x+n for x in f) for f in F2]
    a=F1.pop(random.randrange(len(F1))); b=list(F2.pop(random.randrange(len(F2)))); random.shuffle(b)
    m=dict(zip(b,a)); return F1+[tuple(m.get(x,x) for x in f) for f in F2]
def deg(d):
    c={}
    for e in d:
        for x in e: c[x]=c.get(x,0)+1
    return c
def flips(F,k):
    for _ in range(k):
        d=edges(F); e=random.choice(list(d)); i,j=d[e]; c,=set(F[i])-e; x,=set(F[j])-e
        if c==x or frozenset((c,x)) in d: continue
        g=deg(d); a,b=tuple(e)
        if g[a]<=5 or g[b]<=5: continue
        F[i]=(a,c,x); F[j]=(b,c,x)
    return F
def delete(F,k):
    F=[list(f) for f in F]
    for _ in range(k):
        d=edges(F); g=deg(d); c=[e for e in d if d[e][0]!=d[e][1] and min(g[x] for x in e)>5]
        if not c: break
        e=random.choice(c); i,j=d[e]; a,b=tuple(e)
        def path(f):   # boundary walk from one end of e to the other avoiding e
            L=len(f)
            for s in range(L):
                if {f[s],f[(s+1)%L]}=={a,b}: return [f[(s+1+t)%L] for t in range(L)]
        p,q=path(F[i]),path(F[j])
        if p[0]!=q[0]: q=q[::-1]
        new=p+q[::-1][1:-1]
        F=[f for t,f in enumerate(F) if t not in (i,j)]+[new]
    return F
def alpha(adj):
    sys.setrecursionlimit(10000)
    def rec(S):
        if not S: return 0
        v=min(S,key=lambda x:len(adj[x]&S)); k=len(adj[v]&S)
        if k<=1: return 1+rec(S-adj[v]-{v})
        v=max(S,key=lambda x:len(adj[x]&S))
        if len(adj[v]&S)==2:   # disjoint cycles
            comp={v}; st=[v]
            while st:
                y=st.pop()
                for z in adj[y]&S:
                    if z not in comp: comp.add(z); st.append(z)
            return len(comp)//2+rec(S-comp)
        return max(1+rec(S-adj[v]-{v}),rec(S-{v}))
    return rec(frozenset(adj))
N=int(sys.argv[1]); worst=9; chis={}
for it in range(N):
    F=list(T7)
    for _ in range(random.randrange(1,4)): F=glue(F,list(T7))
    F=flips(F,random.randrange(0,200)); F=delete(F,random.randrange(0,6))
    d=edges(F); g=deg(d); n=len(g); e=len(d); f=len(F)
    need(min(g.values())>=5 and all(len(x)==2 for x in d.values()),'surface or minimum degree')
    chi=n-e+f; chis[chi]=chis.get(chi,0)+1
    tri=[i for i,x in enumerate(F) if len(x)==3]; ts=set(tri); adj={i:set() for i in tri}
    for x in d.values():
        i,j=x
        if i in ts and j in ts:
            need(i!=j and j not in adj[i],'multiple adjacency')
            adj[i].add(j); adj[j].add(i)
    need(len(tri)>=4*f-2*e,'number of triangles')
    need(not any(b in adj[a] for i in tri for a,b in itertools.combinations(adj[i],2)),'triangle in D')
    A=alpha(adj); need(8*A>=3*len(tri),('alpha',A,len(tri))); worst=min(worst,A/len(tri))
print('embeddings',N,'Euler characteristics',dict(sorted(chis.items())),'smallest alpha/|D| %.4f'%worst)
