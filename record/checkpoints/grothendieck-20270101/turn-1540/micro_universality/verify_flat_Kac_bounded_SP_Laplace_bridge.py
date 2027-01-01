#!/usr/bin/env python3
"""Finite radial determinant and coherent Laplace bridge controls."""
import numpy as np
import json
from scipy.integrate import quad_vec
from numpy.polynomial.laguerre import laggauss
rng=np.random.default_rng(20270101)
counts={}; errs={}
def ck(t,a,b,tol=2e-10):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 if not np.isfinite(e) or e>tol: raise RuntimeError(f'{t} {e}>{tol}')
 counts[t]=counts.get(t,0)+1; errs[t]=max(errs.get(t,0.),e)
def req(t,x):
 if not x: raise RuntimeError(t)
 counts[t]=counts.get(t,0)+1

nodes,weights=laggauss(72)
for n in [9,19,41,97]:
 for case in range(5):
  if case==0: a=np.exp(2j*np.pi*np.arange(n)/n)
  elif case==1: a=np.ones(n,dtype=complex)
  else: a=np.exp(1j*rng.uniform(-np.pi,np.pi,size=n))
  if case==2:a[:n//2]=a[1]
  for h in [1.,4.,13.]:
   z=np.exp(-h/n+2j*np.pi*(np.arange(512)+.237)/512)
   zlam=z[:,None]*a[None,:]
   M=np.mean(zlam/(1-zlam),axis=1); B=M/(1+M)
   def logA(u):return np.sum(np.log1p(-zlam)-np.log1p(-np.exp(-u/n)*zlam),axis=1)
   for u in [.1,1.,3.,7.]:
    LA=logA(u)
    q,_=quad_vec(lambda t: -np.mean(np.exp(-t/n)*zlam/(1-np.exp(-t/n)*zlam),axis=1),0,u,epsabs=2e-10,epsrel=2e-10)
    ck('exact_log_radial_integral',LA,q,2e-9)
    req('radial_log_error_L1',np.mean(abs(LA+u*M)) <= u*u/(4*h)+1e-10)
    A=np.exp(LA);expM=np.exp(-u*M)
    req('weighted_pair_exp_L2_bound',np.mean(abs(np.exp(-u)*(A-expM))**2) <= np.exp(-u)*u*u/(2*h)+1e-10)
    req('normalized_SP_bounded',np.max(np.exp(-u)*abs(A)**2)<=1+1e-10)
   # Integrate the exact coherent transform (ordinary Gauss quadrature of
   # a bounded analytic radial product); numerical check of its analytic bound.
   C=sum(w*(np.exp(logA(u))-1) for u,w in zip(nodes,weights))
   req('coherent_Laplace_L2_bound',np.sqrt(np.mean(abs(B+C)**2))<=2*np.sqrt(2)/np.sqrt(h)+1e-8)
print(json.dumps({'status':'PASS','checks':counts,'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
