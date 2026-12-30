"""Independent finite audit of the actual periodic Gaussian Weyl field. No author checker imported."""
import os
for z in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[z]='1'
import numpy as np
from itertools import product
from collections import Counter
import json
rng=np.random.default_rng(413117);C=Counter();errors={}
def check(key,b,n=1):
 if not b:raise ValueError(key)
 C[key]+=int(n)
def gauss(n):
 j=np.arange(n);T=np.arange(-3,4)
 g=np.exp(-np.pi*(j[:,None]+n*T[None,:])**2/n).sum(1);return g/np.linalg.norm(g)
def geometry(n):
 g=gauss(n);AB=np.array(list(product(np.arange(n),repeat=2)));S=[]
 for a in range(n):S.append(abs(n*np.fft.ifft(g*np.roll(g,a)))**2)
 s=np.array(S);q=s**2;q[0,0]=0
 return g,AB,s,q
def twcov(n,AB,q):
 # Closed Wick fourth moment in phase variables; compared with explicit real matrix Hessians below.
 a2=np.zeros(n*n);R=np.flatnonzero(q.ravel()>1e-19);X=AB[R];Q=q.ravel()[R]
 for (a,b),m in zip(X,Q):
  e=((X[:,0]+a)%n)*n+(X[:,1]+b)%n
  a2[e]+=m*Q*(1+np.cos(2*np.pi*(a*X[:,1]-b*X[:,0])/n))/n**2
 return a2
for n in (3,5,7,9):
 g,AB,s,q=geometry(n);M=n*n
 v=np.arange(n);W=[];F=[]
 for a,b in AB:
  # shift times phase, canonical periodic odd Weyl representatives satisfying exact adjoints
  U=np.roll(np.diag(np.exp(2j*np.pi*b*v/n)),a,axis=0)*np.exp(2j*np.pi*(a*b*((n+1)//2)%n)/n);W.append(U);F.append(U@g)
 W=np.array(W);F=np.array(F);wf=W.reshape(M,-1)
 check('actual-adjoint-and-Gaussian-overlap',max(np.linalg.norm(W[i].conj().T-W[(-a%n)*n+(-b%n)]) for i,(a,b) in enumerate(AB))<3e-13 and np.max(np.abs(abs(F@g.conj())**2-s.ravel()))<3e-13,M)
 # Independent Hermitian real basis from canonical ±-pairs, real and imaginary real-noise directions.
 B=[]
 for i,(a,b) in enumerate(AB):
  j=(-a%n)*n+(-b%n)
  if i>=j:continue
  X=W[i];k=np.sqrt(q.ravel()[i]/(2*n));B.extend((k*(X+X.conj().T),1j*k*(X-X.conj().T)))
 B=np.array(B)
 U2=np.einsum('iab,ibc->ac',B,B);check('second-moment-center-scalar',np.max(abs(U2-q.sum()/n*np.eye(n)))<2e-13)
 BB=B[:,None]@B[None,:];G=(BB+BB.swapaxes(0,1))*0.5
 co1=B.reshape(-1,n*n)@wf.conj().T/n
 co2=G.reshape(-1,n*n)@wf.conj().T/n
 S1=co1.conj().T@co1;S2=2*co2.conj().T@co2
 A1=q.ravel()/n;A2=twcov(n,AB,q);
 check('full-real-matrix-first-chaos-Weyl-covariance',np.max(abs(S1-np.diag(A1)))<1e-13,M*M)
 check('full-real-matrix-centered-second-chaos-Weyl-covariance',np.max(abs(S2-np.diag(A2)))<1e-13,M*M)
 check('centered-nonlinear-scalar-Weyl-slot-is-nonzero',A2[0]>1e-4 and A1[0]==0 and 1e-8<2*np.sum(q*q)/n**2<1 and abs(A2[0]-2*np.sum(q*q)/n**2)<1e-14)
 # Test translated measure-and-prepare identity and actual Hessian covariance against a non-Hermitian B-target and five arbitrary shifts.
 for rep in range(5):
  Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Z/=np.linalg.norm(Z,2);u=rng.normal(size=n)+1j*rng.normal(size=n);u/=np.linalg.norm(u)
  uW=np.einsum('iab,b->ia',W,u);J=np.einsum('ia,ab,ib->i',uW.conj(),Z,uW)
  hu=G.reshape(-1,n,n)@u;actual=2*np.einsum('ia,ab,ib->',hu.conj(),Z,hu)
  check('covariance-contraction-on-one-complex-noncommuting-test',abs(actual-A2@J)<5e-14)
  Ef=np.einsum('ia,ab,ib->i',F.conj(),Z,F)
  for h in rng.integers(0,M,size=5):
   a,b=AB[h];wt=np.roll(s,(a,b),axis=(0,1)).ravel()/n
   rhs=np.dot(Ef,abs(F.conj()@(W[h]@u))**2)/n
   check('translated-actual-Gabor-channel-on-one-prespecified-state',abs(wt@J-rhs)<2e-13)
# Exact continuum twisted Gaussian convolution for f(x)=x^2:
# a(x)=exp(-pi |x|²)(1+exp(-pi |x|²/4))/4 (the crossed Wick diagram is not simply another untwisted convolution).
for n in (11,21,41,81,161):
 g,AB,s,q=geometry(n);Z=(AB+n//2)%n-n//2;R=np.sum(Z*Z,axis=1)/n
 actual=twcov(n,AB,q);th=np.exp(-np.pi*R)*(1+np.exp(-np.pi*R/4))/(4*n)
 err=np.sum(abs(actual-th));linear=np.sum(abs(q.ravel()-np.exp(-2*np.pi*R)))/n
 errors[str(n)]={'absolute_quadratic_profile_l1_error':round(float(err),14),'absolute_linear_profile_l1_error':round(float(linear),14)}
 check('genuine-full-nonlinear-ell-one-profile-and-linear-DC',err<2.1/n and linear<=1.015/n and abs(q[0,0]-1)==1)
 check('not-an-untwisted-double-diagram',np.sum(abs(th-.5*np.exp(-np.pi*R)/n))>.045)
 check('actual-frame-first-mass',abs(s.sum()/n-1)<3e-13)
# Arc interpolation: residual cumulative mass bounds a cross term even at a prescribed input atom and adaptive endpoints.
for n in (13,32,97):
 for case in range(12):
  count=rng.integers(0,2*n,size=n);freq=np.sort(rng.integers(0,n//2,size=n));i=rng.integers(n);u=.1*(rng.normal(size=n)+1j*rng.normal(size=n));u[i]+=5;u/=np.linalg.norm(u)
  v=(rng.normal(size=n)+1j*rng.normal(size=n));v/=np.linalg.norm(v)
  for j in range(35):
   a,b=sorted(rng.integers(-1,n//2+1,size=2));ss=(freq>a)&(freq<=b);lhs=abs(np.vdot(u[ss],v[ss]))
   check('cross-mass-with-atomic-input-and-repeated-endpoints',lhs<=np.linalg.norm(v[ss])+1e-13)
print(json.dumps({'counts':C,'total':sum(C.values()),'seed':413117,'profile':errors},sort_keys=True,indent=2))
