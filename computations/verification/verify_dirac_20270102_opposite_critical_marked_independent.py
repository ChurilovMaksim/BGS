"""Finite peer controls only: unitary correlation orientation, conditioning, cot tail."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json, math
import numpy as np
from itertools import product
rng=np.random.default_rng(20270102)
stats={"fourier_word":0,"short_compression":0,"sqrt_transport":0,"rank_trace":0,"cot_kernel":0,"opposite_leak":0}
def H(m): return m.conj().T
def specfun(B,f):
    w,V=np.linalg.eigh((B+H(B))/2)
    return (V*f(w))@H(V)
for n in (3,5,8,11):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,_=np.linalg.qr(X)
    A=Q[:,:max(1,n//3)]@H(Q[:,:max(1,n//3)])
    theta=np.sort(rng.uniform(-np.pi,np.pi,n))
    theta[1]=theta[0]       # repeated labels retained
    U=lambda d:np.diag(np.exp(1j*d*theta))
    for q,d,e in product((-6,0,9),(-4,-1,2),(-2,1,3)):
        raw=U(q)@A@U(d)@A@U(-q-d-e)@A@U(e)@A
        D=A@U(d)@A@U(-d);G=U(-e)@A@U(e)@A
        ref=U(q)@D@U(-q)@G
        assert np.max(np.abs(raw-ref))<2e-13
        inner=np.trace((U(q)@(D-np.trace(D)/n*np.eye(n))@U(-q))@(G-np.trace(G)/n*np.eye(n)))/n
        assert abs(np.trace(raw)/n-np.trace(D)*np.trace(G)/n**2-inner)<2e-13
        stats["fourier_word"]+=1
    for _ in range(50):
        M=np.diag(rng.integers(0,2,size=n)).astype(complex)
        b=np.maximum(0,rng.normal(size=n))
        B=A@np.diag(b)@A
        assert abs(np.trace(B)-np.dot(np.real(A.diagonal()),b))<2e-12
        assert np.trace(B@B).real<=max(b)*np.trace(B).real+2e-12
        Z=M@B@M
        S=specfun(Z,lambda w:np.sqrt(np.maximum(w,0)))
        assert np.linalg.norm(S-M,ord='fro')**2<=np.linalg.norm(Z-M,ord='nuc')+2e-12
        stats["sqrt_transport"]+=1
        D=B-np.trace(B)/n*np.eye(n)
        assert np.linalg.norm(M@D@M,ord='nuc')**2<=M.trace().real*np.trace(M@D@D@M).real+2e-12
        stats["rank_trace"]+=1
    for width in (.001,.01,.1):
        for T in (2,7):
            M=np.diag((abs(theta-theta[0])<=width).astype(float))
            K=sum(U(-t)@A@U(t) for t in range(T))/T
            assert np.linalg.norm(M@(K-A)@M,2)<=2*(T-1)*width+1e-12
            stats["short_compression"]+=1
maxratio=0.
for n in (31,83,205,513,1281):
    for x in np.linspace(-n/2,n/2,115):
        cot=lambda z:(np.pi/n)/np.tan(np.pi*(z-x)/n)
        for z in (2+1j,.25-3j,-1+4j,3-.25j):
            h=cot(z)-cot(1j).real
            maxratio=max(maxratio,(1+x*x)*abs(h))
            # Deliberately omit the anchor: actual kernel can then have an O(1/x) tail.
            assert (1+x*x)*abs(h)<100
            stats["cot_kernel"]+=1
for n in (16,30,52):
    B=np.eye(n)+.5*np.roll(np.eye(n),n//2,axis=0)
    assert abs(np.linalg.norm(B-np.eye(n),ord='nuc')/n-.5)<1e-12
    for a in range(n):
        S=(np.arange(4)+a)%n
        assert np.linalg.norm(B[np.ix_(S,S)]-np.eye(4))==0
        stats["opposite_leak"]+=1
print(json.dumps({"scope":"Finite algebra, not limit proof","counts":stats,"cot_sample_max":maxratio},sort_keys=True))
