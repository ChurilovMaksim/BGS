#!/usr/bin/env python3
"""Finite checks for the bare-action interpolant and exact raw soft bins.
Synthetic action fixtures test finite identities, not the native pressure/
auxiliary monodromy estimates used as proved inputs.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import cmath
import math
import mpmath as mp
from itertools import product

def interpolation():
    mp.mp.dps=100
    c={-2:mp.mpf('.04'),-1:mp.mpf('.13'),0:mp.mpf('.97'),1:mp.mpf('.21'),2:mp.mpf('.05')}
    total=sum(c.values())
    def transform(z):
        return mp.expm1(2j*mp.pi*z)/(2j*mp.pi)*sum(v/(z+k) for k,v in c.items())
    for N in (41,41**2,41**4):
        for u in (mp.mpf('1e-40'),mp.mpc('3e-35','-2e-35'),mp.mpf('.2'),mp.mpf('.8')):
            z=N+u
            b=transform(z)
            main=total*(mp.expm1(2j*mp.pi*u))/(2j*mp.pi*N)
            assert abs(b-main)<=20*abs(u)/N**2,(N,u,b,main)
            if abs(u)<mp.mpf('1e-20'):
                slope=b/u
                exact=sum(v/(N+k) for k,v in c.items())
                assert abs(slope-exact)<mp.mpf('1e-31')
                assert abs(N*slope-total)<mp.mpf('.1')
        # Integrate the fixed-degree fixture explicitly via numerical
        # quadrature at a smaller N, independent of the boundary formula.
        if N==41:
            z=mp.mpf('41.3')
            direct=mp.quad(lambda t:sum(v*mp.exp(2j*mp.pi*(z+k)*t)
                                            for k,v in c.items()),
                           [mp.mpf(i)/16 for i in range(17)])
            assert abs(direct-transform(z))<mp.mpf('1e-85')
    # A lift shift leaves ALL integer harmonics unchanged, not fractional.
    t=mp.mpf('.371')
    for k in (-19,1,41):
        assert abs(mp.exp(2j*mp.pi*k*(t+1))-mp.exp(2j*mp.pi*k*t))<mp.mpf('1e-90')
    assert abs(mp.exp(2j*mp.pi*(t+1)/2)-mp.exp(2j*mp.pi*t/2))>mp.mpf('1.99')
    print("positive-square low-mode seam, huge fractional derivative and lift ambiguity checked")

def low_modes():
    # Exact low Fourier action density on a finite cyclic grid: below aliasing
    # scale the high coefficients vanish, although low modes need not vanish.
    M=257
    x=[j/M for j in range(M)]
    w=[(1+.22*math.cos(2*math.pi*t)+.18*math.sin(4*math.pi*t))/M for t in x]
    ft=lambda k:sum(v*cmath.exp(-2j*math.pi*k*t) for t,v in zip(x,w))
    assert abs(sum(w)-1)<1e-13 and min(w)>0
    assert max(abs(ft(k)) for k in range(3,M-2))<4e-14
    assert abs(ft(1))>.1 and abs(ft(2))>.08
    # Relative bare-action law has nonnegative Fourier coefficients.
    c=[abs(ft(k))**2 for k in range(-2,3)]
    assert sum(c)>1
    # Positive dominating distribution has O(1/K) collar mass.
    for K in (11,37,100):
        collar=max(sum(v for t,v in zip(x,w) if (t-a)%1<1/K) for a in x)
        assert K*collar<3
    print("finite fixed-degree compression/aliasing and nonnegative relative coefficients checked")

def soft_bins():
    for J in (3,7,23,101):
        coeff={k:F(J-abs(k),J*J) for k in range(-J+1,J)}
        assert coeff[-1]==F(J-1,J*J) and coeff[0]==F(1,J)
        s=sum(F((1+abs(k))**2)*q for k,q in coeff.items())
        assert s<=4*J*J
        for t in (.013,.271,.83):
            vals=[sum(q*cmath.exp(2j*math.pi*k*(t-j/J)) for k,q in coeff.items()).real
                  for j in range(J)]
            assert min(vals)>-1e-12 and abs(sum(vals)-1)<2e-11
    # Exact signed full payout with a principal phase-dependent marker;
    # every j uses the SAME subprincipal phase, including j=0.
    m=11
    w=[(x+2)/77 for x in range(m)]
    w=[x/sum(w) for x in w]
    action=[(x*x+2*x)%m/m for x in range(m)]
    sub=[.09*math.sin(x) for x in range(m)];V=[float(x%3!=0) for x in range(m)]
    def Q(j):
        return sum(w[x]*w[y]*V[(y-x)%m]*cmath.exp(1j*(sub[y]-sub[x])+2j*math.pi*j*(action[y]-action[x]))
                   for x,y in product(range(m),repeat=2) if x!=y)
    for J in (2,7,19):
        for ell in range(J):
            def fejer(t):
                return abs(sum(cmath.exp(2j*math.pi*a*(t-ell/J)) for a in range(J)))**2/J**2
            direct=sum(w[x]*w[y]*V[(y-x)%m]*cmath.exp(1j*(sub[y]-sub[x])+2j*math.pi*(action[y]-action[x]))
                       *fejer(action[y]-action[x]) for x,y in product(range(m),repeat=2) if x!=y)
            expanded=sum(F(J-abs(k),J*J)*cmath.exp(-2j*math.pi*k*ell/J)*Q(k+1)
                         for k in range(-J+1,J))
            assert abs(direct-expanded)<1e-14
        assert abs(sum(F(J-1,J*J)*cmath.exp(2j*math.pi*ell/J)*Q(0) for ell in range(J)))<1e-14
    print("positive Fejer partition, A2 budget, frozen-subprincipal raw payout and exact leading compensation checked")

if __name__=="__main__":
    interpolation();low_modes();soft_bins();print("PASS: core fractional interpolation and raw-resolution companion finite controls.")
