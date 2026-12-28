from fractions import Fraction as F
from itertools import product
from math import floor
def need(c,m):
 if not c:raise ValueError(m)
res=[0]*4
# Shared-phase floor increment and interval-void exactly on rational grids.
for a,b in product(range(-60,60),repeat=2):
 if b<a:continue
 n=b-a
 steps=[floor(F(b+i,60))-floor(F(a+i,60)) for i in range(60)]
 need(sum(steps)==n,'integrated floor intensity')
 need(steps.count(0)==max(0,60-n),'single void')
 res[0]+=2
# Exact sign assignment lower bound for multi labels; fair signs.
for k in range(1,13):
 c=sum(max(s) for s in product([-1,1],repeat=k))
 need(F(c,2**k)==1-F(2,2**k),'sign gain')
 res[1]+=1
# Inverse root count and folded rank nonnegativity for random small masks
from random import Random
rng=Random(14)
for m in range(1,120):
 for g in range(1,m+1):
  if m%g:continue
  for rep in range(5):
   E={i for i in range(m) if rng.randrange(3)==0}
   Ff={i for i in range(m) if rng.randrange(3)==0}
   fold={i%g for i in E|Ff}
   need(0<=len(E)+len(Ff)-len(fold)<=2*m,'folded scalar rank')
   res[2]+=1
# Digit collision minimal polynomial degree-5 counterexample, degree 4 absent at length4.
L=[(1,0),(3,-4)]
# characteristic recurrence in two coordinates, exact
for j in range(2,4):
 L.append(tuple(6*L[-1][i]-L[-2][i] for i in range(2)))
for d in (4,5):
 z=[v for v in product(range(-d,d+1),repeat=4) if all(sum(a*b[i] for a,b in zip(v,L))==0 for i in range(2))]
 if d==4:need(z==[(0,0,0,0)],'degree four nonresonance')
 else:need(set([(1,-5,-5,1),(-1,5,5,-1)]).issubset(z),'degree five counterexample')
 res[3]+= (2*d+1)**4
print('PASS',res)
