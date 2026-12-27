"""Finite exact/rational and numerical complex-character controls for plateau Wiener budget."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
from fractions import Fraction as Q
import numpy as np
import json
rng=Random(892289)
ct={'exact_plateau':0,'complex_plateau':0,'positive_approx':0,'physical_axis':0}
# Exact rational finite character table on Boolean modules.
for D in (4,8,16):
  for _ in range(100):
    K=rng.randint(1,7);vs=[rng.randrange(D) for j in range(K)];x=0
    for v in vs:x^=v
    f=[Q(rng.randint(-6,6),4) for j in range(D)]
    for v in set(vs)|{0}:f[v]=Q(1)
    a=[sum(f[j]*((-1)**((j&t).bit_count()%2)) for j in range(D))/D for t in range(D)]
    A=sum(map(abs,a))
    assert A>=1 and (1-f[x])**2<=8*K*K*A*(A-1)
    ct['exact_plateau']+=1
# Genuine odd cyclic/composite character tables, complex arbitrary cutoff
# profiles, random phase-increment sums; numerical DFT in a finite test.
for N in [9,15,21,25,27,41,81]:
  for r in [1,2]:
    shp=(N,)*r
    for _ in range(30):
      K=rng.randint(2,7)
      vs=[tuple(rng.randrange(N) for _ in range(r)) for j in range(K)]
      x=tuple(sum(v[i] for v in vs)%N for i in range(r))
      f=np.array([rng.random()+1j*rng.random() for j in range(N**r)]).reshape(shp)
      f[(0,)*r]=1
      for v in vs:f[v]=1
      if x not in vs and x!=(0,)*r:f[x]=0
      a=np.fft.fftn(f)/(N**r)
      A=np.abs(a).sum()
      assert A>=1-1e-12
      assert abs(1-f[x])**2<=8*K*K*A*max(A-1,0)+1e-9
      ct['complex_plateau']+=1
    # Positive-definite approximate plateaus (probability Fourier weights).
    for _ in range(24):
      w=np.array([rng.random() for j in range(N**r)]).reshape(shp);w/=w.sum()
      f=np.fft.ifftn(w)*(N**r)
      K=rng.randint(2,7);vs=[tuple(rng.randrange(N) for j in range(r)) for _ in range(K)]
      x=tuple(sum(v[i] for v in vs)%N for i in range(r))
      eps=max(abs(1-f[v]) for v in vs)
      assert abs(1-f[x])**2<=2*K*K*eps+1e-10
      ct['positive_approx']+=1
# Physical step length and support excursion, exact rational scale toy
# (the tiny literal scale is not numerically approximated).
for N in [10001,100003,1000001,10000001]:
  for r in [Q(1,100),Q(1,1000),Q(1,10000)]:
    for R in [2*r,5*r,Q(1,5)]:
      if N*r<8:continue
      v=int(r*N/2);K=int(R*N/v)+1;x=K*v
      assert r*N/4<=v<=r*N/2 and R*N<x<N/2 and K<=4*R/r+2
      ct['physical_axis']+=1
print(json.dumps(ct,sort_keys=True));print('PASS: finite plateau Fourier inequalities only, no broad norm impossibility asserted.')
