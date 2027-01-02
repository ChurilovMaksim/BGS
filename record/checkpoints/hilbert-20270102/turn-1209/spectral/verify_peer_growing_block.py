"""Referee gates: true unitary completion fibres, exact simplex/coordinate laws, noise."""
import json, math, itertools
from fractions import Fraction as F
import numpy as np
from scipy.linalg import block_diag, null_space, expm
rng=np.random.default_rng(20270102)
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 return q@np.diag(np.diag(r)/abs(np.diag(r)))
def trace(a):return sum(np.linalg.svd(a,compute_uv=False))
def op(a):return np.linalg.norm(a,2)
def polar(a):
 u,s,v=np.linalg.svd(a,full_matrices=False)
 return u@v
def sqrtpa(a):
 s,v=np.linalg.eigh((a+a.conj().T)/2)
 return (v*np.sqrt(np.maximum(s,0)))@v.conj().T
fibres=noise=simplex=tails=givens=0
worstnoise=worstorth=0.
for n in (3,5,8,12,17):
 for r in range(1,min(5,n)):
  for k in range(20):
   u=U(n); l=U(r);v=U(r);sl=block_diag(l,np.eye(n-r));sv=block_diag(v,np.eye(n-r))
   assert op((sl@u@sv)[r:,r:]-u[r:,r:])<1e-12
   assert max(abs(np.poly(sl@u@sv)-np.poly(sv@sl@u)))<1e-10
   fibres+=1
   h=U(n); x=1e-5*(h+h.conj().T); u1=expm(1j*x)@u
   b,d=u[:r,r:],u[r:,r:];b1,d1=u1[:r,r:],u1[r:,r:]
   delta=op(d-d1)
   b1=polar(b@b1.conj().T)@b1
   R,S=b.conj().T@b,b1.conj().T@b1
   assert abs(trace(b1@b.conj().T)-trace(sqrtpa(S)@sqrtpa(R)))<3e-7
   assert trace(b-b1) <= 2*r*math.sqrt(delta)+1e-10
   X,Y=np.vstack([b,d]),np.vstack([b1,d1])
   T=Y@X.conj().T+(np.eye(n)-Y@Y.conj().T)@(np.eye(n)-X@X.conj().T)
   q=polar(T); new=q@u
   worstnoise=max(worstnoise,float(op(new[r:,r:]-d1)))
   assert op(new[r:,r:]-d1)<3e-11
   assert trace(q-np.eye(n))<=7*(n*delta+2*r*math.sqrt(delta))
   noise+=1
for n in range(2,7):
 for h in itertools.combinations_with_replacement(range(-2,3),n):
  if sum(h): continue
  for p in (2,4,6,8):
   coeff=[1]+[0]*p
   for a in h:
    for j in range(1,p+1):coeff[j]+=a*coeff[j-1]
   mult=math.factorial(p)/math.prod(range(n,n+p))
   mom=0
   for b in itertools.combinations(range(p+n-1),n-1):
    a=tuple(j-i-1 for i,j in zip((-1,)+b,b+(p+n-1,)))
    mom+=math.prod(t**i for t,i in zip(h,a))
   assert mom==coeff[p] and mom>=0
   assert mom*mult <= max(abs(a) for a in h)**p+1e-13
   simplex+=1
for n in range(2,13):
 for k in range(1,9):
  mass=[math.comb(n,j)**k for j in range(n+1)]
  tail=list(itertools.accumulate(mass[::-1]))[::-1]
  assert all(tail[j]**2>=tail[j-1]*tail[j+1] for j in range(1,n))
  tails+=n-1
for k in range(100):
 t=rng.uniform(-np.pi,np.pi);a=rng.uniform(-np.pi,np.pi,4)
 phase=lambda x:np.diag(np.exp(1j*x))
 ref=phase(a[:2])@expm(1j*t*np.ones((2,2))/2)@phase(a[2:])
 target=abs(ref)
 assert abs(target[0,0]-target[1,1])+abs(target[0,1]-target[1,0])<1e-12
 gi=2*math.acos(min(1,target[0,0])); mid=expm(1j*gi*np.ones((2,2))/2)
 ratios=ref/mid
 made=np.diag(ratios[:,0]/ratios[0,0])@mid@np.diag(ratios[0,:])
 assert op(made-ref)<1e-10
 givens+=1
print(json.dumps(dict(givens_exact_parameterizations=givens,completion_fibre_pairs=fibres,
 polar_actual_matched_completions=noise,largest_exact_block_recovery_error=worstnoise,
 exact_simplex_coefficient_moments=simplex,discrete_survival_log_concavity_checks=tails),indent=2))
