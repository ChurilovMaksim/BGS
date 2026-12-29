"""Exact fourth-order unitary matching control; fixed-entry Haar/Beta guards;
real spectral pulse/Gram comparisons; finite CUE variance and repulsion guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import permutations,product
from collections import Counter,defaultdict
import math,random,json
import sympy as sp
import numpy as np
ct=Counter();rg=random.Random(437068);n=sp.symbols('n');pm=list(permutations(range(4)))
cl=[(1,1,1,1),(1,1,2),(2,2),(1,3),(4,)];tables=[[1,1,1,1,1],[3,1,-1,0,-1],[2,0,2,-1,0],[3,-1,-1,0,1],[1,-1,1,1,-1]];ds=[[0,1,2,3],[0,1,2,-1],[0,1,-1,0],[0,-1,-2,1],[0,-1,-2,-3]]
cc=defaultdict(int);by=Counter()
for v in product(range(4),repeat=4):
 if v[0] or not all(v[i]<=1+max(v[:i]) for i in range(1,4)):continue
 i,j,k,l=v;rp=[i,j,k,l];rn=[k,j,i,l];cp=[j,i,l,k];cn=[j,k,l,i];nr=len(set(v));mult=sp.prod(n-z for z in range(nr));ct['quartic_equality_patterns']+=1
 for a in pm:
  if any(rp[t]!=rn[a[t]] for t in range(4)):continue
  for b in pm:
   if any(cp[t]!=cn[b[t]] for t in range(4)):continue
   y=[b.index(a[t]) for t in range(4)];S=set(range(4));z=[]
   while S:
    t=next(iter(S));k=0
    while t in S: S.remove(t);t=y[t];k+=1
    z.append(k)
   z=tuple(sorted(z));cc[z]+=mult;by[nr,z]+=1;ct['surviving_Wg_permutation_pairs']+=1
assert by[4,(1,1,1,1)]==0 and by[4,(2,2)]==1
f=sum(sum(cc[c]*row[i]*row[0] for i,c in enumerate(cl))/sp.prod(n+z for z in d)/24 for d,row in zip(ds,tables))
closed=(2*n**3+15*n**2+36*n+6)/(n*(n+1)*(n+2)*(n+3));assert sp.factor(f-closed)==0
for N in range(4,1001):assert sp.Rational(closed.subs(n,N))<=sp.Rational(4,N);ct['exact_Schatten_fourth_controls']+=1
# Exact completeness identity for skew-Hermitian generators (weights record 1/sqrt2 squared).
for N in range(2,7):
 H=[(1,{(i,i):1j}) for i in range(N)]
 for i in range(N):
  for j in range(i): H.extend([(0.5,{(i,j):1,(j,i):-1}),(0.5,{(i,j):1j,(j,i):1j})])
 for i,j,a,b in product(range(N),repeat=4):
  cov=sum(w*u.get((i,j),0)*complex(u.get((a,b),0)).conjugate() for w,u in H);an=sum(w*u.get((i,j),0)*u.get((a,b),0) for w,u in H)
  assert cov==(i==a and j==b) and an==-(i==b and j==a);ct['exact_stein_generator_pairings']+=1
# Uniform-rank-one inverse: sqrtN Haar's marked one-entry square has exactly scaled Beta moments.
for N in range(3,120):
 for k in range(2,10):
  z=Q(N**k*math.factorial(k), math.prod(range(N,N+k))); assert 0<z<=math.factorial(k) and 1-z/math.factorial(k)<=Q(k*(k-1),2*N)
  ct['exact_entry_Beta_gaussian_guards']+=1
# Exact pair kernel polarization and spectral trace equality on genuine repeated 4-root configurations.
roots=[1,1j,-1,-1j]
for N in range(3,31):
 th=[rg.randrange(4) for i in range(N)];P=Counter((a-b)%4 for a in th for b in th); J=N+7;U=[[sum(roots[(h*r)%4] for h in range(j)) for r in range(4)] for j in range(J)]
 def S(j):return int(round(sum(P[r]*abs(U[j][r])**2 for r in range(4))))
 for j in range(J):
  for k in range(j+1):
   w=int(round(sum(P[r]*(U[j][r]*U[k][r].conjugate()).real for r in range(4))));assert 2*w==S(j)+S(k)-S(j-k);ct['exact_cumulative_Gram_polarizations']+=1
# CUE reference, exact finite positive traces min(k,N) in the full band.
for N in (5,9,16,24,41,81,164):
 for j in range(2*N+1):
  t=Q(j,N);Dj=N*N-1;S=Q(j*N*N+2*sum((j-k)*min(k,N) for k in range(1,j)),Dj*N)
  target=t+t**3/3 if t<=1 else t*t+Q(1,3);R=t*t+(1-max(Q(0),1-t)**3)/3
  assert R==target and abs(S-target)<=Q(6,N);ct['finite_CUE_curvature_limits']+=1
# Count lower bound forcing no sqrt(N) teeth under quadratic repulsion.
for M in range(1,140):
 for q in range(1,25):
  x=[rg.randrange(q) for _ in range(M)];v=Counter(x);lower=sum(z*(z-1) for z in v.values());assert q*(lower+M)>=M*M;ct['exact_repulsion_pigeonholes']+=1
print(json.dumps(dict(**ct,all_distinct_matched_class='(2,2)',exact_schatten4=str(closed),status='PASS'),sort_keys=True))
