#!/usr/bin/env python3
"""Independent real-line strip Fourier, finite nonnormal MGF and first/last controls."""
import itertools,json
from collections import Counter
import numpy as np
from scipy.integrate import quad
G=np.random.default_rng(411055);C=Counter();E={}
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def err(x,k,t=1e-8):
 E[k]=max(abs(float(x)),E.get(k,0));ck(abs(x)<t,k)
def sech(z):
 s=1 if z.real>=0 else -1
 return 2*np.exp(-s*z)/(1+np.exp(-2*s*z))
for w,u0 in itertools.product([.03,.15,.41,1.3],[0,.1,.3,.5]):
 u=w*u0
 def prob(t):return sech(np.pi*(t+1j*u0)/2).real/2
 ck(all(prob(t)>0 for t in np.linspace(-12,12,101)),'strip_positive')
 for k in [0,1,2,4,11,26,40]:
  got=quad(lambda t:prob(t)*np.cos(k*w*t),-26,26,epsabs=2e-12,limit=800)[0]
  err(got-np.cosh(k*u)/np.cosh(k*w),'independent_shifted_strip_fourier',2e-8)
  if u>0 and k>0 and k*w<15:ck(abs(got-1/np.cosh(k*w))>1e-9,'wrong_unshifted_multiplier')
for n in [3,5,8,12]:
 for rep in range(5):
  U=np.linalg.qr(G.normal(size=(n,n))+1j*G.normal(size=(n,n)))[0];b=G.uniform(.01,.7,n);A=np.diag(-np.log1p(-b));T=np.diag(1-b)@U;z=np.linalg.eigvals(T);s=-np.log(abs(z));phase=z/abs(z)
  for m in [2,3,7,9]:
   sing=np.linalg.svd(np.linalg.matrix_power(T,m),compute_uv=False);depth=-np.log(sing)
   for eta in [.12,.4,1]:
    phi=lambda x:np.expm1(x)-x
    ck(sum(phi(eta*m*s))<=sum(phi(eta*depth)) +1e-8,'exponential_maj_nonnormal')
   F=sum(np.linalg.matrix_power(U,j).conj().T@A@np.linalg.matrix_power(U,j) for j in range(1,m+1));nu=np.linalg.eigvalsh(F);eta=.25
   got=quad(lambda t:(eta-t)*np.sum(nu**2*np.exp(t*nu)),0,eta,epsabs=1e-12)[0]
   err(got-np.sum(phi(eta*nu)),'two_F_trace_insertion')
   ww=.4;sh=s<=ww/2
   for k in [1,2,3]:
    tot=np.trace(np.linalg.matrix_power(np.linalg.inv(T).conj().T,k)-np.linalg.matrix_power(T,k))/(2*k*np.cosh(k*ww));low=np.sum(phase[sh]**k*np.sinh(k*s[sh])/(k*np.cosh(k*ww)));high=np.sum(phase[~sh]**k*np.sinh(k*s[~sh])/(k*np.cosh(k*ww)));err(abs(tot-low-high),'reciprocal_strip_shallow_deep')
for m in range(2,12):
 for rep in range(12):
  X=G.uniform(0,.1,m);v=np.prod(1+X)-1-X.sum();q=sum(X[i]*X[j]*np.prod(1+X[i+1:j]) for i in range(m) for j in range(i+1,m));err(q-v,'first_last_all_subsets')
print(json.dumps({'counts':dict(C),'error':E,'scope':'finite standalone diagnostics; no claimed native angular asymptotic from numerics'},indent=2))
