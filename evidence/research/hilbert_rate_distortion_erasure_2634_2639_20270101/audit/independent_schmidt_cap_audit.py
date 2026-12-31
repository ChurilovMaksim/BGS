"""Finite dimension stress checks for protected reference marginal, pair caps, covariance, and Weyl saturation."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO; exact checks must not be disabled.")
import numpy as np
from itertools import combinations
from math import sqrt
import json
rng=np.random.default_rng(6259)
def reduced(psi,keep):
    other=[i for i in range(psi.ndim) if i not in keep];a=psi.transpose(*keep,*other); n=int(np.prod(a.shape[:len(keep)]));a=a.reshape(n,-1)
    return a@a.conj().T
nc=npair=ns=neq=0
for N in range(2,6):
    shape=(N,N,N,N);coords=np.indices(shape);z=coords[0]+coords[1]-coords[2]-coords[3]
    frame=np.zeros((N*N,*shape),complex)
    for a in range(N):
        for b in range(N):
            for j in range(N):
                frame[a*N+b,j,(j+a)%N,(j+b)%N,(j+a-b)%N]=1/sqrt(N)
    p=frame/N
    for cp in combinations(range(1,5),2):
        ro=reduced(p,list(cp));assert np.linalg.norm(ro-np.eye(N*N)/(N*N))<1e-10;neq+=1
    for r in sorted(set([1,2,N,N*N-1,N*N])):
        for eps in [0,.003,.11]:
            psi=frame[:r]*np.exp(1j*eps*rng.normal(size=shape))[None,...]/sqrt(r)
            h2=[]
            for l in range(N):
                for b in range(N):
                    h=np.roll(psi,l,axis=(1,2,3,4))*np.exp(2j*np.pi*b*z/N)[None,...]
                    h2.append(2-2*min(1,abs(np.vdot(psi,h))))
            e=sqrt(max(0,np.mean(h2)))
            for a in range(1,5):
                ra=reduced(psi,[0,a]);R=np.linalg.eigvalsh(ra);diff=np.abs(R-1/(r*N)).sum()
                assert diff<=2*e+3e-7
                keep=[i for i in range(1,5) if i!=a];tr=reduced(psi,keep)
                s,u=np.linalg.eigh(tr);cap=(u*np.minimum(s,1/(r*N)))@u.conj().T
                assert abs(1-np.trace(cap).real-diff/2)<1e-10
                for i in range(3):
                    c=np.trace(cap.reshape((N,)*6),axis1=i,axis2=i+3).reshape(N*N,N*N);eig=np.linalg.eigvalsh(c)
                    assert eig[0]>-1e-10 and eig[-1]<=1/r+1e-10
                    npair+=1
            ns+=1
    for _ in range(8):
        d=rng.normal(size=(6,N,N))+1j*rng.normal(size=(6,N,N));d=(d+d.transpose(0,2,1).conj())/2;p=rng.random(6);p=p/p.sum()
        v=d.reshape(6,-1);C=(p[:,None]**.5*v)@(p[:,None]**.5*v).conj().T/N
        t=np.trace(C).real;invde=np.sum(np.abs(C)**2)/t**2
        for a,b in [(False,False),(False,True),(True,True)]:
            B=sum(x*np.kron(A.conj() if a else A,A.conj() if b else A) for x,A in zip(p,d))/t
            assert abs(np.linalg.norm(B,'fro')**2/N**2-invde)<1e-11
            om=np.linalg.norm(sum(w*A@A for w,A in zip(p,d))/t-np.eye(N),2)
            assert np.linalg.norm(B,2)<=1+om+1e-12
            nc+=1
print(json.dumps(dict(joint_frames=ns,individual_full_pair_clip_checks=npair,covariance_realignment_checks=nc,exact_full_pair_cap_saturations=neq),indent=2))
