"""Independent quenched type, covariance, and no-hit-backup couplings on exact compact finite quotients."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from collections import Counter
from itertools import product,combinations
from math import comb
import json
Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
for B in range(1,5):
 for E in range(1,5):
    raw=Counter()
    for r in product(range(2),repeat=B+E):
        n1=sum(r[:B]);n2=sum(r[B:]);raw[n1,n2]+=2**n1*2**n2
    for (n1,n2),a in raw.items():
        p=Q(a,3**(B+E));xp=Q(comb(B,n1)*2**n1,3**B)* Q(comb(E,n2)*2**n2,3**E)
        ck(p==xp,'fixed-quotient-row-types-have-exact-conditional-weights')
for P in (7,11,13):
 # nonconstant parts d,d+1,2d,-d,d²,d+d²  (rows use exact common quotient c and shared torus parameters)
 rows=((1,0,0),(1,0,1),(2,0,0),(-1,0,0),(0,1,0),(1,1,0))
 for j,l in combinations(range(len(rows)),2):
    a,b=rows[j],rows[l];H=Counter()
    for x,y,z in product(range(P),repeat=3):
        q=(x,y,z);H[(sum(u*v for u,v in zip(a,q))%P,sum(u*v for u,v in zip(b,q))%P)]+=1
    dep=all((a[i]*b[k]-a[k]*b[i])%P==0 for i,k in combinations(range(3),2))
    for h,k in ((1,1),(P//3,P//2),(P-2,2)):
       both=Q(sum(n for (x,y),n in H.items()if x<h and y<k),P**3)
       cov=both-Q(h*k,P**2)
       if dep:
           ck(cov==Q(sum(1 for u in range(P)if (a[0]*u)%P<h and (b[0]*u)%P<k),P)-Q(h*k,P**2),'actual-same-class-Brownian-covariance')
       else: ck(cov==0,'quotient-average-kills-rank-one-shifted-covariance')
# Full micro information includes both discrete mark value and the absence token. A coupled baseline is exactly independent of that output.
for P in (7,11,19):
 for n in (1,2,3):
    hole=tuple(range(n));rest=tuple(range(n,P));M=Counter();original=Counter()
    for b in rest:
        M[b,None]+=Q(1,P);original[b]+=Q(1,P)
        for h in hole:
            M[b,h]+=Q(1,P*len(rest));original[h]+=Q(1,P*len(rest))
    ck(all(v==Q(1,P)for v in original.values()) and len(original)==P,'no-hit-coupling-retains-original-entire-row')
    for b in rest:
        for h in (None,)+hole:
            ck(M[b,h]==Q(1,len(rest))* (Q(len(rest),P)if h is None else Q(1,P)),'backup-independent-of-full-singular-local-mark')
# Two shifted channels cannot both be macroscopically trapped when their deterministic quotient is uniform.
for P in (17,23,41):
 a=P//6
 for s in range(P):
  A=set(range(a));B={(s+i)%P for i in range(a)}
  diff={(x-y)%P for x in A for y in B}
  ck(len(diff)<=2*a and (Q(9,10)*2-1)>Q(len(diff),P),'macro-shared-quotient-obstruction-for-all-shifted-arcs')
print(json.dumps(dict(sorted(Z.items())),indent=2))
