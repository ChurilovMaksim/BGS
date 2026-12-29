"""Balanced integral cutoff, residual Haar gradient and summable fourth-moment controls."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from scipy.special import j0
from math import factorial,comb
from fractions import Fraction as Q
from collections import Counter
import json
rng=np.random.default_rng(625720);c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
# Exact scalar fourth-moment inference and Lipschitz elementary estimates.
for n in range(5,35):
 for b in range(1,8):
  for xx in range(9*b):
   z=Q(xx,n);L=Q(b,n)
   if z*z<=L*L+4*L*z:ck(z<=5*L,'quadratic-fourth-Poincare-closure')
# Under Haar the sum of squared diagonal entries has mean one and exact
# variance 1/(N+1), from the exact fourth Haar tensor for two devices.
for n in range(2,63):
 e2=n*Q(2,n*(n+1))+n*(n-1)*Q(1,n*n-1)
 ck(e2-1==Q(1,n+1),'native-diagonal-norm-unbiased-variance')
# Finite forward bands, numerical Haar unitary paths and real tangent
# derivative paired in full HS, all labels free, repeated, or seam-clustered.
for n in (5,9,13,17,23):
 ns=8*n;h=np.arange(1,n+1);X=np.arange(ns)*n/ns;t=h/n;freq=np.sin(np.pi*t)**4*np.exp(.7j*h);aux=np.sin(np.pi*t)**6*np.sin(1.7*h);inv=lambda x,z:np.exp(2j*np.pi*x[...,None]*h/n)@z/n;g=inv(X,freq);l1=n*abs(g).mean()
 for trial in range(7):
  pts=(rng.integers(0,ns,n)*n/ns);pts[:trial%n]=pts[0]
  K=inv(pts[:,None]-X[None,:],freq);L=inv(pts[:,None]-X[None,:],aux);V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];W=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];v=np.diag(V);w=np.diag(W)
  read=lambda A,z:np.mean(j0(2*np.abs(np.sqrt(n)*z@A)))
  F=read(K,v)
  ck(abs(F-read(K,w))<=2*l1*np.linalg.norm(V-W,'fro')+1e-12,'global-Haar-HS-Lipschitz')
  ck(abs(F-read(L,v))<=2*np.linalg.norm(v)*n*np.abs(inv(X,freq-aux)).mean()+1e-12,'all-filter-origin-L1-extension')
  z=np.sqrt(n)*v@K;good=np.sum(abs(K)**2,axis=0)<=max(.1,np.median(np.sum(abs(K)**2,axis=0)));P=lambda z:z**2-2*z+2;P1=lambda z:2*z-2;dW=(W-W.conj().T)@V;d=np.diag(dW);dA=np.sqrt(n)*d@K;pre=2*np.real(np.mean(good*P1(abs(z)**2)*np.conj(z)*dA));pplus=np.mean(good*P(abs(z+1e-6*dA)**2));pminus=np.mean(good*P(abs(z-1e-6*dA)**2));ck(abs((pplus-pminus)/2e-6-pre)<1e-7,'real-tangent-polynomial-differentiation')
  bound=2*np.sqrt(n)*np.linalg.norm(np.mean(good*abs(P1(abs(z)**2)*z)*abs(K),axis=1))*np.linalg.norm(dW,'fro');ck(abs(pre)<=bound+1e-12,'columnwise-Lp-gradient-and-common-origin')
print(json.dumps(dict(sorted(c.items())),indent=2))
