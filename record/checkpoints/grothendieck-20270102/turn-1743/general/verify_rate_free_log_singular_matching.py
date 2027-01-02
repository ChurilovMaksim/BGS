#!/usr/bin/env python3
import json
import numpy as np
from scipy.linalg import schur
rng=np.random.default_rng(20270102)
nchecks={}
maxviolation={}
def upper(label,a,b,tol=5e-8):
    nchecks[label]=nchecks.get(label,0)+1
    a,b=np.asarray(a),np.asarray(b)
    maxviolation[label]=max(maxviolation.get(label,0),float(np.max(a-b)))
    if np.any(a>b+tol*np.maximum(1,np.abs(b))): raise RuntimeError((label,a,b))
def close(label,a,b,tol=5e-8):
    upper(label,a,b,tol);upper(label,b,a,tol)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def logs(A): return np.log(np.linalg.svd(A,compute_uv=False))
def center(x): return x-x.mean()
def hs2(A): return np.sum(np.abs(A)**2)
for n in range(2,12):
  for j in range(20):
    U,V,X,Y=[haar(n) for _ in range(4)]
    A=U@np.diag(np.exp(rng.uniform(-2,1,size=n)))@V
    B=X@np.diag(np.exp(rng.uniform(-2,1,size=n)))@Y
    x,y,z=logs(A),logs(B),logs(A@B)
    upper("partial_sums",np.cumsum(z),np.cumsum(x+y))
    close("total_det",z.sum(),(x+y).sum())
    upper("centered_square",np.sum(center(z)**2),np.sum(center(x+y)**2))
    upper("centered_triangle",np.linalg.norm(center(z)),np.linalg.norm(center(x))+np.linalg.norm(center(y)))
  U,P=haar(n),haar(n); C=P@np.diag(rng.uniform(.1,1,size=n))@P.conj().T
  r=np.trace(C).real; s=.8
  eig,W=np.linalg.eigh(C); D=W@np.diag(np.exp(-s*eig/r))@W.conj().T
  K=D@U; L=K; T,Q=schur(K,output='complex')
  lamb=np.diag(T)
  for m in range(1,11):
    if m>1: L=L@K
    x=logs(L); y=np.sort(np.log(np.abs(lamb**m)))[::-1]; c=x.mean()
    upper("eigen_log_majorization",np.cumsum(y),np.cumsum(x))
    close("eigen_log_total",y.sum(),x.sum())
    upper("eigen_radial_square",np.sum(center(y)**2),np.sum(center(x)**2))
    upper("Schur_Taylor_energy",hs2(L)-np.sum(np.exp(2*y)),2*np.sum((x-c)**2))
    close("Schur_energy_direct",hs2(L-Q@np.diag(lamb**m)@Q.conj().T),hs2(L)-np.sum(np.exp(2*y)))
print(json.dumps({"checks":nchecks,"max_violation":maxviolation},indent=2))
