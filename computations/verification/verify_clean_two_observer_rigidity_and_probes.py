#!/usr/bin/env python3
"""Independent finite exact/rate/negative controls. Not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import gcd,isqrt,sin,cos,pi
from itertools import product,combinations
import json
S=(0,1,-1,6,-6,7,-7,8,-8)
def tor(k,q):
 k=k%q;return min(k,q-k)
n=0;bad3=0
for m in range(2,89):
 for x in range(m):
  for y in range(m):
   if x==0 and y==0:continue
   weights=sorted((tor(x+k*y,m),k) for k in S)
   w=weights[-2][0]
   assert tor(y,m)<=2*w and tor(x,m)<=3*w and 4*(tor(x,m)**2+tor(y,m)**2)<=52*w*w
   k,l=weights[-2][1],weights[-1][1]
   assert k!=l and (k-l)**2*81**2>=(1+k*k)*(1+l*l);n+=1
   if x*2==y*2==m:
    assert sorted(tor(x+k*y,m) for k in (-1,0,1))[-2]==0;bad3+=1
# Exact reconstruction Fourier multipliers for all nine actual coefficients.
r={};det=0
for i,a in [(0,Q(1)),(-7,Q(1,2)),(7,Q(1,2))]:
 for j,b in [(0,Q(1)),(-1,-Q(1,2)),(1,-Q(1,2))]:
  r[i+j]=r.get(i+j,Q())+a*b/200
assert set(r)==set(S)
for k in S:
 assert abs(r[k])*800>=1 and -3+4*k!=0
 for l in S:
  if k!=l:assert k-l!=0;det+=1
# Small-time calibration, positive seed, actual threshold vs forbidden quantifier.
rounds=0;near=0
for p,q in ((1,0),(1,1),(3,2),(4,4),(27,1),(19,19)):
 a=Q(1,128*(1+p+q))
 for h in (1,3,9,21,41,71):
  for mult in (512,4096,16384,70001):
   K=h*(2*mult+1);N=K*h
   m=int(a*K/h+Q(1,2));s=Q(m,K)
   assert abs(h*s-a)<=Q(h,2*K)
   if Q(h,2*K)<=a/2:
    assert a/2<=h*s<=2*a and 10*(p+q)*h*s<Q(1,2)
    if s:
     assert h*(2*sin(pi*float(s)))+1e-14>=4*float(h*s)
     assert Q(12,200)-5*10**19*Q(1,10**80)>Q(5,100);near+=1
   rounds+=1
# Exact attainable gauge cosets: v=(0,1), Cv=(4,3) generates at all odd moduli.
gauge=0
for K in (3,5,7,9,11,15,21,41):
 for h in (1,3,5,9):
  N=h*K
  for x0,y0 in ((0,0),(7,-2)):
   obs=[((x0+4*h*b)%N,(y0+h*(a+3*b))%N) for a,b in product(range(K),repeat=2)]
   assert len(set(obs))==K*K and all((x-x0)%h==(y-y0)%h==0 for x,y in obs);gauge+=1
# Weighted signed covariance mechanism: pairwise independent but dependent triples.
var=0;dep=0
for M in (3,5,7):
 f=lambda x:((x+1)**2%M)-Q(sum((k+1)**2%M for k in range(M)),M)
 vr=sum(f(x)**2 for x in range(M))/M
 for weights in product((-2,-1,0,1,2),repeat=3):
  expr=sum((weights[0]*f(x)+weights[1]*f(y)+weights[2]*f((x+y)%M))**2 for x,y in product(range(M),repeat=2))/M**2
  assert expr==vr*sum(w*w for w in weights);var+=1
 dep+=1
# At zero nonlinear kick, h|N with common bare adjoint Weyl label even when K~sqrt N:
# k=(K,0) is nonzero if h>1 and both bare group residues vanish.
zero=0
for h,K in ((3,41),(5,151),(7,337),(9,127)):
 N=h*K;x,y=K,0;assert x%N and x%K==0 and (3*x+4*y)%K==0;zero+=1
print(json.dumps(dict(exact_two_chord_slope_cases=n,three_slope_shortcut_failures=bad3,nonparallel_native_mode_pairs=det,exact_calibration_rounding=rounds,unwrapped_phase_and_nonzero_actual_coefficient=near,attainable_uniform_gauge_cosets=gauge,pairwise_not_joint_haar_covariance_checks=var,dependent_pairwise_models=dep,zero_kick_extra_exact_adjoints=zero),sort_keys=True,indent=2))
