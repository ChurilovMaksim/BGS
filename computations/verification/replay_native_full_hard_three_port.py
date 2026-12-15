#!/usr/bin/env python3
"""Finite receipts for the exact stable-hexagon transform and hard section."""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, factorial, sin


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def h_monomial(a, b):
    """Integral s^a t^b over H by splitting s>=0 and central symmetry."""
    if (a+b) % 2:
        return Q(0)
    # Integral of s^a (s-1)^(b+1) over 0<=s<=1.
    subtract = sum(Q((-1)**(b+1-i)*comb(b+1,i), a+i+1) for i in range(b+2))
    return Q(2,b+1)*(Q(1,a+1)-subtract)


def direct_coeff(n, p, q):
    deg = 2*n
    m = sum(comb(deg,a)*p**a*q**(deg-a)*h_monomial(a,deg-a) for a in range(deg+1))
    return Q((-1)**n, factorial(deg))*m


def formula_coeff(n, p, q):
    if p == 0 and q == 0:
        return Q(3 if n == 0 else 0)
    if p == 0 or q == 0:
        return 2*((-1)**n)*(p+q)**(2*n)*(Q(1,factorial(2*n+1))+Q(1,factorial(2*n+2)))
    u = p+q
    a = 2*n+2
    return 2*Q((-1)**(n+1),factorial(a))*((p**a-u**a)/q+(q**a-u**a)/p)/u


def finite():
    check(h_monomial(0,0) == 3, "hexagon area")
    count = 0
    frequencies = (Q(0), Q(1,1000000000), Q(1,17), Q(2,7), Q(2,3), Q(1), Q(8,3))
    for p,q,n in product(frequencies, frequencies, range(9)):
        check(direct_coeff(n,p,q)==formula_coeff(n,p,q), "hexagon Taylor coefficient")
        count += 1
    for lam in (Q(51,10), Q(571,100), Q(59,10)):
        lo = 1/lam
        check(h_monomial(0,0)*(1-lo*lo)/2 == Q(3,2)*(1-lo*lo), "flat spatial volume")
        # A radius-(1+eps) stable collar grows by (1+eps)^2, not by an extra scale.
        eps=Q(1,1000)
        check(3*((1+eps)**2-1) <= 7*eps, "stable collar")
    lam_set=(Q(51,10),Q(571,100),Q(59,10))
    nslide = 0
    for scales in product(lam_set,repeat=5):
        e = [Q(1)]
        for lam in scales:
            e.append(e[-1]*lam)
        for u0 in (Q(1,93),Q(1,121),1/e[3],1/e[4],1/e[5],Q(11,10)):
            for s0 in (Q(1,2),Q(20),Q(800),Q(8000)):
                uu, ss = [u0*b for b in e], [s0/b for b in e]
                check(uu[-1]>=1, "test covers the unstable exit or equality")
                # Add one exact step so equality at the last old date is tested as well.
                uu.append(uu[-1]*lam_set[1]); ss.append(ss[-1]/lam_set[1])
                eligible = [i for i in range(len(uu)-1) if uu[i] <= 1 and ss[i] <= 1]
                sections = [i for i in range(len(uu)-1) if uu[i] <= 1 < uu[i+1] and ss[i] <= 1]
                check(sections == ([max(eligible)] if eligible else []), "hard last-section equality")
                nslide += 1
    lo, hi, g = Q(6,13), Q(1,2), Q(8,17)
    check(2*hi==1 and 4-Q(13,2)*lo==1 and lo<g<hi, "gamma interval")
    check(2*g==4-Q(13,2)*g==Q(16,17), "optimized signed power")
    check(3-4*g==Q(19,17), "absolute power")
    check(3-Q(9,2)*g==Q(15,17), "orientation collar power")
    check(Q(9,2)*Q(2,2500)*Q(46117,3360)==Q(138351,2800000),"timing and absolute prefactor")
    return count,nslide


def simpson(g,a,b,n=144):
    h=(b-a)/n
    return h*(g(a)+g(b)+sum((4 if k%2 else 2)*g(a+k*h) for k in range(1,n)))/3


def sinc(x):
    return sin(x)/x if x else 1.


def transform(k,p,q):
    u=p+q
    if u==0:
        return 3.
    # Stable cosine differences preserve the p/q-axis limits exactly.
    return (2* sin(k*(p+u)/2)*sinc(k*q/2)
            +2*sin(k*(q+u)/2)*sinc(k*p/2))/(k*u)


def numerical():
    f_error=q_error=0.
    nf=nq=0
    for k,(p,q) in product((.07,.75,2.,4.), ((0.,0.),(.67,0.),(0.,.42),(1e-10,.81),(.65,1e-10),(.38,.57),(.89,.15))):
        direct=2*simpson(lambda s:simpson(lambda t:cos(k*(p*s+q*t)),s-1,1.),0.,1.)
        f_error=max(f_error,abs(direct-transform(k,p,q)))
        nf+=1
    for k,u in product((.04,.91,4.,9.,22.),(1/6,1/5,.57,1.)):
        x=k*u
        a=simpson(lambda r:-2*sin(r/2)**2/r if r else 0.,0.,x,1024)
        b=simpson(sinc,0.,x,1024)
        via_ab=4*(cos(x)*a+sin(x)*b)/(k*k*u)
        by_q=simpson(lambda q:transform(k,u-q,q),0.,u,1024)
        q_error=max(q_error,abs(via_ab-by_q))
        nq+=1
    check(f_error<2e-7,"numerical hexagon Fourier transform")
    check(q_error<2e-9,"numerical full simplex inner marginal")
    return nf,nq,f_error,q_error


if __name__=="__main__":
    n,sl=finite()
    nf,nq,fe,qe=numerical()
    print(f"PASS exact hexagon Taylor coefficients={n}; exact last-date sections={sl}; exact area, timing and gamma balances")
    print(f"PASS numerical hexagon cases={nf}, discrepancy={fe:.3e}; exact-form marginal numerical cases={nq}, discrepancy={qe:.3e}")
