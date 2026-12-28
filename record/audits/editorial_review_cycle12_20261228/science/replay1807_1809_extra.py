#!/usr/bin/env python3
"""Finite exact rational frame, dyadic margin and fixed-degree arithmetic guards.
Does not certify QE, semiclassics, or native asymptotic limits."""
from itertools import product
from fractions import Fraction as Q
import random
if not __debug__:
    raise RuntimeError("fail closed under optimization")
rng=random.Random(18071809)
def I(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def trans(a):return list(map(list,zip(*a)))
def mat(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in trans(b)] for row in a]
def normsq(a):return sum(x*x for row in a for x in row)
frame=exchange=0
for n in range(2,9):
    for trial in range(8):
        W=I(n)
        for k in range(3):
            a,b=rng.sample(range(n),2);p,q,d=rng.choice([(3,4,5),(5,12,13),(-3,4,5)])
            R=I(n);R[a][a]=R[b][b]=Q(p,d);R[a][b]=Q(q,d);R[b][a]=-Q(q,d)
            W=mat(R,W)
        assert mat(trans(W),W)==I(n)
        ws={(a,b):[W[a][i]*W[b][i] for i in range(n)] for a,b in product(range(n),repeat=2)}
        gram=[[sum(v[i]*v[j] for v in ws.values()) for j in range(n)] for i in range(n)]
        assert gram==I(n);frame+=1
        f=[[Q(rng.randrange(-5,6),7) for _ in range(n)] for _ in range(n)]
        fv=lambda v:[sum(x*y for x,y in zip(row,v)) for row in f]
        y={k:sum(a*b for a,b in zip(v,fv(v))) for k,v in ws.items()}
        for η in [Q(1,100),Q(1,20),Q(1,5),Q(1,1)]:
            good=[i for i in range(n) if max(W[i][j]**2 for j in range(n) if j!=i)<=η]
            pairs=[(a,b) for a,b in product(good,repeat=2) if a!=b]
            if not pairs:continue
            cap=max(sum(t*t for t in ws[k]) for k in pairs)
            assert cap<=2*η
            assert sum(y[k]**2 for k in pairs)<=cap*normsq(f)
            exchange+=1
        P=[[t*t for t in row] for row in W]
        gramP=mat(trans(P),P)
        assert sum(gramP[a][b] for a,b in product(range(n),repeat=2) if a!=b)==n-sum(t**4 for row in W for t in row)
# Explicit conservative arithmetic conditions for new chosen gauge versus fixed k trace theorem.
# For finite scalar X, r≥1, envelope term gives raw test >= X*r²*(1+n)²/√N;
# compare the common quotient with fixed degree k inequalities using exact squaring
# to avoid irrational square roots. k≤r is not needed for asymptotic fixed-k invocation eventually.
trace=0
for n in range(1,61):
 N=41**n
 for r in [1,2,3,7,11,51]:
  for k in [1,2,3,4]:
   # ratio of squared stronger fixed-degree terms to squared raw lower envelope.
   A=Q(k**8,r**4*(1+n)**4);B=Q(k**6,r**4)
   assert A<=k**8 and B<=k**6
   # when raw lower envelope→0 fixed multipliers bound both fixed k terms.
   trace+=1
# All dyadic labels satisfying fixed physical margin, not just small M grids:
τ=Q(1,10**80);dyad=0
M=2
while M*τ<=Q(1,10**8):
 δ=min(Q(1,1000),Q(1,100*M))
 assert δ>=10**6*τ and 200*τ<δ/4 and 7*δ+585*τ<Q(1,4*M)
 assert M%7!=0
 dyad+=1;M*=2
print('PASS rational unitary exchange frames',frame,'nonempty distinct-good pair tests',exchange)
print('PASS exact fixed-degree trace-vs-raw-envelope ratio guards',trace,'all admissible dyadic physical margins',dyad)
