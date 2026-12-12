#!/usr/bin/env python3
"""Exact finite checks, not a proof of the separated-cell asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
from math import factorial
import json


def cmul(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d, a*d+b*c)


def plus(*polys):
    out = {}
    for p in polys:
        for index, (a, b) in p.items():
            c, d = out.get(index, (0, 0))
            out[index] = (a+c, b+d)
    return {i: z for i, z in out.items() if z != (0, 0)}


def mul(p, q):
    return plus(*({(k+i, l+j): cmul(z, w)}
                  for (k, l), z in p.items()
                  for (i, j), w in q.items()))


def scale(p, a):
    return {i: (a*z[0], a*z[1]) for i, z in p.items()}


def cos_q(n):
    return {(n, 0): (Q(1, 2), 0), (-n, 0): (Q(1, 2), 0)}


def sign(n):
    return -1 if n % 2 else 1


def symbol():
    one = {(0, 0): (Q(1), 0)}
    sine = {(1, 0): (0, Q(-1, 2)), (-1, 0): (0, Q(1, 2))}
    phase = {(0, 1): (Q(-3, 10), Q(-4, 10)),
             (0, -1): (Q(-3, 10), Q(4, 10))}
    r = mul(plus(one, scale(cos_q(7), -1)), plus(one, cos_q(1)))
    r_shift = {i: cmul(z, (sign(i[0]), 0)) for i, z in r.items()}
    center = plus(cos_q(7), scale(r, Q(1, 10)), scale(one, Q(-1, 10)),
                  scale(mul(r, sine), Q(1, 100)))
    raw = plus(center, scale(mul(r, phase), Q(1, 100)))
    plane = plus(center, scale(mul(r_shift, phase), Q(1, 100)))
    assert set(raw) == set(plane)
    for (k, l), (a, b) in plane.items():
        assert plane[-k, -l] == (a, -b)
        assert raw[k, l] == cmul((sign(k*l), 0), (a, b))
    assert len(plane) == 32 and (0, 0) not in plane
    assert max(abs(k)+abs(l) for k, l in plane) == 9
    assert plane[9, 0] == (0, Q(1, 800))
    assert plane[8, 1] == (Q(3, 4000), Q(1, 1000))
    total = sum(abs(a)+abs(b) for a, b in plane.values())
    assert total == Q(593, 500) < 2
    return {"modes": len(plane), "max_l1_frequency": 9,
            "sum_abs_real_plus_imag": str(total)}


def modular():
    tests = mutations = deck = 0
    for N in range(3, 202, 2):
        half = pow(2, -1, N)
        for k in range(-9, 10):
            for l in range(-9+abs(k), 10-abs(k)):
                x = (7*k-11*l) % N
                plane = 2*k*x+k*l
                raw = 2*k*(x+half*l)
                # Compare phases in integer units of 1/(2N).
                assert (raw+N*k*l-plane) % (2*N) == 0
                mutations += int((raw-plane) % (2*N) != 0)
                tests += 1
        for b in range(-2, 3):
            for d in range(-2, 3):
                a, c = 3*b-4*d, -2*b+3*d
                # Deck law (9.2) already has an integral half term.
                assert (c*a-d*b) % 2 == 0
                # The endpoint half term of (9.3) cancels (9.6).
                assert sign(b*d)*sign(-N*b*d) == 1
                deck += 1
    assert (tests, mutations, deck) == (18100, 4000, 2500)
    return {"mode_checks": tests, "missing_parity_rejected": mutations,
            "deck_and_endpoint_checks": deck}


def atan_bounds(d):
    # Alternating arctan(1/d); the final retained term is negative.
    lo = sum(Q(sign(i), (2*i+1)*d**(2*i+1)) for i in range(16))
    return lo, lo+Q(1, 33*d**33)


def exp_upper(x):
    assert 0 <= x <= 1
    n = 26
    partial = sum(x**j / factorial(j) for j in range(n+1))
    return partial + x**(n+1)/factorial(n+1)/(1-x/(n+2))


def margins():
    # Machin's identity, followed by short decimal rational enclosures.
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    pl, ph = Q("3.14159265358"), Q("3.14159265359")
    assert pl < 16*a-4*d <= 16*b-4*c < ph
    sl, sh = Q("1.41421356237"), Q("1.41421356238")
    assert sl*sl < 2 < sh*sh
    symbol = 2*exp_upper(2*ph*9/100)
    assert symbol < Q("3.521")
    assert 18*ph*symbol < Q("199.086")
    assert (18*ph)**2*symbol < Q("11258.033")
    assert Q("121.5")*ph**2 < 1200
    M, R = Q("1.13"), Q(".002")
    assert exp_upper(2*ph*9*R+57*Q("1e-8")) < M
    u1 = 1200+57**2*Q("2e-5")/2
    u2 = 57**3*Q(".06")/3
    u3 = 57**4*Q(240)/4
    v1, v2, v3 = Q(1360), Q("1.64e6"), Q("2.7e9")
    assert M*u1 < v1
    assert M*(u1**2+u2) < v2
    assert M*(u1**3+3*u1*u2+u3) < v3
    D0 = 2*(M*57+R*v1)
    D1 = 2*(R*v1*57+M*57**2+R**2*v2/2)
    D2 = 2*(R**2*v2*57+2*R*v1*57**2+2*M*57**3+R**3*v3/3)
    assert (D0, D1, D2) == (Q("134.26"), Q("7659.38"), Q("873183.72"))
    time = Q("1e-28")/(2*pl)
    assert time < Q("1.592e-29")
    assert exp_upper(Q(1))*10**9*time < Q("4.327e-20")
    eta = 2*10**7*time
    assert eta < Q("3.184e-22") and 4*eta < Q(".25")
    assert 10**12*eta < Q("3.184e-10") < Q("1e-4")
    assert 2*ph*2**11*(1+2**6*factorial(6)) < 24351**2
    y = 20000*time
    # exp(y)-1 <= y/(1-y) for 0 <= y < 1.
    assert 0 < y < 1 and 21*y/(1-y) < Q("6.685e-24")
    rho = 3-2*sl
    eps, r = Q("1e-4"), Q("2.5e-4")
    delta = eps*(1+r)
    assert (rho*r+delta)/(1-delta) < Q(".000142933") < r
    assert (rho+delta)/(1-delta) < Q(".171691")
    graph = (delta*(1+r)+2*r)/(1-r)
    assert rho+eps+graph < Q(".172274") < Q(".174")
    assert rho/(1-rho)+eps+graph < Q(".207808") < Q(".209")
    assert Q(".174")*(1+sh) < Q(".421")
    B, lower, q = Q("5.829"), Q("5.828"), Q(".172")
    assert 3+2*sl-Q("1e-20") > lower
    assert 3+2*sh+Q("1e-20") < B
    assert q**100*B**99 < Q(".986")**100
    assert B**99 < lower**100 and B**199 < lower**200
    assert q*B > 1   # the endpoint argument really needs the exact multiplier
    left, right = 1/sh-Q(".01"), 1/sl+Q(".01")
    A, C = Q(".75"), Q(".25")
    assert 0 < (C+eta)/(A-eta+left) < Q(".172759") < Q(".18")
    assert A-eta-(C+eta)**2/(A-eta+left) > 1/sl-Q(".01")
    assert A+eta-(C-eta)**2/(A+eta+right) < 1/sh+Q(".01")
    assert Q(".18")**3*B**2 < 1 and Q(".18")*B/5 < 1
    assert 300*time < Q("5e-27")
    assert 1/(1+Q(".0005"))+Q("5e-5") < 1-Q(1, 8000)
    assert 1+8000*Q("5e-5") == Q("1.4")
    return {"absolute_tau_max": "1e-28", "Dyson_ratio_lt": "4.327e-20",
            "gaussian_limit_gap_lt": "3.184e-10", "graph_Lip_lt": "0.171691",
            "Riccati_multiplier_lt": "0.172759", "critical_rough_qB_gt_one": True}


def main():
    print(json.dumps({"symbol": symbol(), "modular": modular(),
                      "margins": margins()}, sort_keys=True))


if __name__ == "__main__":
    main()
