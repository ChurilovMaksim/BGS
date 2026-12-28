#!/usr/bin/env python3
"""BGS-TRACE-2018 passive canonical companion: exact rational plateau weights,
rigorous root bracket, void discrepancy, and independent finite spectral sums."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from cmath import exp
from fractions import Fraction as F
from math import factorial, pi


def w(t):
    return 16*max(0,1-4*abs(t-F(3,2)))**2


def atan_recip(q, k=8):
    # Alternating arctan(1/q) enclosure for even k (last included term negative).
    assert k>0 and k%2==0 and q>=2
    low=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(k)),F(0))
    return low,low+F(1,(2*k+1)*q**(2*k+1))


def pi_bounds():
    # Machin's identity follows by the rational tangent doubling and subtraction
    # formulas; four arctan(1/5)-arctan(1/239) lies in (0,pi/2).
    a,b=atan_recip(5);c,d=atan_recip(239)
    return 16*a-4*d,16*b-4*c


def sin_interval(alpha):
    L,U=pi_bounds()
    t=alpha*(L+U)/2
    v=sum((F((-1)**j, factorial(2*j+1))*t**(2*j+1) for j in range(11)),F(0))
    # Degree 22 Taylor polynomial; its even term is zero. Real derivative <=1.
    err=abs(alpha)*(U-L)/2+abs(t)**23/factorial(23)
    return v-err,v+err


def square(L,U):
    return (0 if L<=0<=U else min(L*L,U*U)),max(L*L,U*U)


def v_bounds(a):
    lo,hi=F(0),F(0)
    for k in range(52,72):
        nl,nu=square(*sin_interval(k*a))
        dl,du=sin_interval(k*a/41)
        assert 0<dl<=du
        weight=w(F(k,41))
        lo+=weight*nl/(41*du)**2
        hi+=weight*nu/(41*dl)**2
    return lo,hi


def main():
    ix=[k for k in range(0,128) if w(F(k,41))>0]
    assert ix==list(range(52,72))
    B=sum(w(F(k,41)) for k in ix)
    assert B==F(183360,1681)
    assert sum((39-4*k)**2 for k in range(10))==5730
    assert 4*B/169 < F(8,3) < B
    assert 40*(1-F(1,16))/41==F(75,82)>F(1,2)
    # Independent Laurent expansion and cyclotomic cancellation of the clock.
    coeff=defaultdict(F)
    for l in ix:
        for i in range(-40,41):
            coeff[l*i]+=w(F(l,41))*F(41-abs(i),41**2)
    assert sum(coeff.values())==B
    assert all(v==coeff[-i] for i,v in coeff.copy().items())
    residues=[sum((v for i,v in coeff.items() if i%41==a),F(0)) for a in range(41)]
    assert len(set(residues))==1
    # A certified rational IVT bracket, independent of sign-search/float noise.
    left=F(14157,10**6);right=F(14158,10**6)
    vl=v_bounds(left);vr=v_bounds(right)
    assert vl[0]>F(8,3)>vr[1]
    assert 40*(1-right)/41>F(96,100)
    for n in (41,1681):
        m0=n//41
        for a in (F(1,16),left,right,F(1)):
            phases=[float((41*k+a*j)/n) for k in range(m0) for j in range(41)]
            for m in {1,2,40,41,52*m0,61*m0,71*m0}:
                direct=sum(exp(2j*pi*m*t) for t in phases)/n
                expected=0 if m%m0 else sum(exp(2j*pi*(m//m0)*float(a)*j/41) for j in range(41))/41
                assert abs(direct-expected)<1e-10
    print("PASS exact weight band and endpoint",B,"; analytic small-a and void bounds; Laurent/cyclotomic checks")
    print("PASS rational Taylor/Machin IVT bracket",left,right,"with rigorously positive signs V(left)-8/3 and 8/3-V(right)")
    print("PASS explicit matched branch has >0.96 void probability by rational bracket; native-map inference: none")
    print("PASS independent finite spectral sums at N=41 and N=1681")
    print("Scope: nonnative passive counterexamples; no asymptotic fixed-kick calculation.")


if __name__=="__main__":
    main()
