"""Finite-range cycle allocation, trace dust and atomic bins; exact and canonical checks, not limit proof."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json
rng=np.random.default_rng(6629);c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
# Exact cyclic autocorrelation/submeasure domination; two growing clusters and signed finite-range kernels.
for n in (11,13,17,19,23,29):
 for q in range(12):
  x=np.arange(n);m=rng.integers(0,4,n);m[0]+=q;m[n//2]+=q//2;bas=np.eye(n,dtype='int64');shift=np.minimum((x[:,None]-x[None,:])%n,(x[None,:]-x[:,None])%n)
  filt=np.where(shift==0,3,np.where(shift==1,-2,np.where(shift==2,1,0)))
  for p in (2,3,4):
   A=filt*m[None,:]
   full=int(np.trace(np.linalg.matrix_power(A,p)));ids=np.argsort(-m,kind='stable')
   for J in (1,2,4,8):
    keep=np.ones(n,dtype='int64');keep[ids[:J]]=0;tail=int(np.trace(np.linalg.matrix_power(A*keep[None,:],p)))
    # Exact telescoping labelled-anchor difference: carry one first hitting top vertex.
    hot=bas.copy()*0;hot[ids[:J],ids[:J]]=1;O=np.eye(n,dtype='int64');D=O-hot;cut=A@D
    difference=sum(np.trace(np.linalg.matrix_power(cut,i)@(A@hot)@np.linalg.matrix_power(A,p-1-i)) for i in range(p))
    ck(full-tail==difference,'exact-signed-trace-cycle-anchor')
    remmax=max((m[k] for k in range(n) if keep[k]),default=0);energy=np.trace(cut@cut)
    ck(abs(tail)<=int((sum(abs(filt[0]))*remmax)**(p-2)*energy),'finite-range-top-rank-dust-suppression')
  # Separated truncated profile pair measures are pointwise dominated by full pair measure.
  set1=x<=1;set2=abs(x-n//2)<=1
  for d in range(n):
   pair=lambda v:sum(v*np.roll(v,d))
   ck(pair(m*set1)+pair(m*set2)<=pair(m),'positive-profile-pair-domination')
# Rank-one continuum cluster with offset within macroscopic-unfolded length, 
# plus evenly distributed grid; cluster covariance and mixed times nontrivial.
for n in (25,49,81,121):
 m=int(n**.5);l=n-m;th=np.r_[np.zeros(m),np.arange(l)/l];u=np.arange(n);DD=np.minimum((th[:,None]-th[None,:])%1,(th[None,:]-th[:,None])%1);B=np.sum(DD<=1/n+1e-13)
 ck(B==n+m*m+m,'coincident-tooth-and-bulk-exact-local-pairs')
 for v in (.3,.7,1,1.35):
  j=int(n*v);X=np.exp(2j*np.pi*th[:,None]*np.arange(j));gram=(X@X.conj().T)/(n*np.sqrt(B));e=np.zeros(n);e[:m]=1/np.sqrt(m)
  ck(abs(np.vdot(e,gram@e)-m*j/(n*np.sqrt(B)))<1e-12,'exact-tooth-Gaussian-exponential-slope')
# Fixed t covariance of integer-grid diffuse field via Parseval of two
# step functions with distinct shifts, alternative closed formula.
for i,j in product(range(1,27),repeat=2):
 t=Q(i,7);s=Q(j,7);a,r=divmod(t,1);b,q=divmod(s,1);expected=a*b+a*q+b*r+min(r,q)
 pts=sorted({Q(0),Q(1),r,q});v=sum((b0-a0)*(a+int((a0+b0)/2<r))*(b+int((a0+b0)/2<q)) for a0,b0 in zip(pts,pts[1:]))
 ck(expected==v,'grid-dust-equated-Parseval-periodic-Brownian')
print(json.dumps(dict(sorted(c.items())),indent=2))
