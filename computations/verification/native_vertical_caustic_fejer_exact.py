"""Finite exact algebra supporting the native vertical-line Fejer proof.
No physical finite-N spectrum or asymptotic verification is inferred from this replay.
"""
from fractions import Fraction as F
from collections import Counter
from math import isqrt,ceil

def require(c):
    if not c:raise AssertionError('centered Fejer identity')
checks=0
for N in (41,101,401,1681):
 for L in (2,3,7,min(19,(N-1)//2)):
  # Exact pair count for Fejer coefficients and zero-frequency normalization.
  pair=Counter(a-b for a in range(L) for b in range(L))
  require(pair==Counter({r:L-abs(r) for r in range(-L+1,L)}))
  require(F(pair[0],L)==1)
  for k0 in (0,1,-1,(N-1)//2-L,-(N-1)//2+L):
   # Ordinary cyclic grid Fourier support of shifted integer carrier.
   modes={(k0+r)%N:F(n,L) for r,n in pair.items()}
   require(len(modes)==2*L-1 and all(0<=v<=1 for v in modes.values()))
   require(sum(modes.values())==L)
   for line in (F(0),F(1,14),F(3,14),F(5,14),F(7,14),F(9,14),F(11,14),F(13,14)):
    x0=(line*N+F(1,2)).__floor__() % N
    require(min(abs(F(x0,N)-line),1-abs(F(x0,N)-line))<=F(1,2*N))
    # Translating Fejer by x0/N only multiplies frequency weights by root-of-unity phases.
    shifted={(k,(k-k0)*x0%N):w for k,w in modes.items()}
    require(len(shifted)==len(modes) and sum(shifted.values())==L)
    checks+=1
print('PASS: exact Fejer pair weights, centered carriers and mesh rounding',checks)
# Tail estimate from integral Σ_{d>floor√N}1/d² ≤1/floor√N.
# For L=ceil(100√N), L<N/2 eventually. Check rational upper bound < .01.
for N in (41**3,41**4,41**5,41**6):
 # choose integer L without float rounding: ceil sqrt(10^4 N).
 L=isqrt(10000*N);L+=L*L<10000*N
 if 2*L>=N:continue
 require(F(N,2*L*isqrt(N))<F(1,100))
print('PASS: exact feasible large-N Fejer tail normalization')
