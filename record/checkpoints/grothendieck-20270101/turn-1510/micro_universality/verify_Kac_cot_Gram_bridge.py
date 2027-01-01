#!/usr/bin/env python3
"""Finite exact/float controls for the same-port cot log repeated-return Gram."""
import json
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20270101)
counts={}; errs={}
def ck(t,a,b,tol=3e-10):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 if not np.isfinite(e) or e>tol: raise RuntimeError(f'{t} {e} > {tol}')
 counts[t]=counts.get(t,0)+1; errs[t]=max(errs.get(t,0),e)
def req(t,x):
 if not x: raise RuntimeError(t)
 counts[t]=counts.get(t,0)+1

# Exact rational, real and imaginary treated separately, all sign patterns.
for _ in range(360):
 m=int(rng.integers(1,21)); c=[F(int(rng.integers(-20,21)),int(rng.integers(1,21))) for _ in range(m)]
 gram=sum(min(j+1,k+1)*x*y for j,x in enumerate(c) for k,y in enumerate(c))
 tails=sum(sum(c[j:])**2 for j in range(m))
 req('exact_min_tail_Gram',gram==tails)
 req('exact_first_coherent_amplitude_domination',2*tails>=c[0]**2)

# True unitary monitor: independent determinant-eigenvalue trace comparisons
# on actual reflected U, not a phase expansion approximation.
for _ in range(72):
 n=int(rng.integers(2,17)); K=int(rng.integers(2,18))
 th=rng.uniform(-np.pi,np.pi,size=n); a=np.exp(1j*th)
 if _%3==0: a[:n//2]=a[0]
 U=np.diag(a); v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v); P=np.outer(v,v.conj())
 W=(np.eye(n)-P)@U; vd=v.copy(); b=np.zeros(K+1,complex)
 for k in range(1,K+1):
  b[k]=np.vdot(v,U@vd); vd=W@vd
 C=np.zeros((K+1,K+1),complex); power=np.zeros(K+1,complex);power[0]=1
 for k in range(1,K+1):
  power=np.convolve(power,b)[:K+1]; C[:,k]=power/k
 # Shifted uniform grid exactly integrates trigonometric polynomials given by
 # the phase differences divided by |1-e^{iφ}|². Avoid endpoints numerically.
 phi=2*np.pi*(np.arange(512)+.237)/512; zz=np.exp(1j*phi)
 weights=(2*np.pi/512)/(2*np.sin(phi/2)**2)
 for m in range(1,K+1):
  c=C[m,1:m+1]; tails=np.cumsum(c[::-1])[::-1]; g=4*np.pi*np.sum(np.abs(tails)**2)
  coeff=(1-zz[:,None]**np.arange(1,m+1))@c
  direct=np.sum(weights*np.abs(coeff)**2)
  ck('actual_cot_Gram_integral',g,direct,3e-9)
  req('actual_Kac_coefficient_domination',g+1e-12>=2*np.pi*abs(b[m])**2)
  for zeta in [np.exp(.242j),-1,np.exp(1.748j)]:
   R=np.eye(n)+(zeta-1)*P
   logcoef=np.dot(1-zeta**np.arange(1,m+1),c)
   true=-(np.trace(np.linalg.matrix_power(R@U,m))-np.sum(a**m))/m
   ck('determinant_log_update_coefficient',logcoef,true)
 # Determinant factor evaluated by actual rank-one reflected determinant.
 for r in [.17,.52,.79]:
  z=r*np.exp(.73j); zeta=np.exp(2.12j); G=np.vdot(v,np.linalg.solve(np.eye(n)-z*U,v)); B=1-1/G
  det=np.linalg.det(np.eye(n)-z*(np.eye(n)+(zeta-1)*P)@U)/np.linalg.det(np.eye(n)-z*U)
  ck('exact_rank_one_determinant_ratio',det,(1-zeta*B)/(1-B))

# Rare cluster lower density bounds directly at a range of h,N; exact Haar
# variance formula and positive measured local kernel at all sampled origins.
for N in [101,501,2001,10001,50001]:
 L=int(N/np.sqrt(np.log(N))); req('cluster_fraction_reduces',L<N)
 req('mark_sum_chebyshev',F(L*(N-L),N+1)<=L)
 for h in [.7,1.,2.,5.,10.]:
  r=np.exp(-h/N)
  delta=np.linspace(-h/(2*N)-N**-3,h/(2*N)+N**-3,81)
  Pker=(1-r*r)/((1-r)**2+4*r*np.sin(delta/2)**2)
  req('cluster_Poisson_lower',np.min(Pker)>=.5*N/h)
print(json.dumps({'status':'PASS','checks':counts,'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
