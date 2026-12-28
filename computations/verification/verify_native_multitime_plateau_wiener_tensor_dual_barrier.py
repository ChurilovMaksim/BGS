"""Finite circle witness and nonfactorized exact/approximate tensor plateau controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
import numpy as np
from random import Random
import json
rng=Random(89222)
ct={'circle':0,'composite_character':0,'tensor_exact':0,'tensor_approx':0,'nonfactorized':0}
for K in [1,2,3,4,7,10,20,50,100,1000,10000]:
  t=1/(200*K*K)
  th=np.concatenate((np.linspace(-np.pi,np.pi,40001),np.linspace(-1/K,1/K,2001)))
  z=.5*(1+np.exp(1j*th))-t*np.exp(1j*K*th)
  assert np.max(np.abs(z)) <= 1-t/2+1e-12
  ct['circle']+=len(th)
for N in [9,15,21,25,27,41,81,123]:
  for K in range(1,21):
    t=1/(200*K*K);v=rng.randrange(1,N)
    z=np.exp(2j*np.pi*v*np.arange(N)/N)
    assert np.max(np.abs(.5*(1+z)-t*z**K))<=1-t/2+1e-12
    ct['composite_character']+=N
for N in [5,7,9,15]:
  for h in [1,2,3]:
    for _ in range(14):
      v=1;K=2;Kv=2;A={0,1};B={0,1,3,4}
      t=Q(1,200*K*K);eps=Q(rng.randint(1,5),1000)
      values={}
      approx={}
      for x in product(range(N), repeat=h):
        inner=all(a in A for a in x); outer=any(a not in B for a in x)
        # Entirely arbitrary values on allowed but nonplateau full tuples.
        f=Q(1) if inner else (Q(0) if outer else Q(rng.randint(-6,6),4))
        values[x]=f
        approx[x]=f+eps*rng.choice((-1,0,1)) if inner or outer else f
      def dual(vals):
        s=Q(0)
        for x in product([0,v,Kv],repeat=h):
          c=Q(1)
          for a in x:c*=(-t if a==Kv else Q(1,2))
          s+=c*vals[x]
        return s
      assert dual(values)==1
      assert abs(dual(approx)-1)<=eps*(1+t)**h
      for vals,approx_flag in [(values,False),(approx,True)]:
        ar=np.array([float(x) for x in vals.values()]).reshape((N,)*h)
        norm=np.abs(np.fft.fftn(ar)/(N**h)).sum()
        assert norm+1e-10>=abs(float(dual(vals)))/(1-float(t)/2)**h
        ct['tensor_approx' if approx_flag else 'tensor_exact']+=1
      if h>=2:ct['nonfactorized']+=1
print(json.dumps(ct,sort_keys=True));print('PASS: finite universal-mask dual bounds only, not a native trajectory-gap theorem.')
