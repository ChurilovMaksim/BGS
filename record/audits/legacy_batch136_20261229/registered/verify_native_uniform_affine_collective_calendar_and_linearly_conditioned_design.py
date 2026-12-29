#!/usr/bin/env python3
"""Finite constituent tests for projective affine all-power losses, uniform
temporal Fourier alias algebra, and exact linear-fiber conditional moments.
Generic finite matrices, no numerical claim of the native asymptotic gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json,math
import numpy as np

def kp(a,k):
    z=np.ones((1,1),complex)
    for _ in range(k):z=np.kron(z,a)
    return z

def rep(a,p,q):return np.kron(kp(a,p),kp(a.conj(),q))
def unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()
def labels(n,p,q):return np.array([(sum(t[:p])-sum(t[p:]))%n for t in product(range(n),repeat=p+q)])
def loss_controls():
    rng=np.random.default_rng(11611);cnt=0;worst=0.
    for n,p,q in ((3,1,0),(3,0,1),(3,1,1),(3,2,1),(3,2,2),(4,1,1),(5,1,1),(5,2,0)):
        l=labels(n,p,q);phase=np.exp(2j*np.pi*l/n);d=len(l);z=np.diag(phase)
        for c in range(n):assert np.count_nonzero(l==c)==n**(p+q-1)
        for _ in range(10):
            W=rep(unitary(n,rng),p,q);cs=rng.integers(0,n,size=3)
            x=(rng.normal(size=d)+1j*rng.normal(size=d))*(l==cs[0]);x/=np.linalg.norm(x)
            y1=W@x;x1=y1*(l==cs[1]);y2=W@x1;x2=y2*(l==cs[2]);l1=np.linalg.norm(y1-x1);l2=np.linalg.norm(y2-x2);L=1-np.linalg.norm(x2)**2
            err=abs(L-l1*l1-l2*l2);assert err<1e-10;worst=max(worst,float(err))
            for j in range(3):
                Wj=np.linalg.matrix_power(W,j);Dj=Wj.conj().T@z@Wj
                for m in (-n-1,-1,0,1,n+1):
                    e=np.exp(2j*np.pi*int(cs[j])*m/n);v=np.linalg.matrix_power(Dj,m)@x
                    assert np.linalg.norm(v-e*x)<=2*np.sqrt(max(0,2*L))+1e-9;cnt+=1
    return cnt,worst

def alias_controls():
    rng=np.random.default_rng(82);cnt=0;defect=0.
    for n in (3,5,7,9,21,41,83):
        u=list(range(-3*n,3*n+1));x=rng.normal(size=len(u))+1j*rng.normal(size=len(u));
        for c in range(-(n-1)//2,(n-1)//2+1):
            for k in range(-10,11):
                if k:assert 2*abs(c+k*n)>=n*abs(k)
            f=np.exp(2j*np.pi*np.outer(np.arange(n)/n,u))@x
            actual=np.mean(np.exp(-2j*np.pi*np.arange(n)*c/n)*f);exact=sum(a for a,k in zip(x,u) if (k-c)%n==0)
            err=abs(actual-exact);assert err<1e-9;defect=max(defect,float(err));cnt+=1
    return cnt,defect

def conditional_controls():
    rng=np.random.default_rng(2457);cnt=0;modular=0;defect=0.
    for n in (2,3,4,5,6):
        for d,k in ((2,1),(3,1),(3,2),(4,2)):
            # Surjective map contains a k×k identity minor with arbitrary other coefficients.
            A=np.concatenate([np.eye(k,dtype=int),rng.integers(0,n,size=(k,d-k))],axis=1)
            A=A[:,rng.permutation(d)];mvec=list(product(range(n),repeat=d));dual=list(product(range(n),repeat=k));cal=[tuple((A.T@np.array(x))%n) for x in dual];assert len(set(cal))==n**k
            # Test arbitrary targets, including fibers over composite modulus.
            for t in [np.zeros(k,dtype=int),rng.integers(0,n,size=k)]:
                fiber=[m for m in mvec if np.all((A@np.array(m)-t)%n==0)];assert len(fiber)==n**(d-k);modular+=1
                for p,q in ((1,0),(0,1),(1,1)):
                    u=unitary(n,rng);Z=[np.diag(np.exp(2j*np.pi*np.arange(n)*m/n)) for m in range(n)];W=rep(u,p,q);l=labels(n,p,q);D=len(l)
                    Ps=[(l==c)[:,None]*W for c in range(n)]
                    exact=np.zeros((D,D),complex);tm=0j
                    for mseq in fiber:
                        y=np.eye(n,dtype=complex)
                        for m in mseq:y=Z[m]@u@y
                        exact+=rep(y,p,q);tm+=np.trace(y)**p*np.trace(y).conjugate()**q
                    exact/=len(fiber);tm/=len(fiber);rhs=np.zeros_like(exact)
                    for xi,cvec in zip(dual,cal):
                        M=np.eye(D,dtype=complex)
                        for c in cvec:M=Ps[c]@M
                        rhs+=np.exp(2j*np.pi*int(np.dot(xi,t))/n)*M
                    err=max(float(np.linalg.norm(exact-rhs)),abs(tm-np.trace(rhs)));assert err<2e-9;defect=max(defect,err);cnt+=1
    return cnt,modular,defect

if __name__=='__main__':
    n,e=loss_controls();a,ea=alias_controls();c,m,ec=conditional_controls()
    print(json.dumps({'projective_all_power_checks':n,'projective_loss_defect':e,'centered_alias_checks':a,'alias_defect':ea,'conditional_moment_identities':c,'surjective_fiber_checks':m,'conditional_max_defect':ec,'status':'PASS'},sort_keys=True))
