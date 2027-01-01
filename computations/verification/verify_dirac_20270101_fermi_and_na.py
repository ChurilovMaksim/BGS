"""Independent exact combinatorial and numerical-bound cross-check, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import comb
import json
w=lambda m,n:16*max(F(0),1-4*abs(F(m,n)-F(3,2)))**2
ncase=0
for n in range(3,9):
 ww=[w(m,n) for m in range(2*n+1)]; z=sum(ww)
 if not z: continue
 a=[sum(ww[k]*ww[k+h] for k in range(len(ww)-h))/z**2 if h<len(ww) else F(0) for h in range(3*n+1)]
 assert all(a[i]>=a[i+1] for i in range(len(a)-1))
 for ss in combinations(range(n+4),n):
  occ=Counter(y-x for x,y in combinations(ss,2));base=Counter(y-x for x,y in combinations(range(n),2));
  A=F(2,n)*sum(a[h]*(base[h]-occ[h]) for h in range(1,len(a)))
  B=F(2,n)*sum(a[j-i]-a[ss[j]-ss[i]] for i,j in combinations(range(n),2));assert A==B and A>=0
  Vdiff=sum(w(h,n)*occ[h] for h in range(1,len(a)))/n**2;assert Vdiff>=0
  ncase+=1
vertices={0}
for _ in range(64): vertices|={j for j in range(64) if any(abs(j-i) in (3,4) for i in vertices)}
assert len(vertices)==64
D=F(41,5); A=F(24914,100000); A32=F(82,100000)
def cert(p,cost,m):
 a=8-p;R=F(a,2);g=F(a,4)-D*cost/a; L=2*g**3/(3*D*R**2);assert L>F(1,m);return [str(g),float(L),float(L-F(1,m))]
nums=[cert(0,A,128),cert(5,A,200000),cert(7,A32,512)]
assert 1-(2+2*F(3,4))/D-F(4,3)*F(3585,100000)>F(5253,10000)
# Taylor lower on exp(1.99) verifies exp(-1.99)<.137 exactly.
x=F(199,100);term=F(1); E=term
for j in range(1,14):term*=x/j;E+=term
assert 1/E<F(137,1000)
# Sharp example f([-t,0] union [t,1]), count every translated interval on a lattice.
sharp=0
for n in range(5,27):
 for t in range(1,(n+1)//2):
  S=set(range(-t,0))|set(range(t,n)); assert len(S)==n
  assert n-max(len(S & set(range(k,k+n))) for k in range(-2*n,2*n))==t;sharp+=1
print(json.dumps(dict(fermi=ncase,connected=len(vertices),sharp=sharp,na=nums,strict_void=True),sort_keys=True))
