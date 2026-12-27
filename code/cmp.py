# total number of graphs per edge count versus Polya enumeration
import glob,sys,re
from polya import row
n=int(sys.argv[1]); m=int(sys.argv[2]); c={}
for f in sys.argv[3:]:
    for l in open(f):
        if l.startswith('E '): _,e,k=l.split(); c[int(e)]=c.get(int(e),0)+int(k)
r=row(n); N=n*(n-1)//2; ok=True
for f in range(m+1):
    e=N-f
    if c.get(e,0)!=r[f]: ok=False; print('MISMATCH edges of G',e,c.get(e,0),r[f])
print('n',n,'edges of G',N-m,'..',N,'graphs',sum(c.values()),'expected',sum(r[:m+1]),'per-edge-count match',ok)
sys.exit(0 if ok and sum(c.values())==sum(r[:m+1]) else 1)
