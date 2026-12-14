#!/usr/bin/env python3
"""Exact finite guards for the growing signed activation law.

No sampling of the analytic estimate. The two-state transfer chains are
algebraic test fixtures, not a discretization of the physical operator.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def require(good, label):
    if not good:
        raise ArithmeticError(label)


def symbol_guard():
    # Literal ordinary symbol in units of 1/4000, real/imag integer pairs.
    r = {}
    for i, a in [(0, 2), (-7, -1), (7, -1)]:
        for j, b in [(0, 2), (-1, 1), (1, 1)]:
            r[i+j] = r.get(i+j, 0) + a*b
    g = {(-7, 0): (2000, 0), (7, 0): (2000, 0), (0, 0): (-400, 0)}

    def put(v, a, b):
        x, y = g.get(v, (0, 0))
        g[v] = x+a, y+b

    for i, a in r.items():
        put((i, 0), 100*a, 0)
        for d in (-1, 1):
            put((i+d, 0), 0, -5*d*a)
            c = a*(-1 if i % 2 else 1)
            put((i, d), -3*c, -4*d*c)
    g = {v: w for v, w in g.items() if w != (0, 0)}
    require(len(g) == 32, "literal support")
    require(g[7, 0] == g[-7, 0] == (1800, 0), "0.9 cos(7 theta) carrier")
    weighted = [sum((abs(a)+abs(b))*abs(i)**r
                    for (i, j), (a, b) in g.items()
                    if abs(i) != 7 or j) for r in range(1, 4)]
    require(weighted == [4540, 29180, 208948], "weighted Gaussian coefficients")
    require(F(63, 10)/3-F(weighted[0], 4000) == F(965, 1000),
            "first-derivative margin")
    require(F(441, 10)*F(91, 100)-F(weighted[1], 4000) > 32,
            "second-derivative margin")
    require(F(91, 100)**2 < 1-F(2, 5)**2, "cosine lower bound")
    first = F(4, 10)*8+F(4, 100)*(9+8)
    second = F(4, 10)*64+F(4, 100)*(81+64)
    require((first, second) == (F(388, 100), F(314, 10)), "coarse derivatives")
    require(7*F(3, 5)-first > F(3, 10) and 49*F(4, 5)-second > 7,
            "literal phase two-region guard")
    return len(g), weighted


def support_inversion():
    count = 0
    # E contains a completely arbitrary signed support array, with two
    # additional exterior dates neither required nor forbidden.
    for h in range(1, 9):
        whole = (1 << h)-1
        e = [(a*a+13*a+5*a.bit_count()) % 127 - 63
             for a in range(1 << (h+2))]
        direct = [sum(e[t+(outer << h)] for outer in range(4))
                  for t in range(1 << h)]
        moments = [sum(direct[d] for d in range(1 << h) if not d & c)
                   for c in range(1 << h)]
        terms = 0
        for t in range(1 << h):
            inactive = whole ^ t
            s = t
            out = 0
            while True:
                out += (-1)**s.bit_count()*moments[inactive | s]
                terms += 1
                if s == 0:
                    break
                s = (s-1) & t
            require(out == direct[t], "exact signed marginal with exterior dates")
            count += 1
        require(terms == 3**h, "combined subset multiplicity")
    return count


def chain(h, a, b, d, g):
    # Site matrix R = [[a,-b],[b,a]]/d; each gap is diag(1,+/-1/g).
    # D=R tensor R and G tensor G are tested separately below.
    require(a*a+b*b == d*d, "unitary site data")
    whole = (1 << h)-1
    moments = []
    norm = d**h*g**(h-1)
    for c in range(1 << h):
        x, y = 1, 0
        for i in range(h):
            if (c >> i) & 1:
                x, y = a*x-b*y, b*x+a*y
            else:
                x, y = d*x, d*y
            if i+1 < h:
                x, y = g*x, (-1)**i*y
        moments.append(x*x)
    tv = 0
    mass = 0
    for t in range(1 << h):
        s = t
        direct = 0
        while True:
            direct += (-1)**s.bit_count()*moments[(whole ^ t) | s]
            if s == 0:
                break
            s = (s-1) & t
        # Independently apply the doubled local transfer on a 2 by 2 matrix.
        x, y, z, w = 1, 0, 0, 0
        for i in range(h):
            r = (a*a*x-a*b*(y+z)+b*b*w,
                 a*b*x+a*a*y-b*b*z-a*b*w,
                 a*b*x-b*b*y+a*a*z-a*b*w,
                 b*b*x+a*b*(y+z)+a*a*w)
            if (t >> i) & 1:
                r = tuple(d*d*u-v for u, v in zip((x, y, z, w), r))
            x, y, z, w = r
            if i+1 < h:
                sign = (-1)**i
                x, y, z, w = g*g*x, sign*g*y, sign*g*z, w
        require(x == direct, "site tensor difference sign and time order")
        target = b**(2*t.bit_count()) * a**(2*(h-t.bit_count())) * g**(2*(h-1))
        tv += abs(direct-target)
        mass += direct
    require(mass == norm*norm, "signed sum recovers unaltered reference")
    require(F(tv, norm*norm) <= (1+F(9, g))**(h-1)-1,
            "cluster error majorant")
    return 1 << h


def incidence(h):
    total = 0
    counts = [0]*h
    for mask in range(1 << (h-1)):
        r = mask.bit_count()
        incident = mask | (mask << 1)
        require(incident.bit_count() <= 2*r, "two ends per erroneous gap")
        counts[r] += 3**incident.bit_count()
        total += 1
    for r in range(h):
        require(counts[r] <= comb(h-1, r)*9**r, "summed incident-site norm")
    return total


def time_order():
    checked = 0
    for k in (127, 211, 251):
        for first in range(k//3, k//2, 4):
            for h in range(1, 5):
                s = [first+3*i for i in range(h)]
                d = s[-1]-s[0]
                for j in range(2*d+1, k//3):
                    times = [j]+s+[a+j for a in s]+[k]
                    gaps = [y-x for x, y in zip(times, times[1:])]
                    require(gaps[0] == first-j and gaps[h] == j-d and
                            gaps[-1] == k-s[-1]-j, "three inter-block gaps")
                    require(gaps[1:h] == gaps[h+1:-1] and min(gaps) > 0,
                            "both site lists in identical chronological order")
                    checked += 1
    return checked


if __name__ == "__main__":
    support, weights = symbol_guard()
    vectors = sum(chain(h, a, b, d, g)
                  for h in range(1, 10)
                  for a, b, d, g in ((3, 4, 5, 127), (-5, 12, 13, 4096),
                                     (0, 1, 1, 59), (1, 0, 1, 1009)))
    masks = sum(incidence(h) for h in range(1, 17))
    print("PASS activation: harmonics=%d weights/4000=%s marginals=%d "
          "doubled_chains=%d gap_masks=%d time_orders=%d"
          % (support, weights, support_inversion(), vectors, masks, time_order()))
