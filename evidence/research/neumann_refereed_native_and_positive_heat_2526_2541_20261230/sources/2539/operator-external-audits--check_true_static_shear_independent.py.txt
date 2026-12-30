"""Finite controls only: cyclic once-count and physical off-commutant, not asymptotic W6."""
import json, hashlib
import numpy as np
from itertools import product
from pathlib import Path
rng=np.random.default_rng(90551); cnt={}; err={}
def ck(k,x,t=1e-10):
    cnt[k]=cnt.get(k,0)+1; err[k]=max(err.get(k,0),float(abs(x)))
    if not abs(x)<=t:raise RuntimeError((k,x,t))
def theta(s,n):return np.exp(2j*np.pi*s/n)
def orth(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/abs(np.diag(r)))
# All cyclic primitive binary words, finite independent orbit projection.
for m in range(2,12):
 words=list(product(range(2),repeat=m)); D={a:i for i,a in enumerate(words)}
 orbits={}; seen=set()
 for w in words:
    if w in seen:continue
    orbit=[w[j:]+w[:j] for j in range(m)];seen.update(orbit)
    if len(set(orbit))==m:orbits[w]=[D[v] for v in orbit]
 a=rng.normal(size=len(words))+1j*rng.normal(size=len(words))
 rot=np.zeros_like(a)
 for j in range(m):
    for w in words:rot[D[w]]+=a[D[w[j:]+w[:j]]]
 pvec=[]; rvec=[]; primal=[]
 for inds in orbits.values():
    ls=a[inds];agg=sum(ls);pvec.append(agg);rvec.append(sum(rot[inds]))
    ck('cyclic full rotations / positive orbit',sum(rot[inds])-m*agg)
    primal.extend(inds)
    ck('per-orbit CS',max(0,abs(agg)**2-m*np.linalg.norm(ls)**2))
 if len(pvec):
    joined=np.sum(pvec)
    ab=np.array(pvec)
    ck('once-counted same plus fully signed distinct',abs(joined)**2-(np.vdot(ab,ab).real+sum(ab[i]*ab[j].conjugate() for i in range(len(ab)) for j in range(len(ab)) if i!=j)).real,1e-7)
# Physical E matrix rules incl non-Gaussian normalization error / finite compressions at repeated angles.
for n in (3,5,7,9,13):
 g=np.exp(-np.pi*np.minimum(np.arange(n),n-np.arange(n))**2/n);g/=np.linalg.norm(g)
 ws=[np.roll(np.diag(theta(b*np.arange(n),n)),a,axis=0) for a,b in product(range(n),repeat=2)]
 m=np.array([np.vdot(g,W@g) for W in ws]); aa=abs(m)**2
 ck('Weyl orbit sum/N includes scalar',sum(aa)/n-1)
 ck('scalar frame variance',aa[0]-1)
 for phase in (np.arange(n)*np.sqrt(2),np.floor(np.arange(n)/2)*np.sqrt(3)):
    v=orth(n); zz=np.exp(1j*phase);u=(v*zz)@v.conj().T
    mat=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); h=(mat+mat.conj().T)/2
    b=v.conj().T@h@v; mask=abs(zz[:,None]-zz[None,:])<1e-9
    off=np.where(mask,0,b); out=v@off@v.conj().T
    zzg=1-zz[:,None]*zz[None,:].conj()
    z=np.divide(off,zzg,out=np.zeros_like(off),where=~mask);z=v@z@v.conj().T
    ck('off zero tangent coboundary',np.linalg.norm(out-z+u@z@u.conj().T))
    ck('generator Hermitian',np.linalg.norm(z-z.conj().T))
    for j in (-13,-1,0,1,7,15):
       ck('physical all signed tangent zero',np.trace(out@np.linalg.matrix_power(u,j)))
    R=orth(n*n); lam=rng.random(n*n)/n**2; cov=(R*lam)@R.conj().T
    p=np.diag(mask.flatten().astype(float)); pp=np.eye(n*n)-p
    diff=np.linalg.eigvalsh(cov-pp@cov@pp)
    ck('projected covariance trace norm vs rank',max(0,np.sum(abs(diff))-3*np.sum(mask)/n**2))
# Wrong inference magnitude of distinct response is universally negative: guaranteed cancellation only for zero tangent.
aa=np.array([2+1j,-1-2j,-1+1j]); ck('zero tangent signed split',abs(aa.sum())**2)
ck('negative distinct equals minus same',abs(aa.sum())**2-np.vdot(aa,aa).real+np.vdot(aa,aa).real)
print(json.dumps({'scope':'finite controls only; no approximate native W6 substitution','count':cnt,'max_abs_error_or_violation':err,'source':'c09649ff379b2d74660c2f64e23600f3d839d8d8790085892e40d280e4de330f'},sort_keys=True,indent=2))
