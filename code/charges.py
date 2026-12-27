# Claim in PROOF.md, step "no vertex of degree <= 6": exhaustive check of the bookkeeping.
# A high vertex (degree k>=8) has type (k,p5,p6,q): it subsumes p5 vertices of degree 5 and p6 non-thin
# vertices of degree 6, and is adjacent to q thin vertices of degree 6.  Its excess is
# k-7-(2/3)p5-(1/4)p6-(1/6)q.  Constraints used: Lemma 2.7 of Puleo (and |N[u]\N[v]| = 2 for k=8).
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
def types(k):
    for p5 in range(k+1):
        for p6 in range(k+1-p5):
            for q in range(k+1-p5-p6):
                s=p5+p6; low=s+q
                if k==8 and (p5>0 or low>4 or (s>=1 and low>3)): continue
                if k==9 and (low>5 or s>3 or (s==3 and low>3)): continue
                if k>=10 and s>=1 and low>k-6: continue
                yield (k,p5,p6,q)
def ex(t): k,a,b,q=t; return k-7-Fr(2,3)*a-Fr(1,4)*b-Fr(1,6)*q
allt=[t for k in range(8,40) for t in types(k)]
if min(map(ex,allt))!=0: raise SystemExit('a type has negative excess')
zero=[t for t in allt if ex(t)==0]
T=[t for t in allt if 0<ex(t)<=1]
print('types with excess 0:',zero,' types with excess in (0,1]:',len(T),' smallest positive excess',min(map(ex,T)))
# for k>=40 the excess is > 1: k-7-(2/3)(k-6)=(k-9)/3 and k-7-k/6 are increasing in k
surv=[]
for m in range(1,int(1/min(map(ex,T)))+1):
    for c in cwr(T,m):
        E=sum(map(ex,c))
        if E>1: continue
        A,B,Q=(sum(t[i] for t in c) for i in (1,2,3))
        if A==B==Q==0: continue
        if A%3 or Q%6: continue                   # degree-5 vertices have excess 0 (K5-e): exactly 3 subsumers; thin: 6 neighbours
        n5,nt=A//3,Q//6
        for n66 in (0,1,2):                       # n66 = number of degree-6 vertices with neighbourhood K6 (excess 1/2, 6 subsumers)
            if (B-6*n66)<0 or (B-6*n66)%4 or E+Fr(n66,2)>1: continue
            n6=(B-6*n66)//4+n66
            if any(t[1]>n5 or t[2]>n6 or t[3]>nt for t in c): continue
            surv.append((c,n5,n6,nt,E))
for s in surv: print('SURVIVOR highs',s[0],'n5,n6,nthin =',s[1:4],'total excess',s[4])
exp=[((8,0,3,0),)*4,((9,2,0,3),)*6,((10,4,0,0),)*3]
ok=sorted(s[0] for s in surv)==sorted(exp) and zero==[(9,3,0,0)]
print('exactly the three expected survivors:',ok); raise SystemExit(0 if ok else 1)
