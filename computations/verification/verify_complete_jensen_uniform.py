#!/usr/bin/env python3
"""Independent controls for the uniform-macro Poletsky/quantile realization."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise SystemExit('Requires Python assertion checks.')
import json, math
import numpy as np
from collections import Counter
rng=np.random.default_rng(34975288); C=Counter(); worst={}
for bins in (2,3,7):
 for draw in range(5):
  breaks=np.r_[0,np.sort(rng.uniform(size=bins-1)),1.0]; width=np.diff(breaks)
  levels=rng.uniform(.02,3,bins); levels/=np.dot(width,levels)
  cumulative=np.r_[0,np.cumsum(width*levels)]; jumps=levels-np.roll(levels,1); zeta=np.exp(2j*np.pi*breaks[:-1]);
  for n in (11,29,53,97):
   qq=(np.arange(n)+.5)/n; ids=np.searchsorted(cumulative,qq,side='right')-1; q=np.exp(2j*np.pi*(breaks[ids]+(qq-cumulative[ids])/levels[ids]));
   for y in (.03,.2,.7,1.3,4,11):
    rad=np.exp(-2*np.pi*y/n); aa=np.r_[breaks[:-1],rng.uniform(size=33)]; w=rad*np.exp(2j*np.pi*aa); true=1j*np.pi-np.log(1-w[:,None]/zeta)@jumps
    emp=1j*np.pi*((q+w[:,None])/(q-w[:,None])).mean(1); bound=np.pi*np.pi/(n*np.sinh(2*np.pi*y/n)); ratio=np.abs(emp-true)/bound; assert ratio.max()<1+1e-10; C['originwise_discontinuous_quantile_bounds']+=len(aa); worst['largest_error_over_bound']=max(worst.get('largest_error_over_bound',0),float(ratio.max()))
for m in (3,9,27):
 L=3**8; a=np.arange(L)/L; zz=1j*np.pi*np.ones(L); N=(L-1)//2
 for j in range(3):
  mask=(a>=j/3)&(a<(j+1)/3); coeff=rng.normal(size=4)+1j*rng.normal(size=4); coeff/=np.abs(coeff).sum(); zz[mask]+=sum(z*np.exp(2j*np.pi*k*m*a[mask]) for k,z in enumerate(coeff,1));
 fc=np.fft.fft(zz)/L; gj=np.fft.fft(zz.imag/np.pi)/L; assert abs(fc[0]-1j*np.pi)<1e-12; neg=np.fft.ifft(np.r_[np.zeros(N+1),fc[N+1:]])*L; H=np.fft.ifft(np.r_[1j*np.pi,2j*np.pi*gj[1:N+1],np.zeros(N)])*L; assert np.max(np.abs(H-zz+neg+neg.conj()))<1e-11; C['exact_fourier_projection_sites']+=L
for v in (.02,.11,.4,.73,.996):
 for s in (.05,.3,1,1.9,8):
  for d in (-4,.3,7):
   for y in (.53,1.3,2.7,9):
    exact=d+np.pi*s/np.tan(np.pi*(v-1j*s*y)); assert abs(exact-(d+1j*np.pi*s))<=min(1/y,2*np.pi*s/np.expm1(2*np.pi*y*s))+1e-13
    z=0.26+1j*.48; b=0.75-1j*.2; k=np.arange(-4400,4401); loc=(k+v)/s
    approx=((z-b)/((loc-z)*(loc-b))).sum(); ex=np.pi*s/np.tan(np.pi*(v-s*z))-np.pi*s/np.tan(np.pi*(v-s*b)); assert abs(approx-ex)<2.1*abs(z-b)*s*s/4400
    C['cotangent_residue_difference_tests']+=1
print(json.dumps({'proof_scope':'Finite independent controls only; no simulation of Poletsky density or native BGS.', 'counts':dict(C),'stats':worst},sort_keys=True,indent=2))
