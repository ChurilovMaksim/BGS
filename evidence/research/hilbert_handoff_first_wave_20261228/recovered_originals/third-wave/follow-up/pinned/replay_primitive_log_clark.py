#!/usr/bin/env python3
"""Finite arithmetic and toy analytic controls, not native unmatched asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
import cmath, math
from random import Random
import numpy as np

# Proper divisor repetition and imprimitive square-mass geometric bounds.
a=F(83,200)
for m in range(1,151):
    ds=[d for d in range(1,m//2+1) if m%d==0]
    assert sum(a**(m-2*d) for d in ds)<=1/(1-a*a)
    assert sum(a**(2*(m-d)) for d in ds)<=a**m/(1-a*a)
for k in range(2,181):
    h=sum(F(1,j) for j in range(1,k))
    assert sum(F(1,j*(k-j)) for j in range(1,k))==2*h/k
print('PASS 150 exact repeat geometric budgets and 179 harmonic convolution identities')

# Exact independent marker projection of toy primitive amplitudes. Gaussian
# integer real/imag arithmetic is exact in IEEE over these tiny values.
for weights in [(1+2j,2-1j,3+1j),(3j,2+0j,1-1j,-2+2j), (1+1j,)]:
    v=sum(int(w.real)**2+int(w.imag)**2 for w in weights)
    v4=sum((int(w.real)**2+int(w.imag)**2)**2 for w in weights)
    s2=s4=0
    phases=(1,-1,1j,-1j)
    for labels in product(phases,repeat=len(weights)):
        val=sum(w*z for w,z in zip(weights,labels))
        x=int(val.real)**2+int(val.imag)**2
        s2+=x; s4+=x*x
    denom=4**len(weights)
    assert F(s2,denom)==v and F(s4,denom)==2*v*v-v4
print('PASS exact finite marker projection: selected second and fourth moment including repeated primitive')

# Rational polygon reserve dominance at finite illustrative parameters only.
# This intentionally is not a finite certificate of the unknown native a,P,c.
for p in range(3,31):
    radii=[F(j,p) for j in range(1,p+1)]
    assert max(radii)<=sum(radii)/2
print('PASS 28 exact finite polygon disk feasibility checks (illustrative, not native pressure constants)')

# Actual algebraic Jacobi ratio identity and dimension-free imaginary/log
# moment inequality on separate numerical fixture spectra (no native limit).
rng=np.random.default_rng(20261230)
for n in (3,7,13,41):
    x=rng.uniform(0,2*np.pi,n); lam=np.exp(1j*x)
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    U=(q*lam)@q.conj().T
    w=np.abs(q[0,:])**2
    for r in (.3,.9,.99):
        z=r*np.exp(2j*np.pi*np.arange(8192)/8192)
        g=np.sum(w[:,None]/(1-lam[:,None]*z),axis=0)
        assert np.min(g.real)>0.5
        h=np.log(g)
        assert np.max(np.abs(h.imag))<np.pi/2
        # Mean g^1/2 = 1 (smooth periodic integration fixture).
        assert abs(np.mean(np.sqrt(g))-1)<1e-10
        assert np.mean(np.abs(g)**.5)<=math.sqrt(2)+1e-10
        # Compare actual determinant logs by Jacobi identity at 17 phases.
        for zz,gg in zip(z[::511],g[::511]):
            lhs=np.linalg.det(np.eye(n-1)-zz*U[1:,1:])/np.linalg.det(np.eye(n)-zz*U)
            assert abs(lhs-gg)<1e-9*max(1,abs(gg))
        # Imaginary log coefficient ℓ2 bound using exact finite trace powers.
        eig=np.linalg.eigvals(U[1:,1:])
        ns=np.arange(1,501)
        diff=np.sum(lam[:,None]**ns,axis=0)-np.sum(eig[:,None]**ns,axis=0)
        assert np.sum(np.abs(diff/ns)**2)<=np.pi**2/2+1e-10
print('PASS 12 numerical finite Jacobi/positive-real/log-moment fixtures; no native asymptotic inference')
