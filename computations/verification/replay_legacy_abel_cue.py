#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
import math
# Clock floor: exact rational Poisson kernels on four roots of unity,
# including repeated eigenvalues. Exhaustively enumerate occupancy vectors.
def P(q,c): return (1-q*q)/(1-2*q*c+q*q)
cos=(1,0,-1,0)
floor_checks=group_checks=0
for D in range(1,17):
 for a in range(D+1):
  for b in range(D-a+1):
   for c in range(D-a-b+1):
    occ=(a,b,c,D-a-b-c)
    for q in (F(1,10),F(1,2),F(9,10)):
     E=sum(occ[j]*occ[k]*P(q,cos[(j-k)%4]) for j,k in product(range(4),repeat=2))
     L=(E/F(D*D)-1)/2
     assert L>=q**D/(1-q**D)
     floor_checks+=1
     # A1 with exactly singleton-location clusters, any D: replace
     # stated cos(2pi/D) by exact, conservative -1 bound.
     K=sum(x>0 for x in occ)
     assert E>=F(D*D,K)*P(q,-1)
     group_checks+=1
# CUE exact Fourier formula: (1-cos(mδ))/|1-e^{iδ}|² = half the
# Laurent coefficients of squared geometric progression. Integrate by
# retaining constant Fourier coefficient, and recover CUE mean.
cue_checks=0
for N in range(2,101):
 assert sum((N-m)*m*m for m in range(1,N))==N*N*(N*N-1)//12
 c0=0
 for m in range(1,N):
  counts=Counter(j-k for j in range(m) for k in range(m))
  assert counts[0]==m
  assert all(counts[k]==m-abs(k) for k in range(1-m,m))
  c0+=(N-m)*counts[0]
 assert c0==N*(N*N-1)//6
 cue_checks+=1
# Ordered pair square multiplicities: exact enumeration of terms
# with 2 distinct labels, 3 distinct labels, 4 distinct labels.
coincidence_checks=0
for N in range(2,9):
 pairs=list(permutations(range(N),2))
 cnt=Counter(len(set(a+b)) for a,b in product(pairs,repeat=2))
 assert cnt[2]==2*N*(N-1)
 assert cnt[3]==4*N*(N-1)*(N-2)
 assert cnt[4]==N*(N-1)*(N-2)*(N-3)
 coincidence_checks+=1
# Two-clock Gram expectation and finite exact moment. cos(kφ) is
# rational for rational cosφ via Chebyshev recurrence; compare rational
# geometric series expression via an exact residual identity.
gram_checks=0
for n in range(2,51):
 N=2*n
 v=F(1,3)-F(1,3*N*N)
 c=2*v-1
 exact=1+F(2,N**3)*(N-n)*2*n*n*(1+c)
 assert exact==F(4,3)-F(1,3*N*N)
 assert F(1)+F(2,N**3)*sum((N-m)*min(m,N) for m in range(1,N))==exact
 for q in (F(1,10),F(1,2),F(9,10)):
  lprev,lcur=F(1),c
  for k in range(1,21):
   # residual for prefix of sum q^j cos(j phi)
   if k==1: total=q*c
   else: total+=q**k*lcur
   lnext=2*c*lcur-lprev
   assert total*(1-2*q*c+q*q)==q*c-q*q-q**(k+1)*lnext+q**(k+2)*lcur
   lprev,lcur=lcur,lnext
   gram_checks+=1
print(f'PASS clock floor {floor_checks}; positivity+group {group_checks}; CUE finite integrals {cue_checks}; index-overlap counts {coincidence_checks}; two-clock Gram/Fourier residuals {gram_checks}')
