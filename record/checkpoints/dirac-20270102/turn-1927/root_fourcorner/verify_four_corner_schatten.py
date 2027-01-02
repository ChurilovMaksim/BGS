#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from math import pi
import numpy as np
rng=np.random.default_rng(20270102)
assert 5829**181 < 25**100*1000**181
checks={'exact_cycle':0,'half_density_jacobian':0,'positive_spectrum':0,'moments':0,'guard_gamma':1}
maxerr={'cycle':0.,'jacobian':0.}; asym=[]
# independent discrete four-corner summation, not merely equality to a precomputed K.
for n in [2,3,5,7,9]:
 for trial in range(6):
  rho=np.exp(rng.normal(size=(n,n))*.2);w=rng.random((n,n));phi=rng.normal(size=(n,n));freq=rng.uniform(0,20)
  A=w*np.sqrt(rho);T=A*np.exp(2j*pi*freq*phi); K=T@T.conj().T
  direct=0j
  for i in range(n):
   for j in range(n):
    for k in range(n):
     for l in range(n):
      m0=rho[i,k]*rho[j,l];jac=rho[j,k]*rho[i,l]/m0
      half=np.sqrt(jac)*m0
      exact=np.sqrt(rho[i,k]*rho[j,l]*rho[j,k]*rho[i,l]);assert abs(half-exact)<1e-12;checks['half_density_jacobian']+=1
      maxerr['jacobian']=max(maxerr['jacobian'],abs(half-exact))
      jxy=phi[i,k]+phi[j,l]-phi[j,k]-phi[i,l]
      direct+=w[i,k]*w[j,l]*w[j,k]*w[i,l]*half*np.exp(2j*pi*freq*jxy)
  e=abs(direct-np.trace(K@K)); assert e<1e-8
  maxerr['cycle']=max(maxerr['cycle'],float(e));checks['exact_cycle']+=1
  assert np.min(np.linalg.eigvalsh(K))>-1e-10;checks['positive_spectrum']+=1
# explicit smooth nonconstant real area density and compact cosine^4 apodization on [0,1]^2.
for eps in [0.,.17,.35]:
 n=640
 x=(np.arange(n)+.5)/n; u=x[:,None];s=x[None,:]
 rho=1+eps*np.sin(2*pi*u)*np.cos(2*pi*s)
 phi=u*s+eps*(1-np.cos(2*pi*u))*np.sin(2*pi*s)/(4*pi*pi)
 w=np.sin(pi*u)**4*np.sin(pi*s)**4
 # finite Riemann spectrum of the operator using midpoint quadrature at resolution >> frequency.
 row=[]
 for N in [16,32,64,128]:
  T=w*np.sqrt(rho)*np.exp(2j*pi*N*phi)/n
  ev=np.linalg.eigvalsh(T@T.conj().T).clip(0)
  ratios=[]
  for k in range(2,6):
   expected=np.mean(w**(2*k)*rho)
   res=N**(k-1)*sum(ev**k)/expected; ratios.append(float(res));assert res>0 and res<1.6;checks['moments']+=1
  row.append([N,ratios])
 # Strong trend, not impose exact asymptotic on finite discretizations.
 assert max(abs(1-r) for r in row[-1][1]) < max(abs(1-r) for r in row[0][1]); asym.append({'epsilon':eps,'scaled_trace_ratios':row})
print(json.dumps({'status':'PASS','checks':checks,'max_error':maxerr,'smooth_controls':asym,'scope':'finite quadrature and exact half-density algebra, not literal long orbit asymptotics'},indent=2,sort_keys=True))
