#!/usr/bin/env python3
"""Finite arithmetic and Hilbert-space checks for projective anchor/product lemma.
No simulation of native holonomies or full analytic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import numpy as np

def ck(x,msg):
 if not x: raise AssertionError(msg)
# Exact lattice word and character-cycle congruence arithmetic.
ck(tuple(7*int(i==0)-3*v+9*int(i==1) for i,v in enumerate((2,3)))==(1,0),'basis lattice word')
for q in range(2,81):
 for a,b in product(range(q),repeat=2):
  if (2*a+2*b)%q==0 and (2*a+4*b)%q==0:
   ck((2*a)%q==(2*b)%q==0,'half torsion only')
print('PASS exact lattice word and projective half-char congruences q=2..80')
rng=np.random.default_rng(20261227)
for r,k in [(2,3),(3,4),(4,5)]:
 for _ in range(40):
  S=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]
  X=[rng.normal(size=k)+1j*rng.normal(size=k) for j in range(r)]
  X=[x/np.linalg.norm(x) for x in X]; c=np.array([np.vdot(x,S@x) for x in X]);xi=np.exp(1j*rng.uniform(-np.pi,np.pi));err=2-2*np.real(np.conj(xi)*np.prod(c))
  ck(all(2-2*abs(z)<=err+1e-12 for z in c),'factor phase minimization')
  # Projection onto tensor scalar reference, exact factor-product overlap bound.
  ov=np.array([abs(x[0])**2 for x in X]);ck(1-np.prod(ov)<=np.sum(1-ov)+1e-12,'scalar factor projection')
print('PASS 120 finite product phase-optimization and scalar-projection diagnostics')
