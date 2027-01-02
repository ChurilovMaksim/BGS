"""Exact algebra plus numeric return checks; no native quantization claim."""
import numpy as np, json
from math import log
checks=0; maxerr=0.
def check(x,y,tol=5e-9):
 global checks,maxerr
 err=float(np.max(np.abs(x-y)))
 if err>tol: raise ValueError((err,tol))
 maxerr=max(maxerr,err);checks+=1
def gaps(N,r):
 t=-np.log1p(-(np.arange(r)+.5)/r)
 x=(N-r)*t/t.sum()
 n=1+np.floor(x).astype(int);n[:N-n.sum()]+=1
 if np.min(n)<1 or n.sum()!=N:raise ValueError(n)
 return n
for N in [11,21,35,51,75,101]:
 for r in sorted(set([2,3,int(np.sqrt(N)),N//3])):
  n=gaps(N,r); idx=np.r_[0,np.cumsum(n[:-1])]
  U=np.roll(np.eye(N),1,axis=0);q=np.array([i for i in range(N) if i not in idx],int)
  A=U[np.ix_(q,q)];B=U[np.ix_(q,idx)];C=U[np.ix_(idx,q)];D=U[np.ix_(idx,idx)]
  W=B.copy();gram=np.zeros_like(A)
  for m in range(1,int(max(n))+1):gram+=W@W.T;W=A@W
  check(gram,np.eye(N-r))
  for theta in [-.8,.0,.3,1.9]:
   z=np.exp(1j*theta);X=z*np.linalg.solve(np.eye(N-r)-z*A,B)
   V=z*(D+C@X); expected=np.roll(np.diag(z**n),1,axis=0)
   check(V,expected);check(V.conj().T@V,np.eye(r));check(np.eye(r)+X.conj().T@X,np.diag(n))
   check(np.linalg.matrix_power(V,r),z**N*np.eye(r))
   _,v=np.linalg.eig(V); speed=np.real(np.diag(v.conj().T@np.diag(n)@v));check(speed,np.full(r,N/r))
  for m in [N,N+1,3*N//2,2*N]:
   check(np.trace(np.linalg.matrix_power(U,m)),N if m%N==0 else 0)
means=[]
for N in [10001,100001,1000001]:
 r=int(N/np.log(N));n=gaps(N,r)
 # exact finite coupling to continuous exponential via midpoint Riemann integral approximation
 t=-np.log1p(-(np.arange(r)+.5)/r);a=r/N
 means.append(dict(N=N,r=r,mean=float(np.mean(a*n)),quantile_error=float(np.mean(abs(a*n-t)))))
print(json.dumps(dict(checks=checks,max_error=maxerr,quantile=means),sort_keys=True))
