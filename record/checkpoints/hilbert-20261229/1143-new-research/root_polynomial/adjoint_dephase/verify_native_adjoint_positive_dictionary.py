"""Finite arithmetic, dense orbit LP and exact difference-set comparator controls; no native rate or analytic determinant proof."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
import math,random,json,itertools
from fractions import Fraction as Q
from collections import Counter
rng=random.Random(2226); valuations=0;gap=0;perms=0
# TRACE1474 exact valuation conductors; adding rational valuations cannot synchronize distinct levels.
for n in range(1,8):
 codes=[2]+list(range(3,10))
 for j in range(1,n):codes.extend(41**j+m+1 for m in range(8,16))
 for u in codes:
  x=Q(u,40*41**(n-1));assert 0<x<1 and x.denominator%41==0 if n>1 else 0<x<1 and x.denominator%41!=0
  assert math.gcd(u,41)==1;valuations+=1
  for l in range(1,8):
   if l==n:continue
   y=Q(2,40*41**(l-1));assert (x-y).denominator>1;valuations+=1
# B2 finite comparators: powers of 3 have distinct ordered gaps.
for n in range(2,9):
 a=[3**j for j in range(n)];g=[a[i]-a[j] for i in range(n) for j in range(n) if i!=j];assert len(g)==len(set(g)) and 0 not in g;gap+=len(g)
 for q in range(1,min(6,len(g)+1)+1):
  slopes=sorted(rng.sample([0,*g],q),reverse=True);m=sorted(rng.sample(range(-10,11),q),reverse=True);top=sum(x*y for x,y in zip(slopes,m));assert sum(sum(x*y for x,y in zip(slopes,p))==top for p in itertools.permutations(m))==1;perms+=math.factorial(q)
# Exact finite cyclic difference-set comparator: all nonzero DFT characters occur.
comparators=[]
for nodes in [[0,1,3],[0,1,3,9],[0,1,4,14,16]]:
 n=len(nodes);D=n*(n-1)+1;c=Counter((a-b)%D for a in nodes for b in nodes if a!=b);assert set(c)==set(range(1,D)) and all(v==1 for v in c.values());comparators.append({'N':n,'D':D,'mass_per_clock':str(Q(1,D))})
# Numerical LP witnesses for exact convex support predicted on actual dense-comparator orbits.
import numpy as np
from scipy.optimize import linprog
lp=[]
for dims in [(3,),(4,),(3,4),(2,3,4)]:
 phase=[np.sqrt(np.arange(2+i*11,2+i*11+n)) for i,n in enumerate(dims)]
 freqs=np.array([v[i]-v[j] for v in phase for i in range(len(v)) for j in range(i+1,len(v))]);D=2*len(freqs)+1
 m=np.arange(10000,10000+2000);theta=2*np.pi*freqs[:,None]*m;A=np.vstack([np.ones(len(m)),np.cos(theta),np.sin(theta)]);b=np.r_[1.,np.zeros(D-1)]
 sol=linprog(np.linspace(0,1,len(m)), A_eq=A,b_eq=b,bounds=(0,None),method='highs');assert sol.success;idx=np.flatnonzero(sol.x>1e-10);err=float(np.max(np.abs(A@sol.x-b)));assert len(idx)==D and err<1e-8 and np.min(sol.x[idx])>0;lp.append({'dims':dims,'D':D,'support':len(idx),'numerical_residual':err})
print(json.dumps({'valuation_checks':valuations,'distinct_gap_checks':gap,'permutation_checks':perms,'exact_cyclic_comparators':comparators,'numerical_positive_LP_only':lp,'status':'PASS'}))
