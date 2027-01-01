"""Exact residue multiplicities/p-adic stabilization and divisor/Abel convergence diagnostics."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import gcd,exp,expm1,log1p,sqrt
import numpy as np
import json

def valuation(x,p):
 k=0
 while x and x%p==0:x//=p;k+=1
 return k,x

def mult(x,p,n):
 if x==0:return p**(n//2)
 v,u=valuation(x,p)
 return 0 if v%2 or pow(u%p,(p-1)//2,p)!=1 else 2*p**(v//2)
def main():
 residue=stabilized=prefix=abel=asym=0;worst=0.
 rng=np.random.default_rng(4137)
 for p,nmax in ((3,7),(5,5),(7,4),(41,3)):
  prev=None
  for n in range(1,nmax+1):
   N=p**n;cnt=np.bincount([i*i%N for i in range(N)],minlength=N);W=np.array([mult(x,p,n) for x in range(N)]);assert np.array_equal(cnt,W);assert sum(W)==N;residue+=N
   if prev is not None:
    old=len(prev);xx=np.arange(N)%old;mask=xx!=0;assert np.array_equal(W[mask],prev[xx[mask]]);stabilized+=int(sum(mask))
   prev=W
   g=np.array([gcd(m,N) for m in range(1,N+1)],dtype=np.int64);sg=np.cumsum(g)
   for eta in (F(1,41),F(1,9),F(2,7),F(1,2),F(4,5)):
    H=int(eta*N);a=sum((1 if j==0 else p**j-p**(j-1))*(H//p**j) for j in range(n+1));assert a==(sg[H-1] if H else 0);prefix+=1
   if N<=625:
    for r in (F(1,3),F(4,5),F(19,20)):
     a=sum((F(int(g[m-1]),N)*r**m for m in range(1,N+1)),F())/(1-r**N);b=sum((F((1 if j==0 else p**j-p**(j-1)),N)*r**(p**j)/(1-r**(p**j)) for j in range(n+1)),F());assert a==b;abel+=1
 for p in (3,5,7,41):
  for n in (20,40,80,160):
   N=p**n
   for a in (.12,.5,1.3,4.):
    z=2/(a*N);# for enormous n, β differs by negligible O(N^-3), using exact stable 2atanh(1/sqrt(1+(aN)^2))
    beta=log1p(2/(sqrt(1+(a*N)**2)-1)) if a*N<1e150 else z
    A=0.
    for j in range(n+1):
     d=p**j;phi=1 if j==0 else d-d//p;w=beta*d;A+=(phi/N)/expm1(w) if w<700 else 0.
    ratio=A/n;target=a*(1-1/p)/2;assert abs(ratio-target)<(target+.3)/max(1,n/5);worst=max(worst,abs(ratio-target));asym+=1
 print(json.dumps(dict(exact_residue_counts=residue,padic_truncation_stabilization=stabilized,exact_gcd_prefix_sums=prefix,exact_Abel_divisor_identities=abel,logarithmic_Abel_asymptotic_checks=asym,maximum_finite_normalized_Abel_error=worst),sort_keys=True))
if __name__=='__main__':main()
