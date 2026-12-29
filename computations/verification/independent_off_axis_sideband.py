#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math, json, itertools as it
from collections import Counter
import numpy as np
import scipy.linalg as la
from scipy.special import j1,sici
from scipy.optimize import brentq
C=Counter();a=.125;l=1.5
def ck(b,key):
 if not b:raise AssertionError(key)
 C[key]+=1
def w(t):return 16*np.maximum(0,1-4*np.abs(t-1.5))**2
def expected(s,t):return 1j*j1(2*s*t)*max(0.,1-abs(t-l)/a)
# Integrate the *original* density and modulator directly; do not use Fourier
# triangles in the integrand. The truncation loses at most 4/(pi*a*R) mass.
R=5000.;dx=.125;xx=np.arange(-R,R+dx/2,dx);weights=a/(2*np.pi)*np.sinc(a*xx/(2*np.pi))**2*dx;weights[[0,-1]]/=2;c=np.cos(l*xx)
for s,t in it.product([-1.9,-.31,0,.26,1.3],[1.26,1.375,1.415,1.5,1.559,1.625,1.72]):
 val=np.dot(weights,np.exp(1j*t*(xx+2*s*c)));ck(abs(val-expected(s,t))<4/(np.pi*a*R)+3e-9,'direct unexpanded Fourier integral, including both sideband edges')
# CDF via sine integral and rational removable zero; inversion by bracketing.
def cdf(x):return .5 if x==0 else .5+(sici(a*x)[0]-(1-np.cos(a*x))/(a*x))/np.pi
def quant(k):
 pos=[]
 for i in range(k//2,k):
  p=(i+.5)/k;hi=1.
  while cdf(hi)<p:hi*=2
  y=brentq(lambda z:cdf(z)-p,0.,hi,xtol=1e-11);pos.append(y)
 return np.array([-x for x in pos[::-1]]+pos)
for k in [256,1024,4096]:
 x=quant(k);ck(max(abs(cdf(y)-(i+.5)/k) for i,y in enumerate(x))<3e-13,'true CDF midpoint quantiles and symmetric assignment')
 for s in [-.81,0,.3,1.3]:
  for t in np.linspace(1.25,1.75,19):
   val=np.exp(1j*t*(x+2*s*np.cos(l*x))).mean();ck(abs(val-expected(s,t))<2.6/k**.5,'finite original fixed-control cosine not linear velocity Taylor')
# Real prescribed N=41 metaplectic matrix, including all 5 degenerate bare
# teeth. Reorder provisional block angles, then conjugate *both* matrices to
# the actual native reference; compare full matrix powers with exceptional
# phases. No actual-BGS assertion about the comparator.
def bare(n):
 i=np.arange(n);return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i[:,None]**2-2*np.outer(i,i)+3*i[None,:]**2))%n)/n)/n**.5
def spectral(x):
 T,Z=la.schur(x,output='complex');ang=np.angle(np.diag(T))%(2*np.pi);o=np.argsort(ang);return ang[o],Z[:,o]
n=41;M=bare(n);mdat,MV=spectral(M);ck(la.norm(M.conj().T@M-np.eye(n))<1e-13,'literal 41 bare unitary')
for k in [4,6,8]:
 d=n-k;b=bare(d);ba,BV=spectral(b);xs=quant(k);pr=np.r_[ba,(l*xs)%(2*np.pi)];Bvec=la.block_diag(BV,np.eye(k));order=np.argsort(pr);sortedV=Bvec[:,order];W=MV@sortedV.conj().T;Bt=sortedV@np.diag(np.exp(1j*mdat))@sortedV.conj().T
 ck(la.norm(W@Bt@W.conj().T-M)<8e-13 and la.norm(Bt[:d,d:])<2e-13,'exact-prescribed native 41 bare matrix recovered with degeneracies')
 e=mdat[np.argsort(order)][d:];D=np.diag(np.exp(2j*np.pi*(np.arange(d)+.21)/d));Phi=.319;Xb=la.block_diag(D,np.diag(np.exp(1j*(Phi+xs/n))));X=W@Xb@W.conj().T
 for s in [0,-.8,.217,.65,1.2]:
  lab=la.expm(1j*s*(M+M.conj().T)/n)@X;bulk=la.expm(1j*s*(Bt[:d,:d]+Bt[:d,:d].conj().T)/n)@D;ee=np.exp(1j*(Phi+xs/n+2*s*np.cos(e)/n));yy=W@la.block_diag(bulk,np.diag(ee))@W.conj().T
  ck(la.norm(lab-yy)<1.9e-12,'full physical-reference pulse equals coherent block rotation, no dropped k modes')
  for m in [52,60,65,69]:
   ck(abs(np.trace(np.linalg.matrix_power(lab,m))-np.trace(np.linalg.matrix_power(bulk,m))-sum(ee**m))<3e-10,'true complete finite trace splitting at direct band clocks')
 # Common-center Parseval and one placement for whole finite parameter set.
 ms=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);ww=w(ms/n);ph=2*np.pi*(np.arange(4*n)+.213)/(4*n);curves=[];exp_mom=[]
 for s in np.linspace(-1,1,11):
  bulk=la.expm(1j*s*(Bt[:d,:d]+Bt[:d,:d].conj().T)/n)@D;btr=np.array([np.trace(np.linalg.matrix_power(bulk,int(m))) for m in ms]);ztr=np.exp(1j*np.outer(ms/n,xs+2*s*np.cos(e))).sum(axis=1);coef=ww*btr*ztr.conj()/n**2;cross=np.exp(-1j*np.outer(ph,ms))@coef
  ck(abs(np.mean(abs(cross)**2)-np.sum(abs(coef)**2))<2e-12,'complex cross terms common placement Parseval')
  curves.append(cross);exp_mom.append(np.sum(abs(coef)**2))
 curves=np.array(curves);sq=(abs(curves)**2).sum(axis=0);j=sq.argmin();ck(np.max(abs(curves[:,j]))**2<=sum(exp_mom)+2e-12,'a single placement bounds all sampled s, not one per s')
print(json.dumps({'scope':'finite actual-reference countermodel and sideband checks only','checks':dict(C)},sort_keys=True))
