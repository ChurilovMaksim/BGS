#!/usr/bin/env python3
"""Independent nonflat/translated-aperture finite exact-matrix replay."""
import numpy as np,math,itertools as it,json
from collections import Counter
c=Counter();mx={};rng=np.random.default_rng(6252828)
def ck(ok,k):
 if not bool(ok):raise RuntimeError(k)
 c[k]+=1
def same(x,y,k,tol=4e-9):
 e=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0),e);ck(e<=tol*(1+np.max(abs(np.asarray(y)))),k)
def adj(x):return x.conj().T
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
for n in [19,41,73,109]:
 j=np.arange(n);ab=np.minimum(j,n-j);W=lambda a,b: np.diag(np.exp(2j*np.pi*b*j/n))@np.roll(np.eye(n),-a,axis=0)
 def coeff(G):return np.array([np.fft.fft(G[j,(j+a)%n])/n for a in range(n)])
 def synth(z):
  x=np.zeros((n,n),dtype=complex)
  for a in range(n):x[j,(j+a)%n]=np.fft.ifft(n*z[a])
  return x
 A=haar(n);B=haar(n)
 for r in [2,3,4]:
  if 4*r>=n:continue
  f=np.maximum(0,1-ab/r);v=2*np.maximum(0,1-ab/(2*r))-f
  ck(np.min(np.fft.ifft(f).real)>-1e-14 and abs(np.sum(np.fft.ifft(f))-1)<1e-12,'finite-Fejer-entrywise-positive-conjugation-mixture')
  ck(np.min(v)>-1e-14 and np.max(v)<=1+1e-14 and min(v[ab<=r])>=1-1e-14,'exact-plateau-not-sharp-mask')
  kr=np.fft.fft(ab<=r).real; bad=np.sign(kr); sharp=synth(coeff(np.diag(bad))*np.outer(ab<=r,ab<=r))
  ck(np.linalg.norm(sharp,2)>1.1,'sharp-Weyl-cut-not-op-contraction')
  for dim in [1,3,n//2,n]:
   X=A[:,:dim]@adj(B[:,:dim]);P=adj(X)@X
   same((np.trace(P@P).real-np.trace(P).real**2/n)/(np.linalg.norm(X,2)**2*np.linalg.norm(X)**2),1-dim/n,'nonflat-purity-partial-isometry-normalization')
   raw=coeff(X)
   for a,b in [(0,0),(2,-3),(n//3,n//2)]:
    Z=W(-a,-b)@X;co=coeff(Z);H=ab[:,None]**2+ab[None,:]**2<=r*r
    same(abs(co),abs(np.roll(raw,(-a,-b),(0,1))),'true-Weyl-left-recenter-including-seam')
    same(adj(Z)@Z,P,'exact-center-independent-nonlinear-difference')
    Y=synth(co*np.outer(v,v));delta=np.sqrt(n)*np.linalg.norm(co*(~H))
    ck(np.linalg.norm(Z-Y)<=delta+1e-10 and np.linalg.norm(Y,2)<=9*np.linalg.norm(Z,2)+1e-10,'two-norms-control-smooth-plateau')
    hh=ab[:,None]**2+ab[None,:]**2>(9*r)**2
    tail=np.sqrt(n)*np.linalg.norm(coeff(adj(Y)@Y)*hh)
    ck(tail<1e-9,'true-noncommuting-product-Weyl-difference-support')
    lhs=np.sqrt(n)*np.linalg.norm(coeff(P)*hh)
    ck(lhs<=10*np.linalg.norm(X,2)*delta+1e-10,'unweighted-nonlinear-operator-bound-all-chosen-centres')
    if dim==1:
     uu=A[:,0];vv=B[:,0];test=np.array([abs(np.vdot(uu,W(i,k)@vv))**2/n for i,k in [(0,0),(2,3),(-1,4)]])
     direct=np.array([n*abs(raw[i%n,k%n])**2 for i,k in [(0,0),(2,3),(-1,4)]])
     same(test,direct,'actual-rank-one-cross-ambiguity-eigenoperator-coefficients')
print(json.dumps(dict(status='PASS',total=sum(c.values()),checks=dict(c),max_errors=mx,finite_scope='all finite transform/product steps; native dynamical observability 1199cc10 remains analytic input'),sort_keys=True,indent=2))
