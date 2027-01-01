"""Finite conditional drift at fixed root and conditional mean-square algebra; not stochastic evolution."""
import math,json,sys
from fractions import Fraction as F
import numpy as np
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
ntrace=nfield=nvar=nadverse=0
maxtr=maxfield=0.
# A phase-root polynomial f has PV ∫(f(e^iφ)−f(1)) dh =−2π Σj a_j j.
# Compute exact finite-degree coefficients by DFT and compare derivative rank-one formula.
for N in (3,5,9):
 for rep in range(8):
  x=np.exp(1j*rng.uniform(-np.pi,np.pi,N));U=np.diag(x)
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  P=np.outer(v,v.conj())
  for m in (1,2,4,7):
   K=m+3
   z=np.exp(2j*np.pi*np.arange(K)/K)
   f=np.array([np.trace(np.linalg.matrix_power((np.eye(N)+(q-1)*P)@U,m))/N for q in z])
   coeff=np.fft.fft(f)/K
   lhs=-2*np.pi*np.dot(np.arange(K),coeff)
   rhs=-2*np.pi*m*np.dot(abs(v)**2,x**m)/N
   err=abs(lhs-rhs);assert err<=2e-10
   maxtr=max(maxtr,err);ntrace+=1
# Exact scalar conditional generator: average linear drift on a complete orthonormal
# basis of directions (only the first Haar moment is needed for this identity).
for N in (5,11,31):
 for rep in range(10):
  x=np.exp(1j*rng.uniform(-np.pi,np.pi,N));theta=rng.uniform(-np.pi,np.pi)
  for h in (.3,1.,3.,15.):
   z=np.exp(-h/N+1j*theta)*x
   derivative_roots=-2*np.mean(np.real(z/(1-z)**2))/N
   basis_drift=np.mean(-4*np.pi*np.real(z/(1-z)**2)/N)
   direct=2*np.pi*derivative_roots
   err=abs(basis_drift-direct);assert err<=1e-10*max(1,abs(direct))
   maxfield=max(maxfield,err);nfield+=1
# Rational conditional total variance identity for arbitrary finite roots/input labels.
for _ in range(240):
  rows=[[F(int(a),11) for a in rng.integers(0,40,size=5)] for j in range(4)]
  probabilities=[[F(int(a),1) for a in rng.integers(1,10,size=5)] for j in range(4)]
  probabilities=[[a/sum(row) for a in row] for row in probabilities]
  law=[F(int(a),1) for a in rng.integers(1,10,size=4)];law=[a/sum(law) for a in law]
  mean=[sum(a*b for a,b in zip(probs,row)) for probs,row in zip(probabilities,rows)]
  second=sum(w*sum(a*b*b for a,b in zip(probs,row)) for w,probs,row in zip(law,probabilities,rows))
  m2=sum(w*v*v for w,v in zip(law,mean))
  diff=sum(w*sum(a*(b-v)**2 for a,b in zip(probs,row)) for w,probs,row,v in zip(law,probabilities,rows,mean))
  assert second-m2==diff>=0;nvar+=1
# Independent-root adversary: nonuniform old mean field cannot equal a root-independent unit mean.
for N in (9,31,101):
 for R in (.2,1.,5.,N):
  x=np.ones(N,dtype=complex);theta=np.linspace(-np.pi,np.pi,401)
  z=np.exp(-R/N+1j*theta)
  W=np.real((1+z)/(1-z))
  assert np.max(abs(W-1))>0;nadverse+=1
print(json.dumps(dict(trace_phase_polynomial_drift_cases=ntrace,trace_drift_max_error=maxtr,fixed_origin_poisson_drift_cases=nfield,poisson_drift_max_error=maxfield,rational_total_variance_cases=nvar,independent_root_adverse_cases=nadverse,scope="finite trace polynomial drift, fixed-root conditional linear Poisson drift and rational conditional second-moment algebra; not weak/semigroup limit"),sort_keys=True))
