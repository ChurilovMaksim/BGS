#!/usr/bin/env python3
"""Finite chart/Jacobian/exponent checks; not a computation on the pinned map."""
from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, log, log1p, sqrt


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def exact():
    c = Q(41, 100)
    scale = (Q(51, 10), Q(571, 100), Q(59, 10))
    balance = 0
    for exponent, sgn_x, sgn_s in product(range(-13, 14), (-1, 1), (-1, 1)):
        x0 = sgn_x*Q(5)**exponent/100
        s0 = sgn_s*Q(5)**(-exponent)/100
        x, s = x0, s0
        for word_i in range(-18, 19):
            if word_i == -18:
                for k in range(-1, -19, -1):
                    x /= scale[k % 3]
                    s *= scale[k % 3]
            if abs(x) <= Q(1, 3) and abs(s) <= Q(1, 3):
                check(1+c*x*s == 1+c*x0*s0, "balanced extension value")
                balance += 1
            x *= scale[word_i % 3]
            s /= scale[word_i % 3]
    for v in (Q(0), Q(1,100), Q(10000000000)):
        check(1+c*v*0 == 1 and 1+c*0*v == 1, "both axes")

    jac_count = 0
    yy = [Q(k,64) for k in range(1,64)] + [Q(1,10**e) for e in range(2,10)]
    yy += [1-y for y in yy[-8:]]
    for p, y, d in product((Q(1,300), Q(3,10), Q(17,4)), yy, (Q(1,50), Q(1,7))):
        dl_dp = 1/p
        dl_dy = -1/(1-y)
        vl_dp = 1/p
        vl_dy = 1/y
        jlog = dl_dp*vl_dy - dl_dy*vl_dp
        jarea = ((1-y)*d*d)*(y*d*d)
        check(jlog*jarea == d**4/p, "saturated skew Jacobian")
        check((1-y)**2+y*y >= Q(1,2), "Fourier nonstationarity")
        jac_count += 1

    check(Q(2,2500)*Q(46117,3360)*3 == Q(46117,1400000), "three anchors")
    check(Q(26,25)-3 == Q(-49,25), "raw ratio collar")
    check(Q(26,25)-6 == Q(-124,25), "raw total span collar")
    check(3-4*Q(49,100) == Q(26,25), "absolute exponent")
    check(Q(4,100)-Q(49,200) == Q(-41,200), "relative error exponent")
    return balance, jac_count


def simpson(g, a, b, intervals=160):
    h = (b-a)/intervals
    return h*(g(a)+g(b)+sum((4 if k % 2 else 2)*g(a+k*h) for k in range(1,intervals)))/3


def root_monotone(a, b, value):
    return 2*value/(a + sqrt(a*a+4*b*value))


def mapping(d, s, v, t):
    c = .41
    j1 = d*s + c*d*(2*v+d)*s*s/4
    j2 = v*t + c*v*v*t*t/4

    def g1(lr):
        r = exp(lr)
        z = root_monotone(r, c*r*(2*v+r)/4, j1)
        return expm1((log1p(c*(v+r)*z)+log1p(c*v*z))/2-log1p(c*(2*v+r)*z/2))

    dp = d*exp(simpson(g1,log(v),log(d)))

    def g2(lr):
        r = exp(lr)
        z = root_monotone(r,c*r*r/4,j2)
        return expm1(log1p(c*r*z)/2-log1p(c*r*z/2))

    vp = v*exp(simpson(g2,log(dp),log(v)))
    p = dp + vp
    return dp, j1/dp, vp, j2/vp, p, vp/p, j1*p/dp, j2*p/vp


def numerical():
    cov_error = norm_error = 0.
    n = 0
    for ratio, s, t, lam in product(
        (1e-10,1e-7,1e-4,.33,1.,2.,1e4,1e7,1e10),
        (-.11,0.,.11), (-.12,0.,.12), (5.1,5.71,5.9),
    ):
        d = .19*ratio/(1+ratio)
        v = .19/(1+ratio)
        result = mapping(d,s,v,t)
        scales = (lam,1/lam,lam,1/lam,lam,1.,1.,1.)
        scaled = mapping(lam*d,s/lam,lam*v,t/lam)
        for i,sc in enumerate(scales):
            target = sc*result[i]
            relative = abs(scaled[i]-target)/max(abs(target),1.e-300)
            cov_error = max(cov_error, relative)
        norm_error=max(norm_error,abs(result[0]/d-1),abs(result[2]/v-1))
        n += 1
    check(cov_error < 2.e-13,"near-skew relative covariance")
    check(norm_error < .02,"synthetic normalization near identity")
    return n,cov_error,norm_error


if __name__ == "__main__":
    b,j = exact()
    n,e,near = numerical()
    print(f"PASS exact balancing model evaluations={b}; exact Jacobian/frequency cases={j}; exact timing and both collar powers")
    print(f"PASS numerical model cases={n}, raw D/v between 1e-10 and 1e10; max relative covariance={e:.3e}; max normalization change={near:.3e}")
