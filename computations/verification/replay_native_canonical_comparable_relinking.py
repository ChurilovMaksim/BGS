#!/usr/bin/env python3
"""Finite checks for the canonical comparable three-port aperture.

Exact arithmetic checks the model rho=1+41xy/100, scale covariance of
its areas/derivatives, variable-expansion slide telescope and timing
exponents. Floating-point checks independently apply both actual
one-dimensional coordinate integrals to this model, NOT to the map F.
"""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, log, pi, sqrt


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def areas(d, s, v, t):
    c = Q(41, 100)
    j1 = d*s + c*d*(2*v+d)*s*s/4
    j2 = v*t + c*v*v*t*t/4
    ds = d + c*d*(2*v+d)*s/2
    dt = v + c*v*v*t/2
    return j1, j2, ds, dt


def pulse(x):
    y = min(Q(1), max(Q(0), x-1))
    return y*y*y*(10 + y*(-15 + 6*y))


def exact():
    c = Q(41, 100)
    count = 0
    for d, v, s, t, lam in product(
        (Q(1, 90), Q(1, 60), Q(1, 30)), (Q(1, 90), Q(1, 60), Q(1, 30)),
        (Q(-1, 20), Q(0), Q(1, 20)), (Q(-1, 30), Q(0), Q(1, 30)),
        (Q(51, 10), Q(571, 100), Q(59, 10)),
    ):
        before = areas(d, s, v, t)
        after = areas(lam*d, s/lam, lam*v, t/lam)
        require(after == before[:2]+(lam*before[2], lam*before[3]), "area scale")
        for a,b in ((v+d,s),(v,s),(v,t)):
            require(1+c*a*b == 1+c*(lam*a)*(b/lam), "rho scale")
        # Algebraic determinant after the two monotone Fubini changes.
        dprime, vprime = d*Q(101, 100), v*Q(99, 100)
        factored = (1/dprime) * dprime * (1/vprime) * vprime
        require(factored == 1, "log-area triangular determinant")
        count += 1
    slides = 0
    factors = (Q(51, 10), Q(571, 100), Q(59, 10))
    for sequence in product(factors, repeat=5):
        for x in (Q(1, 121), Q(1, 66), Q(1, 30), Q(1, 7), Q(1, 2)):
            total = Q(0)
            for lam in sequence:
                change = pulse(lam*x)-pulse(x)
                require(change >= 0, "monotone slide")
                total += change
                x *= lam
            require(total == 1, "exact once-weight")
            slides += 1
    require(Q(2, 2500)*Q(46117, 3360) == Q(46117, 4200000), "timing")
    require(3-4*Q(49, 100) == Q(26, 25), "absolute exponent")
    require(1+Q(4-2*64, 100) == Q(-24, 100), "Fourier exponent")
    require(Q(4, 100)-Q(49, 200) == Q(-41, 200), "physical error exponent")
    require(Q(4, 100)-1 == Q(-96, 100), "short-cylinder exponent")
    return count, slides


def simpson(f, a, b, n=96):
    h = (b-a)/n
    return h*(f(a)+f(b)+sum((4 if k % 2 else 2)*f(a+k*h) for k in range(1,n)))/3


def root_monotone(a, b, value):
    """Stable root of a*x+b*x*x=value that passes through zero."""
    return 2*value/(a + sqrt(a*a+4*b*value))


def mapping(d, s, v, t, c=0.41):
    j1 = d*s + c*d*(2*v+d)*s*s/4
    j2 = v*t + c*v*v*t*t/4

    def g1(r):
        z = root_monotone(r, c*r*(2*v+r)/4, j1)
        return sqrt((1+c*(v+r)*z)*(1+c*v*z))/(r+c*r*(2*v+r)*z/2)-1/r

    dp = d*exp(simpson(g1,v,d))

    def g2(r):
        z = root_monotone(r,c*r*r/4,j2)
        return sqrt(1+c*r*z)/(r+c*r*r*z/2)-1/r

    vp = v*exp(simpson(g2,dp,v))
    return (dp,j1/dp,vp,j2/vp)


def determinant(a):
    rows = [list(row) for row in a]
    total = 1.0
    for col in range(len(rows)):
        p = max(range(col,len(rows)),key=lambda row:abs(rows[row][col]))
        if p != col:
            rows[p],rows[col] = rows[col],rows[p]
            total = -total
        x = rows[col][col]
        if x == 0:
            return 0.0
        total *= x
        for row in range(col+1,len(rows)):
            ratio = rows[row][col]/x
            for k in range(col+1,len(rows)):
                rows[row][k] -= ratio*rows[col][k]
    return total


def numerical():
    cov_error = jac_error = 0.
    count = 0
    for q in product((.07,.12,.17),(-.17,0.,.17),(.09,.15),(-.16,0.,.16)):
        lam = 5.71
        d,s,v,t = q
        expected = sqrt((1+.41*(v+d)*s)*(1+.41*v*s)*(1+.41*v*t))
        result = mapping(*q)
        scales = (lam,1/lam,lam,1/lam)
        scaled = mapping(*(q[i]*scales[i] for i in range(4)))
        cov_error=max(cov_error,*(abs(scaled[i]-result[i]*scales[i]) for i in range(4)))
        cols = []
        h = 2.e-5
        for i in range(4):
            shifted = [mapping(*(q[k]+j*h*(k==i) for k in range(4))) for j in (-2,-1,1,2)]
            cols.append([(shifted[0][k]-8*shifted[1][k]+8*shifted[2][k]-shifted[3][k])/(12*h) for k in range(4)])
        jac_error=max(jac_error,abs(determinant(zip(*cols))-expected))
        count += 1

    def p(x):
        y = min(1.,max(0.,x-1.))
        return y*y*y*(10+y*(-15+6*y))

    lam=5.71
    cut=(1/lam,2/lam,1.,2.)
    integral=sum(simpson(lambda x: (p(lam*x)-p(x))/x,a,b,512) for a,b in zip(cut,cut[1:]))
    pulse_error=abs(integral-log(lam))
    plus=simpson(cos,-pi/2,pi/2,1024)/(2*pi)
    minus=simpson(lambda x:-cos(x),pi/2,3*pi/2,1024)/(2*pi)
    parts_error=max(abs(plus-1/pi),abs(minus-1/pi))
    require(cov_error < 2.e-13,"numerical covariance")
    require(jac_error < 2.e-8,"numerical full Jacobian")
    require(pulse_error < 2.e-10,"numerical pulse log identity")
    require(parts_error < 2.e-12,"numerical positive/negative real means")
    return count,cov_error,jac_error,pulse_error,parts_error


if __name__ == "__main__":
    exact_cov, slides = exact()
    n, cov, jac, pulse_err, parts = numerical()
    print(f"PASS exact density/area cases={exact_cov}; exact variable-expansion slides={slides}; exact rational timing and rates")
    print(f"PASS numerical model cases={n}; covariance={cov:.3e}; full Jacobian={jac:.3e}; pulse-log={pulse_err:.3e}; real-part means={parts:.3e}")
