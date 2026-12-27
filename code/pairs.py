# Arithmetic used in PROOF.md.  For a minimal counterexample cellularly embedded with Euler characteristic chi:
# 7n<=2e<=6n-6chi, #faces f=e-n+chi, at most t=3n-3chi-e of them are not triangles,
# nu >= ceil(3(f-t)/8), tau <= e-ceil(e/2+(n-1)/4).   List the pairs (n,e) that survive.
import sys
c=lambda a,b:-(-a//b)
def openp(chi,nmin=1):
    r=[]
    for n in range(nmin,-6*chi+1):
        for e in range(c(7*n,2),min(3*n-3*chi,n*(n-1)//2)+1):
            f=e-n+chi; t=3*n-3*chi-e
            if 2*c(3*max(f-t,0),8) < e-c(2*e+n-1,4): r.append((n,e))
    return r
ok=True
for chi in range(-1,-61,-1):
    m=max([n for n,e in openp(chi)],default=0)
    if m>-4*chi-2: ok=False; print('general bound fails',chi,m)
print('n <= -4chi-2 for -60<=chi<=-1:',ok)
for chi in (-1,-2,-3,-4): print('chi',chi,'pairs with n>=13 left:',openp(chi,13))
ok=ok and all(openp(x,13)==[] for x in (-1,-2,-3)) and openp(-4,13)==[(13,46),(14,49)]
for n,e in ((13,46),(14,49)):
    f=e-n-4; t=3*n+12-e; print((n,e),'faces',f,'non-triangles <=',t,'nu >=',c(3*(f-t),8),'cut needed',e-2*c(3*(f-t),8))
# Conditional remarks (section "What was known"); not used in any proof.
from fractions import Fraction as Fr
def dense(chi,q,nmin):      # pairs with 2e/n > q on the surface, and those that Lemma 4 and (E) do not close
    a=[(n,e) for n in range(nmin,max(40,-12*chi)+1) for e in range(1,min(3*n-3*chi,n*(n-1)//2)+1) if Fr(2*e,n)>q]
    return a,[(n,e) for n,e in a if 2*c(3*max(2*e-4*n+4*chi,0),8) < e-c(2*e+n-1,4)]
a,b=dense(-4,Fr(15,2),12); print('average degree > 15/2, chi -4, n>=12:',a,'left:',b)
ok=ok and b==[] and dense(-3,Fr(15,2),12)[0]==[]
for chi in range(-1,-61,-1): ok=ok and all(n<=-3*chi-1 for n,e in dense(chi,Fr(15,2),1)[1])
a=[(x,n,e) for x in (2,1,0,-1,-2,-3,-4) for n,e in dense(x,Fr(1831,233),1)[0]]
b=[(x,n,e) for x,n,e in a if 2*c(3*max(2*e-4*n+4*x,0),8) <= e-c(2*e+n-1,4) or (e==3*n-3*x and e-n+x in (14,22))]
print('average degree > 1831/233, chi >= -4:',a,'tau < 2nu not shown by Lemma 4 and (E):',b); ok=ok and b==[(-4,9,36)]
sys.exit(0 if ok else 1)
