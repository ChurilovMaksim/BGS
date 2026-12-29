"""Independent exact directed contractions under a genuine finite Weyl
one-design, chirality and global-origin displacement/partition guards."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q
import random,json,math
ct=Counter();rg=random.Random(25932);N=4;omega=[1,1j,-1,-1j]
for th in ([0,0,1,2],[0,1,2,3],[0,1,1,1],[0,0,0,0]):
 T=[[sum(omega[(a*b+h*x)%N] for a,x in enumerate(th)) for h in range(4)] for b in range(4)]
 for k in (2,3,4):
  for trial in range(7):
   f=[[rg.randrange(-2,3)+1j*rg.randrange(-2,3) for h in range(4)] for i in range(k)]
   lhs=0;rhs=0
   for bs in product(range(4),repeat=k):
    p=1
    for i in range(k):p*=sum(f[i][h]*T[bs[i]][h]*T[bs[(i+1)%k]][h].conjugate() for h in range(4))
    lhs+=p;ct['exact_Weyl_ring_word_contractions']+=1
   for ids in product(range(4),repeat=k):
    p=1
    for i in range(k):p*=sum(f[i][h]*omega[(h*(th[ids[i]]-th[ids[(i+1)%k]]))%N] for h in range(4))
    rhs+=p;ct['exact_eigenlabel_spatial_rings']+=1
   assert lhs==N**k*rhs
# Real, distinct clock filters detect orientation at k=3.
for th in ([0,0,1,2],[0,0,-1,-2]):
 a=sum(omega[(-2*x)%4] for x in th)*sum(omega[x%4] for x in th)**2
 assert a== (4j if th[2]==1 else -4j);ct['chirality_reflection_signs']+=1
# Exact physical group-origin formula with compact unit grid-window tests.
for S in range(3,10):
 for k in range(2,6):
  th=[rg.randrange(S) for _ in range(S)];ns=Counter(th)
  for it in range(16):
   centers=[rg.randrange(-2*S,2*S+1) for i in range(k)]
   direct=sum(math.prod(ns[(t+y)%S] for y in centers) for t in range(S));edge=[centers[i]-centers[i+1] for i in range(k-1)]
   oriented=0
   for u in range(S):
    z=u;c=ns[u]
    for dx in edge:z=(z-dx)%S;c*=ns[z]
    oriented+=c
   assert direct==oriented;ct['single_uniform_origin_exact_cells']+=1
# k-th tooth divergence vs changed-window probability on intensity-one circle.
for k in range(2,9):
 for q in range(3,12):
  n=q**(2*k);m=q**(2*k-1);assert Q(m,n)==Q(1,q) and Q(m**k,n)==q**(2*k*k-3*k);ct['weak_only_tooth_guards']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
