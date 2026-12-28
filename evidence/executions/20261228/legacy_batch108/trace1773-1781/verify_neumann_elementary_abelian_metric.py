#!/usr/bin/env python3
"""Synthetic independent tests of the metric/inactive/quantum response portions.
No native spectral or asymptotic data.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
from scipy.linalg import expm
from itertools import product
rng=np.random.default_rng(12641)

def char(c,y):return (-1)**((c&y).bit_count()%2)
def signed(a,chars,y):return np.array([a[j]*char(c,y) for j,c in enumerate(chars)])
def moments(a,chars,d,D):
    z=[signed(a,chars,y).ravel() for y in range(1<<d)]
    out=[]
    for r in range(1,D+1):
        if r==1:out.append(np.mean(z,axis=0));continue
        out.append(np.mean([np.multiply.outer(x,x) if r==2 else np.multiply.outer(np.multiply.outer(x,x),x) for x in z],axis=0))
    return out

def err(g,h,chars,d,D):return max(np.linalg.norm(a-b) for a,b in zip(moments(g,chars,d,D),moments(h,chars,d,D)))
def dist(g,h,chars,d):return min(np.linalg.norm(h-signed(g,chars,y)) for y in range(1<<d))

# Active 1,2,3,4; inactive 5,6,7 each sum of two actives and D=3 qualifies.
chars=list(range(8));d=3;D=3
g=np.zeros((8,2));active=[1,2,3,4]
g[0]=[.2,-.3]
for j in active:g[j]=(1+.1*j)*rng.normal(size=2)/3
v=rng.normal(size=g.shape);v/=np.linalg.norm(v)
rat=[]
for t in [1e-2,1e-4,1e-6]:
    h=signed(g,chars,5)+t*v
    e=err(g,h,chars,d,D);delta=dist(g,h,chars,d)
    assert delta>0 and e>0
    rat.append(delta/e)
assert max(rat)<1e3 and max(rat)/min(rat)<2
print('linear anchored active+inactive in-span fixture ratios',rat)
# Inactive 7 requires all three basis actives, D=3 fails derivative detection.
g=np.zeros((8,2));g[1:2]=[[.5,.1]];g[2:3]=[[.3,.4]];g[4:5]=[[.2,.6]]
v=np.zeros_like(g);v[7,0]=1
r=[]
for t in [1e-2,1e-4,1e-6]:
    h=g+t*v;d0=dist(g,h,chars,3);e=err(g,h,chars,3,3)
    assert abs(d0-t)<1e-14
    r.append(e/t**2)
assert max(r)-min(r)<1e-6
print('inactive in-span but no low relation O(t²) ideal fixture',r)

# Actual nonlinear sign-stabilizer obstruction: N=5, two phase coords,
# one reference parity, one absent parity independent of it.
N=5;X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
A=(Z+Z.conj().T)/3;V=(X+X.conj().T)/3;tau=.01

def quantum_first(t):
    Us=[expm(1j*N*tau*(char(1,y)*A+t*char(2,y)*V)) for y in range(4)]
    return np.mean([np.kron(U,U.conj()) for U in Us],axis=0)
base=quantum_first(0);r=[]
for t in [1e-2,1e-3,1e-4]:
    plus,minus=quantum_first(t),quantum_first(-t)
    assert np.linalg.norm(plus-minus)<1e-13
    r.append(np.linalg.norm(plus-base)/t**2)
assert max(r)-min(r)<2e-6
print('exact nonlinear stabilizer equality and quadratic observed errors',r)

# Uniform leading probe floor and difference-response bound for q=2,
# actual product Weyl probes at odd N=3,5, score support +/- four units.
# Build real Hermitian coefficient basis and direct-sum Frobenius real split.
for N in [3,5]:
    eye=np.eye(N);X=np.roll(eye,1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
    W=[np.kron(Z,eye),np.kron(X,eye),np.kron(eye,Z),np.kron(eye,X)]
    nd=N**2;q=2;s=8;L=1;M=1;CW=7;tt=.0005
    P=[];B=[]
    for U in W:
        R=(U+U.conj().T)/2;Q=(U-U.conj().T)/(2j)
        P.extend([R,Q]);B.extend([np.sqrt(2)*R,np.sqrt(2)*Q])
    def pack(lst):return np.concatenate([np.r_[x.real.ravel(),x.imag.ravel()]/np.sqrt(nd) for x in lst])
    Lmat=np.stack([pack([1j*N*(A@p-p@A) for p in P]) for A in B],axis=1)
    sv=np.linalg.svd(Lmat,compute_uv=False)
    assert min(sv)>=4-1e-12
    assert abs(pack(P)@pack(P)-2*q)<1e-12
    inv=np.linalg.pinv(Lmat)
    def feature(a):
        A=sum(x*U for x,U in zip(a,B));U=expm(1j*N*tt*A)
        return inv@pack([(U@p@U.conj().T-p)/tt for p in P])
    e=2*np.sqrt(2*q*s)*CW**2*M*tt
    mx=0
    for _ in range(30):
        a=rng.normal(size=s);b=rng.normal(size=s)
        a*=.2/np.linalg.norm(a);b*=.2/np.linalg.norm(b)
        assert np.sqrt(s)*np.linalg.norm(a)<=M and np.sqrt(s)*np.linalg.norm(b)<=M
        delta=np.linalg.norm(feature(a)-a-feature(b)+b)/np.linalg.norm(a-b)
        mx=max(mx,delta);assert delta<=e+1e-10
    print('q=2 Weyl floor / observed response error Lipschitz / bound',N,min(sv),mx,e)
