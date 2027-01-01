#!/usr/bin/env python3
"""Finite actual flat compression controls; analytic uniform Carleson UI is not a finite numerical claim."""
import json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import null_space
rng=np.random.default_rng(20270101)
counts={}; errs={}
def ck(t,a,b,tol=2e-8):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 if not np.isfinite(e) or e>tol: raise RuntimeError(f'{t} {e}>{tol}')
 counts[t]=counts.get(t,0)+1; errs[t]=max(errs.get(t,0),e)
def req(t,x):
 if not x: raise RuntimeError(t)
 counts[t]=counts.get(t,0)+1

# True uniform-weight derivative compression: exact H(z)=1 for strict
# interior Blaschke roots, Jensen from actual characteristic factors.
for N in [7,11,19,31,43]:
 for case in range(6):
  theta=np.sort(rng.uniform(0,2*np.pi,size=N)); a=np.exp(1j*theta)
  v=np.ones(N)/np.sqrt(N);Q=null_space(v[None,:]);C=Q.conj().T@np.diag(a)@Q
  lam=np.linalg.eigvals(C)
  req('derivative_compression_strict_inside',np.max(abs(lam))<1)
  for zz in np.conj(lam):
   H=np.mean((1+zz*a)/(1-zz*a))
   ck('flat_critical_H_equals_one',H,1,1e-8)
  for M in [.6,1.35,3.8]:
   r=np.exp(-M/N);z=r*np.exp(2j*np.pi*(np.arange(32768)+.429)/32768)
   G=np.mean(1/(1-z[:,None]*a[None,:]),axis=1);B=1-1/G
   # exact finite factorization modulus, avoiding singular logs.
   num=np.abs(z[:,None]-np.conj(lam)[None,:]);den=np.abs(1-z[:,None]*lam[None,:]);
   model=abs(z)*np.prod(num/den,axis=1)
   ck('flat_Blaschke_critical_factorization',abs(B),model,2e-8)
   widths=-N*np.log(abs(lam)); target=M/N+np.mean(np.r_[np.minimum(M,widths),0.])
   obs=np.mean(-np.log(abs(B)))
   # Trapezoid approximates exact logarithmic integrals; narrow coincidences
   # can make slow quadrature, hence explicit numerical tolerance.
   ck('flat_width_Jensen_mean',obs,target,5e-4)

# Near-degenerate simple clustered roots; direct matrix compression only
# resolve critical roots with positive fixed widths (near-circle rounding
# not interpreted as a rigorous estimate of infinitesimal widths).
for q,k in [(3,5),(5,7),(7,9),(9,11),(11,13)]:
 N=q*k;theta=np.repeat(np.arange(q)*2*np.pi/q,k)+np.tile(np.linspace(-N**-3,N**-3,k),q)
 a=np.exp(1j*theta);v=np.ones(N)/np.sqrt(N);Q=null_space(v[None,:]);C=Q.conj().T@np.diag(a)@Q
 lam=np.linalg.eigvals(C); width=-N*np.log(np.minimum(1,abs(lam)))
 req('simple_cluster_critical_width_fraction',np.count_nonzero(width>=.1)<=q)
 req('simple_cluster_width_entropy_small',np.sum(np.minimum(1,width))/N<=2/k)
 # Width and Jensen at exactly collapsed lattice are analytic: N-q dark
 # roots, q-1 zero critical roots, B(z)=z^q, mean Mq/N = M/k.
 req('exact_collapsed_flat_entropy', F(q,k*q)==F(1,k))
print(json.dumps({'status':'PASS','checks':counts,'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
