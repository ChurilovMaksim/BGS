#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, numpy as np
from math import pi
rng=np.random.default_rng(4119)
def unitary(n,real=False):
    z=rng.normal(size=(n,n)) if real else rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def comm(A,B):return A@B@A.conj().T@B.conj().T
def turns(C,cut=pi+0.006):
    theta=np.angle(np.linalg.eigvals(C));theta=(theta-cut)%(2*pi)+cut-2*pi
    return theta.sum()/(2*pi),theta
checks=0;quart=0;adverse=0;counts=0
for n in (3,4,7,9,16,24,41):
    for _ in range(50):
        Q=unitary(n);J=Q@Q.T
        U=Q@unitary(n,True)@Q.conj().T*np.exp(1j*rng.uniform(-pi,pi))
        V=Q@unitary(n,True)@Q.conj().T*np.exp(1j*rng.uniform(-pi,pi))
        z=np.trace((U@J@U.T)@J.conj().T)/n
        w=np.trace((V@J@V.T)@J.conj().T)/n
        assert np.linalg.norm(U@J@U.T-z*J)<1e-10
        W=U@V;assert np.linalg.norm(W@J@W.T-z*w*J)<1e-10
        C=comm(U,V);assert np.linalg.norm(C@J-J@C.conj())<1e-10
        T,ang=turns(C);R=sum(abs(ang)>.25);assert abs(T)<=R+1e-10
        checks+=1
    if n%2==0:
        d=n//2;I=np.eye(d);O=np.zeros((d,d));J=np.block([[O,I],[-I,O]])
        for _ in range(30):
            X=unitary(d);Y=unitary(d)
            U=np.block([[X,O],[O,X.conj()]])*np.exp(1j*rng.uniform(-pi,pi))
            V=np.block([[Y,O],[O,Y.conj()]])*np.exp(1j*rng.uniform(-pi,pi))
            C=comm(U,V);assert np.linalg.norm(C@J-J@C.conj())<1e-10
            T,ang=turns(C);R=sum(abs(ang)>.25);assert abs(T)<=R+1e-10
            quart+=1
# Exact cyclic monomial group projective normalizer counterexample.
for d in (5,7,11,41,81,101):
    X=np.roll(np.eye(d),1,axis=0);Z=np.diag(np.exp(2j*pi*np.arange(d)/d));J=np.eye(d)
    for m in (1,max(1,d//10),max(1,d//4)):
        U=np.linalg.matrix_power(Z,m);C=comm(U,X);assert np.linalg.norm(C-np.exp(2j*pi*m/d)*np.eye(d))<1e-9
        # projective conjugacy to cyclic shift; not generally a real normalizer
        assert np.linalg.norm(U@X@U.conj().T-np.exp(2j*pi*m/d)*X)<1e-9
        T,ang=turns(C);assert abs(T-m)<1e-8
        assert np.linalg.norm(C@J-J@C.conj())>1e-3
        adverse+=1
# Exact cut cumulative rank bound in integer angle examples: symmetric good
# pairs cancel, unpaired -1/exceptional angles cost at most bad turns.
for d in (5,11,41,99):
    for b in range(5):
        for j in range(20):
            aa=rng.uniform(-.24,.24,size=(d-b)//2)
            aa=np.concatenate((aa,-aa,np.full((d-b)%2,0),rng.uniform(-pi,pi,size=b)))
            assert abs(sum(aa)/(2*pi))<=b+1e-12
            counts+=1
print(json.dumps(dict(real_group=checks,quaternionic=quart,projective_only_adverse=adverse,pair_cancellation_counts=counts,scope='finite phase/composition and rank-index adverse; no native asymptotic'),sort_keys=True))
