"""Finite exact-structure guards for nearby surgery. Not native spectrum tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math
import random
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(41385)

def cardinal(z,N):
    x=np.arange(N)
    p=np.exp(2j*np.pi*(complex(z)-x[:,None])*np.arange(N)[None,:]/N).mean(1)
    q=np.exp(-2j*np.pi*(complex(z)-x[:,None])*np.arange(N)[None,:]/N).mean(1)
    return p*q


def conj(H,j,N):
    a,b=j
    P=np.roll(np.roll(H,int(a),axis=0),int(a),axis=1)
    v=np.exp(-2j*np.pi*int(b)*np.arange(N)/N)
    return v[:,None]*P*v.conjugate()[None,:]

def interpolation(z,H,N,panels):
    return np.einsum('i,j,ijab->ab',cardinal(z[0],N),cardinal(z[1],N),panels)

interp_checks=0; errmax=0; roundmax=0
for N in [3,5,7,11,41]:
    X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
    Q=np.linalg.qr(X)[0]
    angles=rng.uniform(-np.pi,np.pi,N)
    target=2*np.pi*np.rint(N*angles/(2*np.pi))/N
    deltas=N*(target-angles)
    H=(Q*deltas)@Q.conj().T
    U=(Q*np.exp(1j*angles))@Q.conj().T
    V=expm(1j*H/N)@U
    err=np.linalg.norm(np.linalg.matrix_power(V,N)-np.eye(N),2)
    assert np.linalg.norm(H,2)<=np.pi+1e-10 and err<1e-10
    roundmax=max(roundmax,err)
    panels=np.array([[conj(H,(a,b),N) for b in range(N)] for a in range(N)])
    assert np.linalg.norm(interpolation([0,0],H,N,panels)-H,2)<1e-12
    for _ in range(10):
        z=rng.uniform(-N,N,2)
        shift=rng.integers(-2*N,2*N,2)
        eps=max(abs(cardinal(z[0],N).sum()-1), abs(cardinal(z[1],N).sum()-1))
        assert eps<2e-13
        A=interpolation(z,H,N,panels)
        C=interpolation(z+shift,H,N,panels)
        err=np.linalg.norm(C-conj(A,shift,N),2)
        errmax=max(errmax,err)
        assert err<1e-11 and np.linalg.norm(A,2)<=np.pi+1e-10
        b=.1
        zc=z+1j*rng.uniform(-b,b,2)
        assert np.linalg.norm(interpolation(zc,H,N,panels),2)<=np.pi*np.exp(8*np.pi*b)+1e-10
        interp_checks+=1
print('cardinal covariance, real/complex norm checks:',interp_checks,'max covariance error',errmax)
print('nearest-root exact pin rounding tests: 5; max numerical root-power error',roundmax)

def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):
    return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def mp(A,m):
    B=((1,0),(0,1))
    while m:
        if m&1: B=mul(B,A)
        A=mul(A,A); m//=2
    return B
def member(A,v):
    (a,b),(c,d)=A
    det=a*d-b*c
    return ((d*v[0]-b*v[1])%det==0 and (-c*v[0]+a*v[1])%det==0)
T=((3,2),(4,3))
random.seed(38423)
alias_checks=0; zero_checks=0; lam=3+2*math.sqrt(2)
for N in [3,7,41,1681,41**7]:
    for K,L in [(2,1),(3,3),(100,7),(100000,100)]:
        q=math.ceil(4*math.log(2*N*(K+L+2),lam))+8
        for m in [2*q,2*q+1,3*q]:
            M=mp(T,m); A=((M[0][0]-1,M[0][1]),(M[1][0],M[1][1]-1))
            for j in sorted({q,m-q,m//2}):
                Tj=mp(T,j)
                for _ in range(70):
                    k=tuple(random.randint(-K,K) for _ in range(2))
                    l=tuple(random.randint(-L,L) for _ in range(2))
                    if l==(0,0): continue
                    u=mv(Tj,l)
                    v=tuple(N*(k[a]+u[a]) for a in range(2))
                    assert not member(A,v)
                    alias_checks+=1
                    if k!=(0,0):
                        assert not member(A,tuple(N*a for a in k))
                        zero_checks+=1
print('exact integer affine middle alias exclusions:',alias_checks,'unmarked',zero_checks)

# Independent numerical checks of Fejér interval majorant/minorant; the
# analytic proof, not sampling, gives pointwise inequalities.
pchecks=0
for K in [128,257,1024]:
    delta=.04
    gamma=1/(2*K*delta)
    freq=np.arange(-K+1,K)
    weights=1-abs(freq)/K
    for width in [.25,.5,.75]:
        t=np.linspace(-.5,.5,503)
        def conv(w):
            coeff=w*np.sinc(freq*w)*weights
            return np.real(np.exp(2j*np.pi*t[:,None]*freq)@coeff)
        inside=abs(t)<=width/2
        upper=conv(min(1,width+2*delta))/(1-gamma)
        lower=(conv(width-2*delta)-gamma)/(1-gamma)
        assert np.all(upper>=-2e-12)
        assert np.all(upper[inside]>=1-2e-12)
        assert np.all(lower[~inside]<=2e-12)
        assert np.all(lower[inside]<=1+2e-12)
        pchecks+=len(t)
print('Fejer sandwich sampled interval checks:',pchecks)
