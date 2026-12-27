"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as Q
import numpy as np

def kronpow(a,k):
    v=np.ones(1)
    for _ in range(k):v=np.kron(v,a)
    return v

def flip(v,y,parities):
    return np.concatenate([((-1)**((p[0]*y[0]+p[1]*y[1])%2))*z
                           for p,z in zip(parities,np.split(v,len(parities)))])

def score_moments(v,parts):
    return [sum((kronpow(flip(v,y,parts),k) for y in product(range(2),repeat=2)))/4
            for k in (1,2,3)]

# Exact algebraic parity sign structure and rank-one inequality in integer arithmetic.
cnt=0
for a in product(range(-4,5),repeat=2):
    A=sum(t*t for t in a)
    if A==0:continue
    for b in product(range(-4,5),repeat=2):
        B=sum(t*t for t in b);u=abs(sum(x*y for x,y in zip(a,b)))
        D=A*A+B*B-2*u*u
        d=A+B-2*u
        assert A*d<=4*D
        cnt+=1
print("exact rank-one sign inequality checks",cnt)

# Three moment orbit identifiability for every sign pattern, including absent blocks.
parts=[(0,0),(1,0),(0,1),(1,1)]
checked=0
for enabled in product([0,1],repeat=3):
    v=np.array([2,3,enabled[0],2*enabled[0],3*enabled[1],enabled[1],2*enabled[2],4*enabled[2]],float)
    Js=score_moments(v,parts)
    for signs in product([-1,1],repeat=3):
        h=v.copy()
        for i,sgn in enumerate(signs):h[2+2*i:4+2*i]*=sgn
        Jp=score_moments(h,parts)
        equal=all(np.array_equal(a,b) for a,b in zip(Js,Jp))
        orb=any(np.array_equal(h,flip(v,y,parts)) for y in product(range(2),repeat=2))
        assert equal==orb
        checked+=1
print("exact dyadic parity-sign moment orbits",checked)

# True finite quantum two-Weyl-probe map. N=5,L=2 has wrapped higher
# paths; we use full matrix exponentials, never assume H equivariance.
def W(N,a,b):
    X=np.roll(np.eye(N,dtype=complex),a,axis=0)
    Z=np.diag(np.exp(2j*np.pi*b*np.arange(N)/N))
    return np.exp(1j*np.pi*a*b/N)*X@Z

def enc(Hs,N):
    x=np.concatenate([np.concatenate((u.real.ravel(),u.imag.ravel())) for u in Hs])
    return x/np.sqrt(N)

rng=np.random.default_rng(42)
N=5; vs=[(1,0),(0,1),(1,1)];s=6;C=28;M=10;ta=1e-6
basis=[]
for a,b in vs:
    V=W(N,a,b)
    basis.extend([(V+V.conj().T)/np.sqrt(2),
                  1j*(V-V.conj().T)/np.sqrt(2)])
pr=[]
for u in [W(N,1,0),W(N,0,1)]:
    pr.extend([(u+u.conj().T)/2,(u-u.conj().T)/(2j)])
mat=lambda g:sum((c*B for c,B in zip(g,basis)),np.zeros_like(basis[0]))
lin=lambda g:enc([1j*N*(mat(g)@p-p@mat(g)) for p in pr],N)
Lm=np.column_stack([lin(g) for g in np.eye(6)])
assert np.linalg.svd(Lm,compute_uv=False).min()>=4-1e-12
Li=np.linalg.pinv(Lm)
def F(g):
    a=mat(g);ev,U=np.linalg.eigh(a)
    V=(U*np.exp(1j*N*ta*ev))@U.conj().T
    return Li@enc([(V@p@V.conj().T-p)/ta for p in pr],N)
e=3*C*C*M*np.sqrt(s)*ta
worst=0
for _ in range(50):
    g=rng.normal(size=6)*.3;h=rng.normal(size=6)*.3
    assert np.sqrt(2)*np.linalg.norm(g,1)<M and np.sqrt(2)*np.linalg.norm(h,1)<M
    diff=np.linalg.norm((F(g)-g)-(F(h)-h))
    den=np.linalg.norm(g-h)
    worst=max(worst,diff/den)
    assert diff<=e*den+1e-8
print("actual finite probe difference remainder ratio",worst,"certified upper",e)
