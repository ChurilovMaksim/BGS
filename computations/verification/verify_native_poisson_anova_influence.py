#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools as it
import json
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(20261230)
cnt={}
def hit(k,n=1): cnt[k]=cnt.get(k,0)+n
def grid(K):
    return np.exp(2j*np.pi*(np.arange(K)+.271)/K)
def phi(t,z):
    return (t+z)/(1+t*z)
def close(a,b,tol=3e-7):
    assert np.max(np.abs(a-b))<=tol*(1+np.max(np.abs(b))), (a,b)
def randU(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*np.diag(r)/np.abs(np.diag(r))
def F(U,r,z,w):
    S=z*np.asarray(w)[..., :,None]*U
    I=np.eye(len(U))
    return np.linalg.det(r*I-S)/np.linalg.det(I-r*S)
def avgH(U,s,z,w):
    S=s*z*np.asarray(w)[..., :,None]*U
    return np.trace(np.linalg.inv(np.eye(len(U))-S),axis1=-2,axis2=-1)/len(U)
# Exact scalar recession kernels, check actual monotonicity and uniform lower.
for r,t,x in it.product([Q(i,12) for i in range(1,12)],repeat=3):
    x*=r*r
    h=(1-x)/(1-t*t*x)
    assert (1-r*r)/(1-t*t*r*r)<=h<=1
    assert (1-x)==(1-t*t*x)*h
    hit("exact_recession")
for q0 in [Q(i,20) for i in range(1,21)]:
 for x in [Q(i,20) for i in range(1,20)]:
  for K in range(1,10):
    L=1+sum(q0**j*x**j for j in range(1,K+1))
    v=Q(0)
    for _ in range(K): v=q0*(1-x+x*v)
    assert (1-x)+x*v==(1-x)*L
    hit("exact_schur_gaps")
# Exact support ANOVA on finite product space and exact random mask weighting.
for n in range(1,6):
 for sample in range(20):
  f=rng.integers(-9,10,size=(2,)*n)
  values={}
  for bits in it.product([0,1],repeat=n):
    a=f.copy()
    # Walsh characters, exact integer coefficients /2**n
    for i,b in enumerate(bits):
      if b:
       shape=[1]*n; shape[i]=2
       a=a*np.array([1,-1]).reshape(shape)
    values[bits]=Q(int(a.sum()),2**n)**2
  total=sum(values.values()); rest=sum(v for k,v in values.items() if any(k))
  assert total==Q(int((f*f).sum()),2**n)
  influence=sum(sum(k)*v for k,v in values.items())
  multi=sum(max(0,sum(k)-1)*v for k,v in values.items())
  assert influence-rest==multi
  for q in [Q(0),Q(1,3),Q(2,3),Q(1)]:
    pgf=sum(v*q**sum(k) for k,v in values.items())
    # reset coordinates are eliminated by conditional projection
    check=Q(0)
    for m in it.product([0,1],repeat=n):
      check+=q**(n-sum(m))*(1-q)**sum(m)*sum(v for k,v in values.items() if not any(a*b for a,b in zip(k,m)))
    assert pgf==check
    hit("exact_mask")
# Möbius variance and scaled law comparisons, with explicit adverse scalar.
z=grid(16384)
for _ in range(220):
 t=rng.uniform(.08,.82); mu=rng.uniform(.02,.85)*np.exp(1j*rng.uniform(-np.pi,np.pi))
 u0,u1=rng.normal(size=2)+1j*rng.normal(size=2)
 f=lambda w:(u0+u1*w)/(1-mu*w)
 full=(1-t*t)*abs(u1+mu*u0)**2/(abs(1-mu*t)**2*(1-abs(mu)**2))
 close(np.mean(abs(f(phi(t,z))-f(t))**2),full,5e-11)
 for q in [0,.17,.5,.89,1]:
  t1=t**q;t2=t**(1-q)
  rho=t2*t2*(1-t1*t1)/(1-t*t)*(1-abs(mu)**2)/(1-t2*t2*abs(mu)**2)
  assert -1e-14<=rho<=q+1e-14
  obs=np.mean(abs(f(t2*phi(t1,z))-f(t))**2)
  close(obs,rho*full,5e-10)
  hit("mobius_and_scaled")
  if .2<q<.8 and abs(obs-q*full)>1e-4:hit("wrong_equal_variance_rejected")
# Actual determinant ANOVA, rank-one resolvent singleton formulas, full mask comparisons.
for n in [2,3]:
 K=48 if n==2 else 32
 zgrid=grid(32)
 for U in [np.eye(n),np.roll(np.eye(n),1,axis=0),*([randU(n) for _ in range(3)])]:
  r,t=.35,.42
  bgrid=phi(t,grid(K))
  W=np.stack(np.meshgrid(*([bgrid]*n),indexing='ij'),axis=-1)
  for origin in zgrid:
   f=F(U,r,origin,W)
   close(abs(f),1,1e-10)
   f0=F(U,r,origin,np.full(n,t))
   close(f.mean(),f0,5e-6)
   h={}
   for bits in it.product([0,1],repeat=n):
    v=f
    for j,b in enumerate(bits):
      if b: v=v-v.mean(axis=j,keepdims=True)
      else: v=v.mean(axis=j,keepdims=True)
    h[bits]=np.mean(abs(v)**2)
   close(sum(h.values()),1,1e-10)
   close(h[(0,)*n],abs(f0)**2,3e-6)
   A=r*t; C=t/r # choose b>a interior in singleton test (swap below if needed)
   # formula also algebraically works outside except numerator singular; choose alternate r>t
   rr,tt=.63,.49; AA=rr*tt;CC=tt/rr
   gA=np.diag(np.linalg.inv(np.eye(n)-AA*origin*U))
   gC=np.diag(np.linalg.inv(np.eye(n)-CC*origin*U))
   S=abs(F(U,rr,origin,np.full(n,tt)))**2
   for i in range(n):
    vv=np.full((512,n),tt,dtype=complex);vv[:,i]=phi(tt,grid(512))
    ff=F(U,rr,origin,vv)
    obs=np.mean(abs(ff-ff.mean())**2)
    den=tt*tt*abs(gA[i])**2-abs(gA[i]-1)**2
    assert den>0
    close(obs,S*(1-tt*tt)*abs(gC[i]-gA[i])**2/den,1e-10)
    hit("determinant_singleton")
   # Use one nontrivial q; actual mask integrated per origin vs scaled radial.
   q=.61
   pgf=sum(v*q**sum(k) for k,v in h.items())
   Ws=np.stack(np.meshgrid(*([t**(1-q)*phi(t**q,grid(K))]*n),indexing='ij'),axis=-1)
   sc=np.mean(abs(F(U,r,origin,Ws))**2)
   assert sc<=pgf+2e-5,(n,sc,pgf)
   hit("full_mask_finite_direction")
  # terminal influences bounds over origin: average exact all-support influences
  # recompute smaller ensemble quadrature
  I=0
  for origin in zgrid:
   f=F(U,r,origin,W)
   I+=sum(np.mean(abs(f-f.mean(axis=j,keepdims=True))**2) for j in range(n))/len(zgrid)
  low=n*(1-t*t)*(1-r*r)/(1-r*r*t*t); high=n*(1-t*t)
  assert low-2e-5<=I<=high+2e-5,(I,low,high)
  hit("terminal_influence_bounds")
# Poisson noisy exact mean and density variance bounds, and per-site derivative formula.
for n in [2,3]:
 K=48 if n==2 else 32
 for U in [np.eye(n),np.roll(np.eye(n),1,axis=0),randU(n),randU(n)]:
  u,s=.39,.33
  bgrid=phi(u,grid(K))
  W=np.stack(np.meshgrid(*([bgrid]*n),indexing='ij'),axis=-1)
  var=0;zgrid=grid(48)
  for origin in zgrid:
   H=avgH(U,s,origin,W)
   det=avgH(U,s,origin,np.full(n,u))
   close(H.mean(),det,2e-6)
   var+=np.mean((2*np.real(H-det))**2)/len(zgrid)
   hit("coarse_holomorphic_mean")
  upper=4*(1-u*u)*s*s/(n*(1-s*s)**2)
  assert var<=upper+1e-8
  hit("coarse_variance_bound")
assert cnt.get("wrong_equal_variance_rejected",0)>100
print(json.dumps(cnt,sort_keys=True))
