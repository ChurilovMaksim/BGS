"""Finite author checks: factorial constants, high-order truncation, homogeneous packet Lipschitz, rate."""
from fractions import Fraction as F
import math,itertools,random,json
from functools import lru_cache
import numpy as np
rng=random.Random(8261)
@lru_cache(None)
def ordpart(n): return 1 if n==0 else sum(math.comb(n,k)*ordpart(n-k) for k in range(1,n+1))
@lru_cache(None)
def weighted(n): return 1 if n==0 else sum(math.comb(n-1,k-1)*math.factorial(k)*weighted(n-k) for k in range(1,n+1))
factor=0; truncated=0;laplace=0;schur=0
for h in range(1,111):
 # EGF at z=1/2 or z=1/4 bounds each coefficient positively
 assert ordpart(h)<=4**(h+1)*math.factorial(h)
 assert weighted(h)<3*2**h*math.factorial(h)
 assert math.factorial(2*h)<=4**h*math.factorial(h)**2
 factor+=3
for n in (41,101,1009,10**4,10**7):
 for p in (1,2,3,7,17,31,53,80):
  x=F(1,16*p)*min(math.isqrt(n),p*math.isqrt(p))
  if x==0:continue
  # Use scaled absolute-cumulant majorants; square-root downward is safe in this finite diagnostic.
  s=sum(F(math.factorial(2*h),math.factorial(h))*x**h*F(1,math.isqrt(n))**(h-2) for h in range(2,2*p+1))
  assert s<=64*x*x
  truncated+=1
# One actual bounded nonnegative packet: exact origin on a cyclic finite grid with per-point K_i,
# used to verify abstract discrete insertion/deletion inequality without a Monte Carlo origin.
for n in (7,11,17,23,41):
 phi=[F((max(0,3-min(k,n-k)))**2,10) for k in range(n)]
 for k in range(80):
  X=[rng.randrange(n) for _ in range(rng.randrange(1,2*n))]
  y=rng.randrange(n)
  f=lambda xs:sum(math.exp(-float(sum((phi[(u-i)%n] for u in xs),F(0)))) for i in range(n))/n
  assert abs(f(X+[y])-f(X))<=float(sum(phi)/n)+1e-12
  laplace+=1
# True mixed normalized Schatten derivative in a concrete tensor representation:
# End(C^r) with action A -> U A U*, including its invariant scalar block.
g=np.random.default_rng(167)
def haar(n):
 q,r=np.linalg.qr(g.normal(size=(n,n))+1j*g.normal(size=(n,n)))
 return q@np.diag(np.diag(r)/abs(np.diag(r)))
for n in (2,3,4,5):
 for ell in (1,2,3,4):
  for j in range(8):
   v=[haar(n)[:,0] for i in range(ell)]
   prod=np.eye(n*n,dtype=complex);bound=1.
   for w in v:
    p=np.outer(w,w.conj()); z=haar(n)
    gen=np.kron(p,np.eye(n))-np.kron(np.eye(n),p.conjugate())
    a=gen@np.kron(z,z.conjugate()); prod=prod@a
    eig=np.linalg.eigvalsh(gen);bound*=np.mean(abs(eig)**(2*ell))**(1/(2*ell))
   assert (np.linalg.norm(prod)/n)<=bound+1e-12
   schur+=1
print(json.dumps(dict(factorial_egf_coefficient_and_binomial_controls=factor,
 truncated_moment_cumulant_majorants=truncated,exact_cyclic_insertion_deletion_tests=laplace,
 mixed_noncommuting_Schatten_products=schur),indent=2))
