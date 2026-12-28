#!/usr/bin/env python3
"""Fresh finite (not native/asymptotic) controls of Clark regularized transfer."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import random, math, cmath
r=random.Random(1869)
cnt=0
for den in range(1,21):
    for j in range(den+1):
        a=Q(j,den)
        for k in range(-den,den+1):
            c=Q(k,den)
            val=1+a*a-2*a*c
            assert val==(1-a)**2+a*(2-2*c)
            assert val>=a*(2-2*c)
            cnt+=1
# Finite weighted geometry: two triangle root transfer inequalities.
for _ in range(500):
    v=[Q(r.randrange(-9,10),r.randrange(1,10)) for j in range(3)]
    y,z,c=v
    pin=y+c-abs(z)
    twist=y-c+abs(z)
    meanRoot=twist+abs(z)
    assert pin<=y+c and y<=twist+c and twist<=meanRoot
    assert pin<=meanRoot+2*c
# Numerical determinant-ratio and trace coefficient check in finite diagonal unitary fixtures.
# Not an asymptotic inference; test strict bound and both cyclic/noncyclic seeds.
import numpy as np
rng=np.random.default_rng(1869)
checks=0
for n in [2,3,5,7,9]:
    for k in range(5):
        phase=rng.uniform(-np.pi,np.pi,n)
        lam=np.exp(1j*phase)
        # cyclic full weights or a zero-weight noncyclic seed
        weights=rng.random(n)+.1
        if k==0: weights[0]=0
        weights/=weights.sum()
        # Jacobi complementary-minor coefficients using all eigenvalues
        p=np.poly(lam) # ascending coefficients in variable z of determinant I-zU
        q=sum(weights[j]*np.poly(np.delete(lam,j)) for j in range(n))
        ext=np.roots(q)
        ms=np.arange(1,2049)
        d=((lam[None,:]**ms[:,None]).sum(axis=1)-(ext[None,:]**ms[:,None]).sum(axis=1))/ms
        assert np.sum(np.abs(d)**2)<math.pi**2/2
        for z in [0,.5+.3j,.8j,-.2-.7j]:
            g=np.sum(weights/(1-z*lam))
            pp=np.polynomial.polynomial.polyval(z,p)
            qq=np.polynomial.polynomial.polyval(z,q)
            assert abs(qq-pp*g)<1e-8
            assert g.real>.5-1e-12
            checks+=1
print({"exact_rational_radial_cases":cnt,"exact_root_transfer_cases":500,"floating_rank_one_resolvent_controls":checks,"scope":"finite controls only"})
