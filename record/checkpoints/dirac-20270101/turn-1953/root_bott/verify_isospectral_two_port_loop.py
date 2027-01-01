#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,numpy as np
rng=np.random.default_rng(4118)
def unitary(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def unit(n):
 a=rng.normal(size=n)+1j*rng.normal(size=n);return a/np.linalg.norm(a)
def gate(a,eta):return np.eye(len(a))+(eta-1)*np.outer(a,a.conj())
ks=ds=gs=ad=0;worst=0.;wc=0.
for N in (3,5,7,9,13,17):
 for fixture in range(6):
  U=unitary(N);v=unit(N);seq=[v]
  for i in range(N-1):seq.append(U@seq[-1])
  for r in range(1,min(N,7)):
   if r==1:P=np.zeros((N,N),complex)
   else:
    X,_=np.linalg.qr(np.stack(seq[1:r],axis=1));P=X@X.conj().T
   a=(np.eye(N)-P)@seq[0];b=(np.eye(N)-P)@seq[r];a/=np.linalg.norm(a);b/=np.linalg.norm(b);V=np.stack([a,b],axis=1);c=np.vdot(a,b)
   for theta in (.2,1.3,2.7):
    eta=np.exp(1j*theta);R=gate(a,eta)@gate(b,eta.conjugate())@U
    for z in (.1+.2j,-.4+.3j,.8*np.exp(.3j)):
     G=V.conj().T@np.linalg.solve(np.eye(N)-z*U,V);F=G-V.conj().T@V
     K=np.array([[eta-1,(eta-1)*(eta.conjugate()-1)*c],[0,eta.conjugate()-1]])
     ratio=np.linalg.det(np.eye(N)-z*R)/np.linalg.det(np.eye(N)-z*U)
     e=max(abs(G[0,0]-G[1,1]),abs(G[0,1]*(G[1,0]-c.conjugate())-G[0,0]*(G[0,0]-1)))
     worst=max(worst,e);wc=max(wc,abs(ratio-1));assert e<1e-8 and abs(ratio-1)<1e-8
     assert abs(np.linalg.det(np.eye(2)-K@F)-ratio)<1e-9
     assert max(abs(G[0,1]),abs(G[1,0]-c.conjugate()))+1e-8>=np.sqrt(abs(G[0,0]-1)/2)
     ds+=1;gs+=1
   ks+=1
  a,b=unit(N),unit(N);c=np.vdot(a,b);V=np.stack([a,b],axis=1);z=.52+.21j;eta=np.exp(1.23j);K=np.array([[eta-1,(eta-1)*(eta.conjugate()-1)*c],[0,eta.conjugate()-1]])
  G=V.conj().T@np.linalg.solve(np.eye(N)-z*U,V);F=G-V.conj().T@V;R=gate(a,eta)@gate(b,eta.conjugate())@U;ratio=np.linalg.det(np.eye(N)-z*R)/np.linalg.det(np.eye(N)-z*U)
  assert abs(ratio-np.linalg.det(np.eye(2)-K@F))<1e-8
  assert abs(ratio-1)>1e-5;ad+=1
print(json.dumps(dict(krylov_loops=ks,determinants=ds,retained_cross_bounds=gs,arbitrary_port_adverse=ad,max_cross_error=worst,max_isospectral_error=wc,scope='finite identity controls on arbitrary unitary matrices, not native asymptotic'),sort_keys=True))
