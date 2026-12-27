# number of graphs on n vertices with e edges, by Polya (Burnside over cycle types)
import sys
from math import gcd, factorial
from fractions import Fraction
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield []; return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield [k]+p
def row(n):
    E=n*(n-1)//2; tot=[0]*(E+1)
    for p in parts(n):
        z=1
        for k in set(p): z*=k**p.count(k)*factorial(p.count(k))
        cyc=[]
        for i,a in enumerate(p):
            if a%2==0: cyc+=[a]*((a-2)//2)+[a//2]
            else: cyc+=[a]*((a-1)//2)
            for b in p[:i]: cyc+=[a*b//gcd(a,b)]*gcd(a,b)
        pol=[0]*(E+1); pol[0]=1; d=0
        for c in cyc:
            for j in range(d,-1,-1):
                if pol[j]: pol[j+c]+=pol[j]
            d+=c
        w=factorial(n)//z
        for j in range(E+1): tot[j]+=w*pol[j]
    if any(t%factorial(n) for t in tot): raise SystemExit('Polya sum not divisible')
    return [t//factorial(n) for t in tot]
if __name__=='__main__':
    n=int(sys.argv[1]); m=int(sys.argv[2]); r=row(n)
    print('total',sum(r)); s=0
    for e in range(m+1): s+=r[e]; print(e,r[e],s)
