#!/usr/bin/env python3
"""Independent finite all-order connected marker and refined equality Parseval.
No physical Anosov or native asymptotic proof is formalized by these controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from fractions import Fraction as F
from math import gcd,factorial,lcm
from collections import defaultdict
import random,json
import numpy as np
R=random.Random(20270101);rng=np.random.default_rng(20270101);counts={};errors={}
def ck(k,b,e=0.):
    assert b,(k,e)
    counts[k]=counts.get(k,0)+1;errors[k]=max(errors.get(k,0.),float(e))
def parts(k):
 if k==0:yield ();return
 for p in parts(k-1):
  yield (*p,(k-1,))
  for i in range(len(p)):yield p[:i]+(p[i]+(k-1,),)+p[i+1:]
def connected(k,edges):
 s={0}
 while 1:
  old=s.copy()
  for a,b in edges:
   if a in s or b in s:s|={a,b}
  if s==old:return len(s)==k
# Exact rational connected-partition Möbius formula, including 0/1 edges.
for k in range(2,6):
 E=list(combinations(range(k),2));P=list(parts(k))
 for _ in range(20):
  q={e:F(R.randrange(5),4)for e in E};lhs=F(0);rhs=F(0)
  for p in P:
   val=F((-1)**(len(p)-1)*factorial(len(p)-1))
   for e in E:
    if not any(set(e)<=set(b)for b in p):val*=1-q[e]
   lhs+=val
  for mask in product((0,1),repeat=len(E)):
   es=[e for e,m in zip(E,mask)if m]
   if not connected(k,es):continue
   val=F(1)
   for e,m in zip(E,mask):val*=q[e] if m else 1-q[e]
   rhs+=val
  ck('rational_connected_Mobius',lhs==rhs and 0<=lhs<=1)
# General exact multilinear Fourier and counting bounds; complex amplitude.
for n in (3,5,7,9):
 for k in (2,3,4):
  for _ in range(7):
   fs=[rng.integers(-2,3,n)+1j*rng.integers(-2,3,n)for _ in range(k)]
   V=np.zeros((n,)*(k-1),complex)
   for v in product(range(n),repeat=k-1):V[v]=sum(fs[0][y]*np.prod([fs[j][(y+v[j-1])%n]for j in range(1,k)])for y in range(n))
   ff=np.fft.fftn(V);h=[np.fft.fft(f)for f in fs];goal=np.zeros_like(ff)
   for w in product(range(n),repeat=k-1):goal[w]=h[0][(-sum(w))%n]*np.prod([h[j][w[j-1]]for j in range(1,k)])
   e=float(np.max(abs(ff-goal)));ck('all_order_exact_fourier',e<1e-8,e)
   l2=np.linalg.norm(V.ravel()); sup=float(np.max(abs(ff)))
   for i in range(k):
    b=float(np.max(abs(h[i]))*np.prod([np.linalg.norm(fs[j])for j in range(k)if j!=i]));ck('each_shore_counting_bound',l2<=b+1e-9,max(0.,l2-b))
   ck('Fourier_product_cap',sup<=np.prod([np.max(abs(x))for x in h])+1e-8)
# Refined original displacement vector after arbitrary consistent orbit equality blocks.
for n in (5,7,9,15):
 units=[u for u in range(1,n)if gcd(u,n)==1]
 for k in (3,4,5):
  PP=list(parts(k))
  for _ in range(24):
   p=R.choice(PP);p=list(p);i=next(i for i,b in enumerate(p)if 0 in b);p[0],p[i]=p[i],p[0];r=len(p)
   if r>3:continue
   reps=[min(b)for b in p];idx={j:i for i,b in enumerate(p)for j in b};a=[1 if j in reps else R.choice(units)for j in range(k)]
   extra=[j for j in range(k)if j not in reps];fs=[rng.integers(-3,4,n)+1j*rng.integers(-3,4,n)for _ in range(r)]
   direct=defaultdict(complex)
   for y in product(range(n),repeat=r):
    xs=[a[j]*y[idx[j]]%n for j in range(k)];v=tuple((xs[j]-xs[0])%n for j in range(1,k));direct[v]+=np.prod([fs[j][y[j]]for j in range(r)])
   lhs=sum(abs(z)**2 for z in direct.values());J={tuple((a[j]-1)*y%n for j in extra)for y in range(n)};jlen=len(J)
   rhs=0.
   limit=min(float(np.max(abs(np.fft.fft(fs[i])))*np.prod([np.linalg.norm(fs[j])for j in range(r)if j!=i]))for i in range(r))**2
   for eta in range(jlen):
    l=0.
    for u in product(range(n),repeat=r-1):
     values=sum(fs[0][y]*np.exp(-2j*np.pi*eta*y/jlen)*np.prod([fs[j][(y+u[j-1])%n]for j in range(1,r)])for y in range(n));l+=abs(values)**2
    rhs+=l/jlen
   err=abs(lhs-rhs);ck('refined_extra_image_Parseval',err<1e-7*max(1,lhs),err)
   ck('dimension_free_refined_l2',lhs<=limit+1e-7*max(1,limit),max(0.,lhs-limit))
# Direct and IE primitive-orbit distinct, unequal periods included, arbitrary relative marks.
for n,q in ((7,2),(15,2),(21,2),(31,2)):
 periods=[]
 for x in range(n):
  y=q*x%n;m=1
  while y!=x:y=q*y%n;m+=1
  periods.append(m)
 mm=sorted(set(periods));fixed={m:[x for x in range(n)if periods[x]==m]for m in mm}
 for clocks in product(mm,repeat=3):
  if sum(len(fixed[m]) for m in clocks)>36:continue
  pair=[(i,j)for i,j in combinations(range(3),2)if clocks[i]==clocks[j]]
  for x in product(*[fixed[m]for m in clocks]):
   eq=lambda i,j:sum(x[j]==pow(q,t,n)*x[i]%n for t in range(clocks[i]))
   for i,j in pair:ck('primitive_disjoint_shift',eq(i,j)in(0,1))
   v=tuple((x[j]-x[0])%n for j in range(1,3));test=(7*v[0]-5*v[1])%11-5
   truth=int(all(eq(i,j)==0 for i,j in pair))*test
   expanded=0
   for bits in product((0,1),repeat=len(pair)):
    m=(-1)**sum(bits)
    for b,(i,j)in zip(bits,pair):
     if b:m*=eq(i,j)
    expanded+=m*test
   ck('distinct_primitive_IE_exact',truth==expanded)
# Refining a signed pushforward may increase l², so exact Parseval is essential.
f=np.array([1.,-1.,1.,-1.]);coarse=abs(f.sum())**2;fine=np.linalg.norm(f)**2
ck('refinement_monotonicity_adverse',coarse==0 and fine>0.)
# Fixed positive primitive Markov finite pressure analogy, not a proof of native pressure.
Q=np.array([[F(1,4)for _ in range(4)]for _ in range(4)],dtype=object);D=np.diag([F(1,2),F(1),F(1),F(1)]);A=Q@D
ck('fixed_hole_positive_mass_loss',max(sum(a)for a in A)<1)
print(json.dumps({'scope':'finite arithmetic, Möbius, refined character Parseval, and fixed-hole toy only; no native asymptotic or BGS','checks':counts,'total':sum(counts.values()),'maximum_absolute_residual':errors},sort_keys=True,indent=2))
