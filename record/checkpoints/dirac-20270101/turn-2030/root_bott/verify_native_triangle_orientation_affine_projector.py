if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json, sympy as sp
from sympy.polys.fields import field
from sympy.polys.domains import GF
# Exact symbolic expansion of the orientation marker to degree 4 with one asymmetric subleading term.
a=sp.symbols('a0:5');A=sp.symbols('A0:5');q=sp.symbols('q')
def F(i,j):
 d=defaultdict(lambda:0)
 for r in range(5):
  for s in range(5-r):
   p=[0,0,0];p[i]=r;p[j]=s;v=(1 if r==0 else a[r])*(1 if s==0 else a[s])*q**(r*s)
   d[(r+s,*p,0)]+=v
   if r:p[i]-=1;d[(r+s,*p,1)]-=v*A[r]
 return d
def times(u,v):
 d=defaultdict(lambda:0)
 for ks,x in u.items():
  for ls,y in v.items():
   k=tuple(i+j for i,j in zip(ks,ls))
   if k[0]<=4 and k[-1]<=1:d[k]+=x*y
 return d
v=times(times(F(0,1),F(1,2)),F(2,0));w=times(times(F(1,0),F(2,1)),F(0,2));
J=(q-1)*(-A[1]*a[1]**4*q-A[1]*a[1]**2*a[2]*q+A[2]*a[1]**2*a[2]+A[2]*a[2]**2*(q**3+q**2+q+1)-A[3]*a[1]*a[3]*(q**2+q+1))
assert sp.expand(v[(4,2,1,0,1)]-w[(4,2,1,0,1)]-J)==0
assert sp.expand(v[(4,1,2,0,1)]-w[(4,1,2,0,1)]+J)==0
for k in set(v)|set(w):
 if k[0]<=3:assert sp.expand(v[k]-w[k])==0
print('symbolic leading marker PASS',flush=True)
# Actual F5 residue, rational exact arithmetic.
K,u=field('u',GF(5));q=u**-2
r=lambda z:(z**7-1)**2*(z+1)**2/z**8
A={0:K.zero};a={0:K.one}
for j in range(1,4):
 a[j]=u**(-4*j-3*j*j)
 for l in range(1,j+1):a[j]/=4*r(u**(8*l))
 z=u**(4+8*(j-1));A[j]=A[j-1]+4*r(z)*(z-z**-1)
f=(q-1)*(-A[1]*a[1]**4*q-A[1]*a[1]**2*a[2]*q+A[2]*a[1]**2*a[2]+A[2]*a[2]**2*(q**3+q**2+q+1)-A[3]*a[1]*a[3]*(q**2+q+1))
assert f!=0 and f.numer.degree()==676 and f.denom.degree()==922 and len(f.numer.terms())==200
phi=K.ring.zero
for j in range(41):phi+=K.ring.gens[0]**j
assert f.numer.gcd(phi).degree()==0 and f.denom.gcd(phi).degree()==0
assert pow(5,20,41)==1 and all(pow(5,d,41)!=1 for d in (1,2,4,5,10)) and pow(5,20,41**2)!=1
assert f.numer.degree()<20*41
print('actual residue PASS',flush=True)
# Exact integer triangle-curl/principal-minor kernel classification on nonvanishing oriented generic matrix witnesses.
import random
rng=random.Random(413706);fixtures=cycles=constraints=0
for N in range(3,8):
 for repeat in range(6):
  while True:
   B=sp.Matrix(N,N,lambda i,j:rng.randrange(1,200))
   if B.det()!=0 and all(B[i,j]*B[j,k]*B[k,i]!=B[i,k]*B[k,j]*B[j,i] for i,j,k in combinations(range(N),3)):break
  h=[rng.randrange(-9,10) for _ in range(N)];H=sp.diag(*h);C=B.inv()*H*B-H;dot=B*C
  assert dot==H*B-B*H
  ts={(i,j):dot[i,j]/B[i,j] for i in range(N) for j in range(N) if i!=j}
  for i,j in combinations(range(N),2):assert ts[i,j]==-ts[j,i];constraints+=1
  for i,j,k in combinations(range(N),3):assert ts[i,j]+ts[j,k]+ts[k,i]==0;cycles+=1
  assert C.trace()==0;fixtures+=1
out=dict(marker_coefficients=len(set(v)|set(w)),residue_numerator_degree=676,residue_denominator_degree=922,residue_nonzero_terms=200,gcd_phi41_degree=0,all_higher_levels_min_degree=820,exact_coboundary_fixtures=fixtures,exact_skew_edges=constraints,exact_triangle_curls=cycles)
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
